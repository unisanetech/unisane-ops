import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = (...names) => JSON.parse(readFileSync(join(root, ...names), 'utf8'));
const plan = read('.github', 'pilot.json');
const policy = read('tools', 'repository', 'standalone-integrity-policy.json');

test('the private pilot contains exactly the approved owners and seven sealed manifests', () => {
  assert.equal(plan.repository, 'unisanetech/unisane-ops');
  assert.equal(plan.access, 'restricted');
  assert.match(plan.version, /^\d+\.\d+\.\d+$/u);
  assert.notEqual(plan.version, plan.previousPilot);
  assert.deepEqual(
    plan.packages.map((row) => row.name).sort(),
    [...policy.acceptedPrivatePackages].sort(),
  );
  const directories = readdirSync(join(root, 'packages'), { withFileTypes: true })
    .filter((item) => item.isDirectory())
    .map(({ name }) => [name, read('packages', name, 'package.json')]);
  for (const row of plan.packages) {
    const [directory, manifest] = directories.find(([, pkg]) => pkg.name === row.name);
    assert.equal(manifest.version, plan.version);
    assert.deepEqual(manifest.publishConfig, {
      registry: 'https://registry.npmjs.org/',
      access: 'restricted',
      tag: 'pilot',
    });
    assert.match(row.previousIntegrity, /^sha512-[A-Za-z0-9+/]{86}==$/u);
    assert.notEqual(row.latest, plan.version);
    if (row.manifest) {
      const seal = read('packages', directory, row.manifest);
      assert.equal(seal.packageName, row.name);
      assert.equal(seal.version, plan.version);
    }
  }
  assert.equal(plan.packages.filter((row) => row.manifest).length, 7);
});
