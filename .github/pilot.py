"""Publish one verified private CI archive set without rebuilding it."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import time
import urllib.error
import urllib.request

REGISTRY = 'https://registry.npmjs.org/'
PLAN = json.loads(Path(__file__).with_suffix('.json').read_text())
VERSION = PLAN['version']


def require(value, reason):
    if not value:
        raise ValueError(reason)


def digest(data):
    return 'sha512-' + base64.b64encode(hashlib.sha512(data).digest()).decode()


def verified_archives(root):
    """Only data from the exact, unprivileged main CI run can reach npm."""
    receipt = json.loads((root / 'receipt.json').read_bytes())
    require(receipt['sourceCommit'] == os.environ['GITHUB_SHA'] and
            receipt['sourceRun'] == os.environ['OPS_SOURCE_RUN'] and
            receipt['sourceAttempt'] == os.environ['OPS_SOURCE_ATTEMPT'] and
            receipt['sourceDirty'] is False and receipt['consumerVerified'] is True and
            receipt['registryVerified'] is False and receipt['tag'] == 'pilot' and
            receipt['access'] == PLAN['access'] == 'restricted', 'Unexpected CI receipt')
    owners = {row['name']: row for row in PLAN['packages']}
    require(len(owners) == len(PLAN['packages']) == len(receipt['packages']) == 11 and
            {entry['name'] for entry in receipt['packages']} == set(owners),
            'Incomplete or duplicate owner set')
    archives = []
    for entry in receipt['packages']:
        name = entry['name']
        require(re.fullmatch(r'@unisane/[a-z0-9-]+', name), 'Invalid package name')
        filename = name[1:].replace('/', '-') + '-' + VERSION + '.tgz'
        require(entry['version'] == VERSION and entry['archive'] == filename, name + ' identity')
        path = root / filename
        require(path.is_file() and not path.is_symlink(), name + ' invalid file')
        data = path.read_bytes()
        require(entry['integrity'] == digest(data), name + ' archive digest')
        with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
            paths = set()
            for item in archive:
                require(item.isfile() and item.name.startswith('package/') and
                        item.name not in paths and '..' not in Path(item.name).parts,
                        name + ' invalid archive entry')
                paths.add(item.name)
            manifest = json.loads(archive.extractfile('package/package.json').read())
        require(manifest['name'] == name and manifest['version'] == VERSION and
                not manifest.get('private') and manifest['publishConfig'] == {
                    'access': 'restricted', 'registry': REGISTRY, 'tag': 'pilot'},
                name + ' invalid package manifest')
        archives.append((owners[name], path, entry['integrity']))
    return receipt, archives


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise ValueError('Unexpected registry redirect')


def request(path):
    # Read with the private reader only. npm obtains its own publishing identity.
    token = os.environ.get('NPM_READ_TOKEN')
    require(token, 'Private npm reader required before publication')
    headers = {'Authorization': 'Bearer ' + token, 'Cache-Control': 'no-cache'}
    req = urllib.request.Request(REGISTRY + path, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.build_opener(NoRedirect).open(req, timeout=40) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == 2:
                raise RuntimeError(f'Private registry read failed (HTTP {error.code})') from None
            wait = int(error.headers.get('Retry-After', 2 ** attempt))
            require(0 <= wait <= 60, 'Rate limited. Reconcile later.')
            time.sleep(wait)


def registry(row):
    name = row['name'].replace('/', '%2f')
    return json.loads(request(name + '?check=' + str(time.time_ns())))


def check(row, integrity, doc):
    name = row['name']
    require(doc['name'] == name, 'Unexpected registry package')
    require(doc['dist-tags']['latest'] == row['latest'], name + ' latest changed')
    require(doc['versions'][PLAN['previousPilot']]['dist']['integrity'] == row['previousIntegrity'],
            name + ' previous pilot changed')
    info = doc['versions'].get(VERSION)
    if info is None:
        require(doc['dist-tags']['pilot'] == PLAN['previousPilot'], name + ' pilot changed')
        return False
    require(info['dist']['integrity'] == integrity, name + ' version conflict')
    require(doc['dist-tags']['pilot'] == VERSION, name + ' incorrect pilot tag')
    path = name + '/-/' + name.split('/')[1] + '-' + VERSION + '.tgz'
    require(digest(request(path)) == integrity, name + ' registry download differs')
    return True


def publish_failure(name, stderr):
    """Return only fixed categories and the matching package exchange status."""
    log = (stderr or b'').decode('utf-8', errors='replace')
    endpoint = REGISTRY + '-/npm/v1/oidc/token/exchange/package/'
    target = re.escape(endpoint) + re.escape(name).replace('/', '%2[fF]')
    status = re.search(r'^npm http fetch POST ([1-5][0-9]{2}) ' + target + r' [0-9]+ms', log, re.M)
    suffix = f' (exchange HTTP {status[1]})' if status else ''
    # Do not include URLs, arbitrary npm codes, body text or raw credential errors.
    for marker, category in (
        ('Failed to fetch id_token from GitHub', 'GitHub identity request failed'),
        ('Failed token exchange request', 'npm identity exchange failed'),
        ('Failed because token exchange was missing the token', 'npm identity response incomplete'),
        ('Successfully retrieved and set token', 'publication failed after identity exchange'),
        ('Failure with message', 'trusted publishing failed'),
    ):
        if re.search(r'^npm (?:verbose|verb) oidc ' + re.escape(marker), log, re.M):
            return category + suffix
    if re.search(r'^npm (?:error|ERR!) code ENEEDAUTH$', log, re.M):
        return 'npm requires authentication' + suffix
    return 'npm publication failed' + suffix


def upload(name, path):
    require(name in {row['name'] for row in PLAN['packages']}, 'Unexpected package')
    # Do not inherit the reader, a legacy npm writer or the checkout's npm config.
    env = {k: os.environ[k] for k in ('PATH', 'GITHUB_ACTIONS', 'ACTIONS_ID_TOKEN_REQUEST_URL',
                                      'ACTIONS_ID_TOKEN_REQUEST_TOKEN', 'GITHUB_REPOSITORY',
                                      'GITHUB_REF', 'GITHUB_SHA', 'GITHUB_WORKFLOW_REF', 'GITHUB_RUN_ID',
                                      'GITHUB_RUN_ATTEMPT', 'GITHUB_EVENT_NAME', 'GITHUB_SERVER_URL',
                                      'GITHUB_WORKFLOW_SHA', 'GITHUB_WORKFLOW', 'GITHUB_REPOSITORY_ID',
                                      'GITHUB_REPOSITORY_OWNER_ID', 'RUNNER_ENVIRONMENT')
           if k in os.environ}
    require(env.get('ACTIONS_ID_TOKEN_REQUEST_URL') and env.get('ACTIONS_ID_TOKEN_REQUEST_TOKEN'),
            'GitHub trusted publishing identity required')
    with tempfile.TemporaryDirectory() as home:
        env.update(HOME=home, CI='true', NPM_CONFIG_USERCONFIG=os.devnull)
        try:
            subprocess.run(['npm', 'publish', str(path), '--ignore-scripts', '--tag', 'pilot',
                            '--registry', REGISTRY, '--access', 'restricted', '--loglevel=verbose',
                            '--logs-max=0', '--color=false', '--fetch-retries=0', '--provenance=false'],
                           cwd=home, env=env, check=True, stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=120)
        except subprocess.CalledProcessError as error:
            raise RuntimeError(name + ' ' + publish_failure(name, error.stderr)) from None
        except subprocess.TimeoutExpired:
            raise RuntimeError(name + ' npm publication timed out') from None
        except OSError:
            raise RuntimeError(name + ' npm could not start') from None


def publish(archives):
    # Check the entire set before making any changes. A second run can only
    # resume an interrupted publication when the existing bytes still match.
    pending = [(row, path, integrity) for row, path, integrity in archives
               if not check(row, integrity, registry(row))]
    for row, path, integrity in pending:
        require(digest(path.read_bytes()) == integrity, row['name'] + ' changed before publish')
        upload(row['name'], path)
        for delay in (1, 3, 8, 15, 30):
            time.sleep(delay)
            if check(row, integrity, registry(row)):
                break
        else:
            raise RuntimeError('Publication not visible for ' + row['name'])
        print(row['name'], integrity, flush=True)


def main():
    workflow = PLAN['repository'] + '/.github/workflows/publish-private.yml@refs/heads/main'
    require(os.environ['GITHUB_ACTIONS'] == 'true' and
            os.environ['GITHUB_WORKFLOW_REF'] == workflow and
            os.environ['GITHUB_ACTOR_ID'] == '67230713' and
            os.environ['GITHUB_TRIGGERING_ACTOR'] == 'Croodo' and
            os.environ['GITHUB_REPOSITORY'] == PLAN['repository'] and
            os.environ['GITHUB_REF'] == 'refs/heads/main' and
            os.environ['GITHUB_EVENT_NAME'] == 'workflow_dispatch' and
            os.environ['OPS_CONFIRMATION'] == 'publish-pilot-' + VERSION and
            re.fullmatch(r'\d+\.\d+\.\d+', VERSION), 'Wrong workflow context')
    root = Path(os.environ['RUNNER_TEMP']) / 'ops-verified'
    receipt, archives = verified_archives(root)
    publish(archives)
    receipt['registryVerified'] = True
    receipt['publicationRun'] = os.environ['GITHUB_RUN_ID']
    (root / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')


if __name__ == '__main__':
    main()
