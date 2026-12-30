import { waitForPublishedIntegrity } from './registry-publication.mjs';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  readdirSync,
  rmSync,
  writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const output = join(root, '.tmp/private-release');
const read = (path) => JSON.parse(readFileSync(path, 'utf8'));
const write = (path, value) => writeFileSync(path, `${JSON.stringify(value, null, 2)}\n`);
const run = (cmd, args, cwd = root) =>
  execFileSync(cmd, args, { cwd, encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 });
const hash = (path) => `sha512-${createHash('sha512').update(readFileSync(path)).digest('base64')}`;
const policy = read(join(root, 'tools/repository/standalone-integrity-policy.json'));
const selected = readdirSync(join(root, 'packages'))
  .map((name) => join(root, 'packages', name))
  .filter((path) => existsSync(join(path, 'package.json')))
  .map((path) => ({ path, manifest: read(join(path, 'package.json')) }))
  .filter(({ manifest }) => policy.acceptedPrivatePackages.includes(manifest.name));
assert.equal(selected.length, policy.acceptedPrivatePackages.length);
const version = selected[0].manifest.version;
const plan = read(join(root, '.github/pilot.json'));
const isNext = /^\d+\.\d+\.\d+-next\.[0-9.]+$/u.test(version);
const tag = isNext ? 'next' : 'pilot';
if (process.argv.includes('--next-only') || process.argv[2] === 'publish') {
  assert(isNext, 'Only prereleases can use the next channel');
}
if (!isNext) {
  assert.equal(version, plan.version);
  assert.match(version, /^\d+\.\d+\.\d+$/u);
  assert.equal(plan.access, 'restricted');
}
assert.deepEqual(
  plan.packages.map((row) => row.name).sort(),
  [...policy.acceptedPrivatePackages].sort(),
);
const targets = (value) =>
  typeof value === 'string' ? [value] : Object.values(value ?? {}).flatMap(targets);

async function prepare() {
  const { validatePackGraph, verifyPackManifestIntegrity } =
    await import('../packages/ops-engine/dist/pack.js');
  const seals = [];
  rmSync(output, { recursive: true, force: true });
  mkdirSync(output, { recursive: true });
  const packages = [];
  for (const { path, manifest } of selected) {
    assert.equal(manifest.version, version);
    assert.equal(manifest.publishConfig.access, 'restricted');
    assert.equal(manifest.publishConfig.tag, tag);
    assert.equal(manifest.publishConfig.registry, 'https://registry.npmjs.org/');
    assert(manifest.name.startsWith('@unisane/'));
    run('pnpm', ['pack', '--pack-destination', output], path);
    const archive = `${manifest.name.replace('@unisane/', 'unisane-')}-${version}.tgz`;
    const archivePath = join(output, archive);
    const paths = run('tar', ['-tzf', archivePath]).trim().split('\n');
    for (const file of paths) {
      assert(file.startsWith('package/') && !file.split('/').includes('..'));
      assert(
        !/(^|\/)(\.npmrc|\.env(?:\.[^/]*)?|node_modules|\.git)($|\/)/u.test(file),
        `Private file ${file}`,
      );
    }
    const packed = JSON.parse(run('tar', ['-xOf', archivePath, 'package/package.json']));
    assert.equal(packed.name, manifest.name);
    assert.equal(packed.version, version);
    assert.deepEqual(packed.publishConfig, manifest.publishConfig);
    const row = plan.packages.find(({ name }) => name === packed.name);
    const files = paths.filter((file) => /^package\/(core|pack)\.manifest\.json$/u.test(file));
    assert.deepEqual(files, row.manifest ? [`package/${row.manifest}`] : []);
    if (row.manifest) {
      const seal = JSON.parse(run('tar', ['-xOf', archivePath, files[0]]));
      seals.push(
        verifyPackManifestIntegrity(seal, {
          packageName: packed.name,
          installedVersion: version,
          trustedPackageNames: policy.acceptedPrivatePackages,
        }),
      );
    }
    for (const field of [
      'dependencies',
      'optionalDependencies',
      'peerDependencies',
      'devDependencies',
    ]) {
      for (const [name, coordinate] of Object.entries(packed[field] ?? {})) {
        assert(!/^(workspace:|file:|link:|catalog:)/u.test(coordinate));
        if (name.startsWith('@unisane/')) {
          assert(policy.acceptedPrivatePackages.includes(name), `Unreleased dependency ${name}`);
          assert.equal(coordinate, version);
        }
      }
    }
    for (const target of [...targets(packed.exports), ...targets(packed.bin)]) {
      assert(
        !target.includes('*') && paths.includes(`package/${target.replace(/^\.\//u, '')}`),
        `Missing export ${target}`,
      );
    }
    packages.push({ name: manifest.name, version, archive, integrity: hash(archivePath) });
  }
  assert.equal(validatePackGraph(seals).length, 7);
  const sourceCommit = run('git', ['rev-parse', 'HEAD']).trim();
  const sourceDirty = Boolean(run('git', ['status', '--porcelain']).trim());
  if (process.env.GITHUB_ACTIONS === 'true') {
    assert.equal(sourceCommit, process.env.GITHUB_SHA);
    assert.equal(sourceDirty, false);
  }
  write(join(output, 'receipt.json'), {
    sourceCommit,
    sourceDirty,
    sourceRun: process.env.GITHUB_RUN_ID,
    sourceAttempt: process.env.GITHUB_RUN_ATTEMPT,
    tag,
    access: plan.access,
    registryVerified: false,
    packages,
  });
  console.log(`Prepared ${packages.length} private Ops packages`);
}

