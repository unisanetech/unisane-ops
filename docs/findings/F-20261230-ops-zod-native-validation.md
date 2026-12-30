---
id: F-20261230-ops-zod-native-validation
owner: unisane-ops
repository: unisane-ops
scope: workspace
role: finding
lifecycle: active
authority: supporting
provenance: observed
view: current
severity: MUST
status: in-progress
---

# Bound collection validation in Ops

[GHSA-mrhx-c7xc-m3w5](https://github.com/advisories/GHSA-mrhx-c7xc-m3w5)
affects the older Zod releases in the Ops dependency graph. A maximum on an
input array must reject excessive length before parsing individual entries.
Require native Zod 4.6.7 or a compatible patched release for every direct
consumer, including MCP. Keep the existing size limits and provider defaults.

String-keyed records now name both the key and value schema. Use `.prefault({})`
when a missing configuration object should inherit nested defaults. A terminal
`.default({})` would otherwise skip those defaults. The engine, host and MCP
share the same Growth report input contract.

## Acceptance

- Run Growth validation tests for synchronous and asynchronous oversized lists,
  accepted sizes, invalid entries and missing nested configuration.
- Check the lock, frozen installation, emitted declarations and packed dependencies.
  Confirm that no package in the consumer graph imports `zod/v3` or resolves
  an affected version. Apply any required fix in the owning package.
- Recheck repository integrity, affected package types, tests, builds and package
  contents. Track publication and downstream adoption separately.

## Verification on 30 December 2026

Task `T-aed3bc7c` updates the eleven runtime manifests and one development
manifest. The new lock resolves all twelve and the three MCP dependencies
to Zod 4.6.7. The package admission check passed.

[Main CI run 51942505937](https://github.com/unisanetech/unisane-ops/actions/runs/51942505937)
stopped at `pnpm check:generated` because the standalone integrity receipt
was stale. Regenerating the receipt fixed that check locally. A linked
checkout has a root `.git` file instead of a directory. The integrity check
now excludes this Git metadata in both forms. A regression checks that
editing a source file still fails in a linked checkout.

The guarded frozen install and two focused Growth tests passed. The first
`pnpm verify` reached a different console consumer lock digest. The prior
policy saved only a hash, so a complete historical package diff is unavailable.
The separate registry resolution matched the observed digest. It has 174
package entries with SHA-512 integrity. All 113 coordinates also present in
the root lock match its integrity. The consumer has no Zod dependency.

The reviewed external lock now lives in
[`console-consumer-lock.yaml`](../../tools/repository/console-consumer-lock.yaml).
Normal checks seed the disposable consumer from it and validate the policy
digest before fetch and after the offline frozen install. When refreshing
the UI or toolchain, run `pnpm check:console-external-consumer --fresh-lock`
to independently resolve the manifest from scratch. Both paths require the
same integrity, singleton, type, build, runtime, CSS and font checks. On drift,
review the new package graph before accepting a new lock and policy digest.
The existing UI consumer still includes `jspdf` 3.0.4 and `xlsx` 0.18.5.
Review those packages with the UI owner separately.

The pinned and fresh consumer checks passed. The next verification stopped
at web runtime lint. The Google tracking command queue needs the native
JavaScript Arguments object. The adapter now omits an unused rest parameter.
Only that queue write has a documented exception to the rest parameter rule.
The regression checks both consent updates and callback identity retrieval.

Lint and types passed. The Meta provider's offline check then exposed an
expired test credential. Growth correctly stopped service checks, while the
provider still showed the last stored active state. The projection now honors
the Growth expiry decision. Regression tests cover the last valid millisecond
and exact expiry, including the reconnect action and redaction. They control
the test clock only and require no live provider.

Full verification and preparation of the eleven private archives passed.
The consumer hit a filesystem component length limit when pnpm encoded an
absolute archive path in its store. It now copies each verified archive to
a short relative name in the disposable consumer. The consumer checks the
copy hash, packed identity and installed name and version before imports and
the CLI smoke test. The corrected consumer passed locally. The [first CI run](https://github.com/unisanetech/unisane-ops/actions/runs/52827314921) passed on the native validation commit. Its historical canary coordinate remains reserved for its original bytes.

The existing AWS dependency graph also includes `@smithy/core` 3.33.3.
[AWS documents a redaction issue](https://github.com/aws/aws-sdk-js-v3/issues/8393)
when an application supplies a custom logger. Ops source review found no
such logger. Upgrade that dependency to at least 3.38.1 and check downstream
logger configuration separately.

## Development toolchain

The old TypeScript parser imported minimatch 9.0.9. Both the [escaping advisory](https://github.com/advisories/GHSA-c859-jr93-m5j4) and the [matching advisory](https://github.com/advisories/GHSA-g3hv-75wg-m249) include that release. Select typescript-eslint 8.79.0 with its native minimatch 11 dependency. The lock selects 11.0.31 and retains the separate 3.1.5 consumer outside the affected ranges. The [toolchain CI run](https://github.com/unisanetech/unisane-ops/actions/runs/52832325778) passed on `5214510` with the original runtime package coordinates unchanged. Treat unrelated alerts as separate triage.


## Native private pilot

Task `T-e968c91e` assigns version `0.2.0` to the eleven approved Ops
packages under the restricted `pilot` tag. The [plan](../../.github/pilot.json)
pins the previous pilot integrity and expected `latest` for each owner. The
older pilot promoted historical registry bytes and cannot carry this change.
Use fresh archives built from the reviewed source. The hosted runtime and
console remain outside this release.

Run `pnpm verify`, `python3 -I -B tests/private-pilot.py`,
`node scripts/private-release.mjs prepare` and
`node scripts/private-release.mjs consumer`. Preparation verifies the seven
owner seals, the pack graph and exact internal versions in the archives.
The consumer installs those same archives, imports the expected entry points
and checks the CLI version. Retain the receipt and all eleven SHA-512 values.

The [protected manual workflow](../../.github/workflows/publish-private.yml)
requires confirmation `publish-pilot-0.2.0` and the successful main push CI
run ID as `source_run`. It checks the repository, revision, workflow and
attempt. The protected job uses npm trusted publishing with a sparse checkout.
It preflights every registry record before any upload, verifies downloads
and preserves the reviewed `latest` tags. After an interruption, reuse the
same successful CI run. A version conflict, modified archive, stale tag or
new revision requires review. Never replace an occupied version.

A CI artifact proves a package build. Require the registry receipt and
the consumer's exact frozen installation before treating adoption as complete.
No host, deployment, provider or console activation follows from this workflow.

## Private registry read recovery

The [first protected run](https://github.com/unisanetech/unisane-ops/actions/runs/52847501235)
reached the registry preflight and stopped on HTTP 400 at its first package
metadata request. No archive was uploaded. Task `T-d9f454c6` separates
registry reads from trusted publishing. The failed request alone cannot
establish which input the registry rejected.

Give only the protected Python step the existing `NPM_READ_TOKEN` secret
for metadata and tarball downloads. Read scoped names with a lowercase
`%2f`, forbid redirects, bypass stale cached metadata and verify downloaded
bytes. Retry only bounded rate limits on reads. Missing access, tag changes,
incorrect package identities and integrity mismatches stop the release.
The npm CLI runs in an empty directory with a separate home, no user npm
configuration and an explicit GitHub identity environment. It cannot inherit
the private reader or a legacy npm credential.

Use a fresh successful main CI run for the corrected source. Its archive,
source commit, workflow and attempt must match the protected dispatch.
Recheck all eleven previous pilot anchors and the existing latest tags.
Retain the successful registry receipt and reconcile each exact version
against the downloaded digest before adopting any package.

## Interpreting a partial publication

The [first corrected dispatch](https://github.com/unisanetech/unisane-ops/actions/runs/52851085930)
verified the registry preflight and published `@unisane/cloud@0.2.0`.
The [second dispatch](https://github.com/unisanetech/unisane-ops/actions/runs/52851527274)
verified those exact bytes before stopping again on `@unisane/framework-ops`
with `ENEEDAUTH`. The error identifies missing usable credentials at the
publish step. It does not identify the failed exchange or establish why it
failed. Do not republish an existing version.

Task `T-70ae2940` captures npm's verbose diagnostic stream in memory with
disk logging disabled. Only the reviewed package name, a fixed failure
category and an HTTP status from that package's registry token exchange
can appear in the exception. Keep raw npm streams, request URLs and
identity response bodies out of CI output and stored artifacts. A timeout
requires reconciliation before retry. Review the
[npm troubleshooting guidance](https://docs.npmjs.com/trusted-publishers/#troubleshooting)
for the affected package. Preserve the same workflow, environment,
approval and isolated credential boundaries.

For a diagnostic-only revision, compare each of the eleven fresh CI archive
digests against the reviewed set before dispatch. Stop on changed archives.
The protected job still verifies published versions and exact tags across
the full release before sending any pending package.
