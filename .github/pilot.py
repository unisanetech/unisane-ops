"""Promote pinned npm archives. Only release metadata may change."""
import base64
import gzip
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


def require(value, reason):
    if not value:
        raise ValueError(reason)


def digest(data):
    return 'sha512-' + base64.b64encode(hashlib.sha512(data).digest()).decode()


def promote(row, source):
    name = row['name']
    require(digest(source) == row['sourceIntegrity'], name + ' source changed')
    entries = {}
    with tarfile.open(fileobj=io.BytesIO(source), mode='r:gz') as archive:
        for item in archive:
            path = item.name
            require(item.isfile() and path.startswith('package/') and
                    '..' not in Path(path).parts and path not in entries, 'Invalid npm archive')
            data = archive.extractfile(item).read()
            if path == 'package/package.json' or path in row.get('seals', {}):
                meta = json.loads(data)
                require(meta['version'] == row['sourceVersion'], 'Unexpected input version')
                meta['version'] = PLAN['version']
                if path == 'package/package.json':
                    require(meta['name'] == name and not meta.get('private'), 'Incorrect identity')
                    require(meta['publishConfig']['access'] == PLAN['access'], 'Access mismatch')
                    meta['publishConfig']['tag'] = 'pilot'
                    for key in ('dependencies', 'optionalDependencies', 'peerDependencies', 'devDependencies'):
                        for dep in meta.get(key, {}):
                            if dep.startswith('@unisane/'):
                                meta[key][dep] = PLAN['version']
                else:
                    meta['integrity']['manifestHash'] = row['seals'][path]
                data = (json.dumps(meta, ensure_ascii=False, indent=2) + '\n').encode()
            entries[path] = item.mode, data

    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as archive:
        for path, (mode, data) in sorted(entries.items()):
            item = tarfile.TarInfo(path)
            item.mode, item.size, item.mtime = mode, len(data), 499162500
            archive.addfile(item, io.BytesIO(data))
    # Verify the entire tar stream independently of the runner's gzip version.
    require(digest(buf.getvalue()) == row['tarIntegrity'], name + ' content changed')
    result = io.BytesIO()
    with gzip.GzipFile(fileobj=result, mode='wb', mtime=0, compresslevel=9) as output:
        output.write(buf.getvalue())
    return result.getvalue()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise ValueError('Unexpected registry redirect')


def request(url, token='', post=None):
    headers = {'Authorization': 'Bearer ' + token} if token else {}
    req = urllib.request.Request(url, data=post, headers=headers)
    with urllib.request.build_opener(NoRedirect).open(req, timeout=40) as response:
        return response.read()


def reader(name):
    if PLAN['access'] == 'public':
        return ''
    if os.getenv('NPM_READ_TOKEN'):
        return os.environ['NPM_READ_TOKEN']
    url = os.environ['ACTIONS_ID_TOKEN_REQUEST_URL'] + '&audience=npm%3Aregistry.npmjs.org'
    identity = json.loads(request(url, os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']))['value']
    exchange = REGISTRY + '-/npm/v1/oidc/token/exchange/package/' + quote(name, safe='@')
    return json.loads(request(exchange, identity, b''))['token']


def registry(row):
    name = row['name']
    doc = json.loads(request(REGISTRY + quote(name, safe='@'), reader(name)))
    require(doc['dist-tags']['latest'] == row['latest'], name + ' latest changed')
    require(doc['versions'][row['sourceVersion']]['dist']['integrity'] == row['sourceIntegrity'],
            name + ' source mismatch')
    return doc


def check(row, data, doc):
    info = doc['versions'].get(PLAN['version'])
    if not info:
        return False
    require(info['dist']['integrity'] == digest(data), row['name'] + ' version conflict')
    require(doc['dist-tags'].get('pilot') == PLAN['version'], 'Unexpected pilot tag')
    return True


def main():
    require(os.environ['GITHUB_REPOSITORY'] == PLAN['repository'] and
            os.environ['GITHUB_REF'] == 'refs/heads/main' and
            os.environ['GITHUB_EVENT_NAME'] == 'workflow_dispatch', 'Wrong workflow context')
    root = Path(os.environ['RUNNER_TEMP']) / 'stable'
    root.mkdir()
    pending = []
    for row in PLAN['packages']:
        name = row['name']
        require(re.fullmatch(r'@unisane/[a-z0-9-]+', name), 'Invalid package')
        doc = registry(row)
        url = REGISTRY + name + '/-/' + name.split('/')[1] + '-' + row['sourceVersion'] + '.tgz'
        data = promote(row, request(url, reader(name)))
        if not check(row, data, doc):
            archive = root / (name.split('/')[1] + '.tgz')
            archive.write_bytes(data)
            pending.append((row, archive))
        print(name, digest(data), flush=True)
    for row, archive in pending:
        subprocess.run(['npm', 'publish', str(archive), '--ignore-scripts', '--tag', 'pilot',
                        '--registry', REGISTRY, '--access', PLAN['access'], '--loglevel=error',
                        '--provenance=' + str(PLAN['access'] == 'public').lower()],
                       cwd=root, check=True, env={k: v for k, v in os.environ.items()
                                                if k != 'NPM_READ_TOKEN'})
        for delay in (1, 3, 8, 15, 30):
            time.sleep(delay)
            if check(row, archive.read_bytes(), registry(row)):
                break
        else:
            raise RuntimeError('Publication not visible for ' + row['name'])


if __name__ == '__main__':
    main()
