"""Offline tests for the trusted Ops publisher. No GitHub or npm credentials."""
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
        self.reader = self.enterContext(patch.object(pilot, 'reader', return_value='test'))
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
        states = [registry_entry(self.row), registry_entry(self.row, self.integrity)]
        with patch.object(pilot, 'registry', side_effect=states), patch.object(pilot.time, 'sleep'):
            pilot.publish([(self.row, path, self.integrity)])
        self.publish.assert_called_once()
        args = self.publish.call_args.args[0]
        self.assertEqual(args[args.index('--tag') + 1], 'pilot')
        self.assertEqual(args[args.index('--access') + 1], 'restricted')
        self.assertIn('--ignore-scripts', args)
        self.request.assert_called_once()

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


if __name__ == '__main__':
    unittest.main()
