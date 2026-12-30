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
import time
import urllib.request
from urllib.parse import quote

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


def request(url, token='', post=None):
    headers = {'Authorization': 'Bearer ' + token} if token else {}
    req = urllib.request.Request(url, data=post, headers=headers)
    with urllib.request.build_opener(NoRedirect).open(req, timeout=40) as response:
        return response.read()


def reader(name):
    url = os.environ['ACTIONS_ID_TOKEN_REQUEST_URL'] + '&audience=npm%3Aregistry.npmjs.org'
    identity = json.loads(request(url, os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']))['value']
    exchange = REGISTRY + '-/npm/v1/oidc/token/exchange/package/' + quote(name, safe='@')
    return json.loads(request(exchange, identity, b''))['token']


def registry(row):
    name = row['name']
    return json.loads(request(REGISTRY + quote(name, safe='@'), reader(name)))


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
    url = REGISTRY + name + '/-/' + name.split('/')[1] + '-' + VERSION + '.tgz'
    require(digest(request(url, reader(name))) == integrity, name + ' registry download differs')
    return True


def publish(archives):
    # Check the entire set before making any changes. A second run can only
    # resume an interrupted publication when the existing bytes still match.
    pending = [(row, path, integrity) for row, path, integrity in archives
               if not check(row, integrity, registry(row))]
    for row, path, integrity in pending:
        require(digest(path.read_bytes()) == integrity, row['name'] + ' changed before publish')
        subprocess.run(['npm', 'publish', str(path), '--ignore-scripts', '--tag', 'pilot',
                        '--registry', REGISTRY, '--access', 'restricted', '--loglevel=error',
                        '--provenance=false'], cwd=path.parent, check=True)
        for delay in (1, 3, 8, 15, 30):
            time.sleep(delay)
            if check(row, integrity, registry(row)):
                break
        else:
            raise RuntimeError('Publication not visible for ' + row['name'])
        print(row['name'], integrity, flush=True)


def main():
    require(os.environ['GITHUB_REPOSITORY'] == PLAN['repository'] and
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