function consumer() {
  const receipt = read(join(output, 'receipt.json'));
  assert.deepEqual(
    receipt.packages.map((entry) => entry.name).sort(),
    [...policy.acceptedPrivatePackages].sort(),
  );
  assert.equal(receipt.sourceCommit, run('git', ['rev-parse', 'HEAD']).trim());
  assert.equal(receipt.tag, tag);
  assert.equal(receipt.access, plan.access);
  const directory = mkdtempSync(join(tmpdir(), 'ops-private-consumer-'));
  try {
    const dependencies = Object.fromEntries(
      receipt.packages.map((entry, index) => {
        assert.equal(entry.version, version);
        assert.equal(
          entry.archive,
          `${entry.name.replace('@unisane/', 'unisane-')}-${version}.tgz`,
        );
        const archive = join(output, entry.archive);
        assert.equal(hash(archive), entry.integrity);
        // pnpm includes file coordinates in store names. Keep the source checkout path out of them.
        const localArchive = `candidate-${index}.tgz`;
        const copy = join(directory, localArchive);
        copyFileSync(archive, copy);
        assert.equal(hash(copy), entry.integrity);
        const packed = JSON.parse(run('tar', ['-xOf', copy, 'package/package.json']));
        assert.equal(packed.name, entry.name);
        assert.equal(packed.version, entry.version);
        return [entry.name, `file:./${localArchive}`];
      }),
    );
    write(join(directory, 'package.json'), {
      private: true,
      type: 'module',
      dependencies,
      pnpm: { overrides: dependencies },
    });
    writeFileSync(
      join(directory, '.npmrc'),
      'registry=https://registry.npmjs.org/\nauto-install-peers=false\n',
    );
    run('pnpm', ['install', '--ignore-scripts'], directory);
    for (const entry of receipt.packages) {
      const installed = read(join(directory, 'node_modules', entry.name, 'package.json'));
      assert.equal(installed.name, entry.name);
      assert.equal(installed.version, entry.version);
    }
    run(
      'node',
      [
        '--input-type=module',
        '-e',
        "await import('@unisane/ops/config'); await import('@unisane/growth'); await import('@unisane/web-runtime');",
      ],
      directory,
    );
    const info = JSON.parse(run('pnpm', ['exec', 'unisane-ops', 'info', '--json'], directory));
    assert.equal(info.result.cli.name, '@unisane/ops');
    assert.equal(info.result.cli.version, version);
    receipt.consumerVerified = true;
    write(join(output, 'receipt.json'), receipt);
    console.log('Isolated Ops install, imports and CLI passed');
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
}

async function publish() {
  const receipt = read(join(output, 'receipt.json'));
  assert.equal(process.env.GITHUB_ACTIONS, 'true');
  assert.equal(receipt.sourceCommit, process.env.GITHUB_SHA);
  assert.equal(receipt.sourceDirty, false);
  assert.equal(receipt.consumerVerified, true);
  assert.deepEqual(
    receipt.packages.map((entry) => entry.name).sort(),
    [...policy.acceptedPrivatePackages].sort(),
  );
  for (const entry of receipt.packages) {
    const path = join(output, entry.archive);
    assert.equal(hash(path), entry.integrity);
    const args = [
      'view',
      `${entry.name}@${version}`,
      'dist.integrity',
      '--prefer-online',
      '--json',
      '--registry=https://registry.npmjs.org/',
    ];
    let existing;
    try {
      existing = JSON.parse(run('npm', args, output));
    } catch (error) {
      assert(/E404/u.test(String(error.stdout ?? '')), `Registry lookup failed: ${entry.name}`);
    }
    if (existing)
      assert.equal(existing, entry.integrity, `Different archive already published: ${entry.name}`);
    else {
      run(
        'npm',
        [
          'publish',
          path,
          '--ignore-scripts',
          '--access=restricted',
          '--tag=next',
          '--registry=https://registry.npmjs.org/',
        ],
        output,
      );
    }
  }
  for (const entry of receipt.packages) {
    const args = [
      'view',
      `${entry.name}@${version}`,
      'dist.integrity',
      '--prefer-online',
      '--json',
      '--registry=https://registry.npmjs.org/',
    ];
    await waitForPublishedIntegrity(() => JSON.parse(run('npm', args, output)), entry.integrity);
    console.log(`Registry verified ${entry.name}@${version}`);
  }
  receipt.registryVerified = true;
  write(join(output, 'receipt.json'), receipt);
}

const mode = process.argv[2];
assert(['prepare', 'consumer', 'publish'].includes(mode));
await { prepare, consumer, publish }[mode]();
