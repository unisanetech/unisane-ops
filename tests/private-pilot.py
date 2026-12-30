"""Offline tests for the trusted Ops publisher. No GitHub or npm credentials."""
from contextlib import redirect_stderr, redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
import io
import json
import os
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

spec = spec_from_file_location('pilot', Path(__file__).resolve().parents[1] / '.github/pilot.py')
pilot = module_from_spec(spec)
spec.loader.exec_module(pilot)


def registry_entry(row, integrity=None):
    versions = {pilot.PLAN['previousPilot']: {'dist': {'integrity': row['previousIntegrity']}}}
    if integrity:
        versions[pilot.VERSION] = {'dist': {'integrity': integrity}}
    return {
        'name': row['name'],
        'versions': versions,
        'dist-tags': {
            'latest': row['latest'],
            'pilot': pilot.VERSION if integrity else pilot.PLAN['previousPilot'],
        },
    }


class PilotTest(unittest.TestCase):
    def setUp(self):
        self.row = pilot.PLAN['packages'][0]
        self.integrity = pilot.digest(b'archive')
        self.enterContext(patch.dict(os.environ, {}, clear=True))
        self.request = self.enterContext(patch.object(pilot, 'request', return_value=b'archive'))
        self.publish = self.enterContext(patch.object(pilot.subprocess, 'run'))

    def test_reject_changed_tags_and_occupied_coordinates(self):
        for tag in ['latest', 'pilot']:
            doc = registry_entry(self.row)
            doc['dist-tags'][tag] = 'unreviewed'
            with self.assertRaisesRegex(ValueError, 'changed'):
                pilot.check(self.row, self.integrity, doc)
        doc = registry_entry(self.row, 'different')
        with self.assertRaisesRegex(ValueError, 'conflict'):
            pilot.check(self.row, self.integrity, doc)
        self.request.assert_not_called()

    def test_scan_every_package_before_first_write(self):
        rows = pilot.PLAN['packages']
        archives = [(row, None, self.integrity) for row in rows]
        responses = [registry_entry(row) for row in rows]
        responses[-1] = registry_entry(rows[-1], 'conflict')
        with patch.object(pilot, 'registry', side_effect=responses):
            with self.assertRaisesRegex(ValueError, 'version conflict'):
                pilot.publish(archives)
        self.publish.assert_not_called()

    def test_existing_version_requires_identical_remote_bytes(self):
        doc = registry_entry(self.row, self.integrity)
        with patch.object(pilot, 'registry', return_value=doc):
            pilot.publish([(self.row, None, self.integrity)])
        self.publish.assert_not_called()
        self.request.return_value = b'different'
        with self.assertRaisesRegex(ValueError, 'download differs'):
            pilot.check(self.row, self.integrity, doc)

    def test_restricted_publish_rechecks_download(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        path = root / 'file.tgz'
        path.write_bytes(b'archive')
        os.environ.update(ACTIONS_ID_TOKEN_REQUEST_URL='https://identity.invalid/',
                          ACTIONS_ID_TOKEN_REQUEST_TOKEN='identity',
                          NPM_READ_TOKEN='reader', NODE_AUTH_TOKEN='stale', NPM_TOKEN='stale',
                          NPM_CONFIG_USERCONFIG='/private/config', UNISANE_PACKAGES_TOKEN='stale',
                          GITHUB_ACTIONS='true', GITHUB_TOKEN='other-credential')
        states = [registry_entry(self.row), registry_entry(self.row, self.integrity)]
        with patch.object(pilot, 'registry', side_effect=states), patch.object(pilot.time, 'sleep'):
            pilot.publish([(self.row, path, self.integrity)])
        self.publish.assert_called_once()
        args = self.publish.call_args.args[0]
        self.assertEqual(args[args.index('--tag') + 1], 'pilot')
        self.assertEqual(args[args.index('--access') + 1], 'restricted')
        self.assertIn('--ignore-scripts', args)
        self.assertIn('--fetch-retries=0', args)
        self.assertIn('--loglevel=verbose', args)
        self.assertIn('--logs-max=0', args)
        self.assertIn('--color=false', args)
        options = self.publish.call_args.kwargs
        self.assertEqual(options['timeout'], 120)
        self.assertTrue(options['check'])
        self.assertEqual(options['stderr'], pilot.subprocess.PIPE)
        self.assertEqual(options['stdout'], pilot.subprocess.DEVNULL)
        self.assertEqual(options['env'], {
            'ACTIONS_ID_TOKEN_REQUEST_URL': 'https://identity.invalid/',
            'ACTIONS_ID_TOKEN_REQUEST_TOKEN': 'identity',
            'GITHUB_ACTIONS': 'true', 'CI': 'true', 'HOME': options['cwd'],
            'NPM_CONFIG_USERCONFIG': os.devnull,
        })
        self.assertNotEqual(str(root), options['cwd'])
        self.request.assert_called_once_with('@unisane/cloud/-/cloud-' + pilot.VERSION + '.tgz')

    def test_receipt_is_bound_to_attempt_source_and_every_archive(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        os.environ.update(GITHUB_SHA='a' * 40, OPS_SOURCE_RUN='777', OPS_SOURCE_ATTEMPT='2')
        entries = []
        for row in pilot.PLAN['packages']:
            name = row['name']
            target = root / (name[1:].replace('/', '-') + '-' + pilot.VERSION + '.tgz')
            package = {'name': name, 'version': pilot.VERSION, 'publishConfig': {
                'access': 'restricted', 'registry': pilot.REGISTRY, 'tag': 'pilot'}}
            data = json.dumps(package).encode()
            with tarfile.open(target, mode='w:gz') as archive:
                member = tarfile.TarInfo('package/package.json')
                member.size = len(data)
                archive.addfile(member, io.BytesIO(data))
            entries.append({'name': name, 'archive': target.name, 'version': pilot.VERSION,
                            'integrity': pilot.digest(target.read_bytes())})
        receipt = dict(sourceCommit='a' * 40, sourceRun='777', sourceAttempt='2',
                       sourceDirty=False, consumerVerified=True, registryVerified=False,
                       access='restricted', tag='pilot', packages=entries)
        file = root / 'receipt.json'
        for key, bad in [('sourceCommit', 'b' * 40), ('sourceRun', '1'), ('sourceAttempt', '1'),
                         ('sourceDirty', True), ('consumerVerified', False), ('tag', 'latest'),
                         ('access', 'public'), ('packages', entries[1:] + entries[-1:])]:
            file.write_text(json.dumps({**receipt, key: bad}))
            with self.assertRaises(ValueError, msg=key):
                pilot.verified_archives(root)
        file.write_text(json.dumps(receipt))
        self.assertEqual(len(pilot.verified_archives(root)[1]), 11)
        target.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'archive digest'):
            pilot.verified_archives(root)


class RegistryReadTest(unittest.TestCase):
    def setUp(self):
        self.row = pilot.PLAN['packages'][0]
        self.integrity = pilot.digest(b'archive')
        self.enterContext(patch.dict(os.environ, {}, clear=True))
        os.environ.update(NPM_READ_TOKEN='reader', ACTIONS_ID_TOKEN_REQUEST_TOKEN='identity',
                          ACTIONS_ID_TOKEN_REQUEST_URL='https://identity.invalid/')
        self.builder = self.enterContext(patch.object(pilot.urllib.request, 'build_opener'))
        self.open = self.builder.return_value.open
        self.read = self.open.return_value.__enter__.return_value.read
        self.sleep = self.enterContext(patch.object(pilot.time, 'sleep'))
        self.upload = self.enterContext(patch.object(pilot.subprocess, 'run'))

    def test_reader_only_for_scoped_metadata_and_tarball(self):
        doc = registry_entry(self.row, self.integrity)
        self.read.side_effect = [json.dumps(doc).encode(), b'archive']
        with patch.object(pilot.time, 'time_ns', return_value=100):
            pilot.publish([(self.row, None, self.integrity)])
        self.assertEqual(self.open.call_count, 2)
        urls = ['@unisane%2fcloud?check=100', '@unisane/cloud/-/cloud-' + pilot.VERSION + '.tgz']
        for call, url in zip(self.open.call_args_list, urls):
            request = call.args[0]
            self.assertEqual(request.full_url, pilot.REGISTRY + url)
            self.assertEqual(request.get_method(), 'GET')
            self.assertEqual(request.get_header('Authorization'), 'Bearer reader')
            self.assertEqual(request.get_header('Cache-control'), 'no-cache')
            self.assertEqual(call.kwargs['timeout'], 40)
        self.assertEqual(self.builder.call_args.args, (pilot.NoRedirect,))
        with self.assertRaisesRegex(ValueError, 'redirect'):
            pilot.NoRedirect().redirect_request()
        self.upload.assert_not_called()

    def test_failed_publish_discloses_only_the_matching_exchange_status(self):
        private = 'do-not-emit'
        log = ('npm http fetch GET https://identity.invalid/?' + private + ' 401 1ms\n'
               'npm http fetch POST 500 https://registry.npmjs.org/-/npm/v1/oidc/token/exchange/package/@unisane%2fcloud 7ms\n'
               'npm http fetch POST 400 https://registry.npmjs.org/-/npm/v1/oidc/token/exchange/package/@unisane%2fframework-ops 8ms\n'
               'npm verbose oidc Failed token exchange request with body message: ' + private + '\n'
               'npm error code ENEEDAUTH\nnpm error ' + private)
        failure = pilot.subprocess.CalledProcessError(
            1, ['npm', private], output=private.encode(), stderr=log.encode())
        self.upload.side_effect = failure
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output), self.assertRaises(RuntimeError) as caught:
            pilot.upload('@unisane/framework-ops', 'file.tgz')
        self.assertEqual(str(caught.exception),
                         '@unisane/framework-ops npm identity exchange failed (exchange HTTP 400)')
        self.assertTrue(caught.exception.__suppress_context__)
        self.assertEqual(output.getvalue(), '')
        self.upload.assert_called_once()

    def test_classifier_rejects_other_endpoints_and_unknown_output(self):
        for code in (b'http://registry.npmjs.org/', b'https://example.invalid/'):
            msg = (b'npm http fetch POST 403 ' + code +
                   b'-/npm/v1/oidc/token/exchange/package/@unisane%2fcloud 42ms\n'
                   b'npm error code ENEEDAUTH\nstray-message')
            self.assertEqual(pilot.publish_failure('@unisane/cloud', msg),
                             'npm requires authentication')
        self.assertEqual(pilot.publish_failure('@unisane/cloud', b'unknown \xff body'),
                         'npm publication failed')
        self.assertEqual(pilot.publish_failure(
            '@unisane/cloud', b'npm verbose oidc Failed to fetch id_token from GitHub: secret'),
            'GitHub identity request failed')

    def test_timeout_discloses_no_child_output_and_never_retries(self):
        self.upload.side_effect = pilot.subprocess.TimeoutExpired(
            'secret', 120, output=b'private', stderr=b'private')
        with self.assertRaisesRegex(RuntimeError, '^@unisane/cloud npm publication timed out$'):
            pilot.upload(self.row['name'], 'file.tgz')
        self.upload.assert_called_once()

    def test_bad_read_stops_all_writes(self):
        for code in (400, 401, 403, 404, 500):
            self.open.side_effect = pilot.urllib.error.HTTPError('url', code, 'rejected', {}, None)
            with self.assertRaisesRegex(RuntimeError, f'HTTP {code}'):
                pilot.publish([(self.row, None, self.integrity)])
        self.assertEqual(self.open.call_count, 5)
        self.sleep.assert_not_called()
        self.upload.assert_not_called()

    def test_failed_download_stops_other_pending_writes(self):
        rows = pilot.PLAN['packages'][:2]
        self.read.side_effect = [json.dumps(registry_entry(rows[0])).encode(),
                                 json.dumps(registry_entry(rows[1], self.integrity)).encode(),
                                 pilot.urllib.error.HTTPError('url', 403, 'rejected', {}, None)]
        with self.assertRaisesRegex(RuntimeError, 'HTTP 403'):
            pilot.publish([(row, None, self.integrity) for row in rows])
        self.upload.assert_not_called()

    def test_only_rate_limits_may_retry_and_are_bounded(self):
        self.open.side_effect = pilot.urllib.error.HTTPError('url', 429, 'rate', {}, None)
        with self.assertRaisesRegex(RuntimeError, 'HTTP 429'):
            pilot.publish([(self.row, None, self.integrity)])
        self.assertEqual(self.open.call_count, 3)
        self.assertEqual([c.args[0] for c in self.sleep.call_args_list], [1, 2])
        self.upload.assert_not_called()

    def test_missing_credentials_do_not_fall_back_to_each_other(self):
        del os.environ['NPM_READ_TOKEN']
        with self.assertRaisesRegex(ValueError, 'reader required'):
            pilot.publish([(self.row, None, self.integrity)])
        os.environ['NPM_READ_TOKEN'] = 'reader'
        del os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']
        with self.assertRaisesRegex(ValueError, 'publishing identity'):
            pilot.upload(self.row['name'], 'file.tgz')
        self.open.assert_not_called()
        self.upload.assert_not_called()


if __name__ == '__main__':
    unittest.main()
