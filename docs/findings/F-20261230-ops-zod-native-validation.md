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
the CLI smoke test. Repeat verification, the isolated archive consumer and
CI on the corrected revision still need confirmation. The existing canary
version identifies a prior release. New publication requires a fresh version,
new package seals and separate approval.

The existing AWS dependency graph also includes `@smithy/core` 3.33.3.
[AWS documents a redaction issue](https://github.com/aws/aws-sdk-js-v3/issues/8393)
when an application supplies a custom logger. Ops source review found no
such logger. Upgrade that dependency to at least 3.38.1 and check downstream
logger configuration separately.

## Development toolchain

The old TypeScript parser imported minimatch 9.0.9. Both the [escaping advisory](https://github.com/advisories/GHSA-c859-jr93-m5j4) and the [matching advisory](https://github.com/advisories/GHSA-g3hv-75wg-m249) include that release. Select typescript-eslint 8.79.0 with its native minimatch 11 dependency. The lock selects 11.0.31 and retains the separate 3.1.5 consumer outside the affected ranges. Keep the eleven runtime archive manifests and private coordinates unchanged. Verify the shared dependency graph, frozen installation, generated inventory and full repository checks before merging. Treat unrelated alerts as separate triage.
