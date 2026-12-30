---
title: "Task: Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements"
status: complete
owner: "zod-owner-native"
id: T-aed3bc7c
scope: "workspace"
role: task
lifecycle: historical
authority: canonical
provenance: accepted
view: exception
risk: high-impact
proofSubject: task-closure
proofBaseline: baseline-296085229d1aa1d6
lastUpdated: 2026-12-30
---

# Task: Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements

## Changelog

- `2026-12-30`: Synchronized Task state `complete` from Skopos.

## Goal

Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements

## Acceptance

- Ops owns its schemas with native Zod 4.6.7 or compatible fixes and the lock excludes older validation runtimes.
- Synchronous and asynchronous size rejection and provider defaults have tests and package, integrity and type checks pass.

## Non-Goals

- No external publication, release workflow change, deployment or unrelated checkout edits.

## Constraints

- Use supported package coordinates, preserve permissions and published contract behavior, and keep existing owner work intact.

## Admission And Workflow

- Workflow: `strict`
- Selected risk/detail: `high-impact` / `detailed`
- Recommended risk/detail: `high-impact` / `detailed`
- Selection source: `explicit-override`
- Reason: Declared ownership spans 36 paths.

## Owned Paths

- `apps/hosted-runtime/package.json`
- `docs/findings/F-20261230-ops-zod-native-validation.md`
- `docs/reference/generated/repository/standalone-repository-integrity.json`
- `packages/cloud/package.json`
- `packages/cloud/src/cloudflare-resources.ts`
- `packages/growth/package.json`
- `packages/growth/src/config.ts`
- `packages/growth/src/gtm/evidence.ts`
- `packages/growth/src/marketing/registry/load-registries.ts`
- `packages/growth/src/marketing/schema/ads-plan.ts`
- `packages/growth/src/marketing/schema/conversion-registry.ts`
- `packages/growth/src/marketing/schema/event-registry.ts`
- `packages/growth/src/marketing/schema/execution-context.ts`
- `packages/growth/src/marketing/schema/report.ts`
- `packages/growth/src/marketing/tracking/audit-observations.ts`
- `packages/growth/src/reports/history.ts`
- `packages/growth/src/reports/input.ts`
- `packages/growth/src/seo/schema/config.ts`
- `packages/growth/src/validation.test.ts`
- `packages/hosted-postgresql/package.json`
- `packages/ops-engine/package.json`
- `packages/ops-engine/src/actions.ts`
- `packages/ops-engine/src/hosted-credentials.ts`
- `packages/ops-mcp/package.json`
- `packages/provider-aws/package.json`
- `packages/provider-aws/src/config-schema.ts`
- `packages/provider-cloudflare/package.json`
- `packages/provider-cloudflare/src/index.ts`
- `packages/provider-google/package.json`
- `packages/provider-meta/package.json`
- `packages/provider-meta/src/meta/connection.test.ts`
- `packages/provider-meta/src/meta/connection.ts`
- `packages/unisane-ops/package.json`
- `packages/unisane-ops/src/config/schema.ts`
- `packages/web-runtime/package.json`
- `packages/web-runtime/src/contracts/tracking-observation.ts`
- `packages/web-runtime/src/conversions/delivery/contract.ts`
- `packages/web-runtime/src/tracking/__tests__/gtm.test.ts`
- `packages/web-runtime/src/tracking/next/gtm.ts`
- `pnpm-lock.yaml`
- `scripts/check-console-external-consumer.mjs`
- `scripts/check-repository-integrity.mjs`
- `scripts/private-release.mjs`
- `tests/console-external-consumer.test.mjs`
- `tests/repository-integrity.test.mjs`
- `tools/repository/console-consumer-lock.yaml`
- `tools/repository/console-release-boundary-policy.json`
- `tools/skopos/actions/console-release-boundary-check.yaml`
- `tools/skopos/guards/console-release-boundary-check.yaml`

## Ownership Expansions

- `2026-12-30T17:54:23.159Z` by `zod-owner-native`: `scripts/check-repository-integrity.mjs`, `tests/repository-integrity.test.mjs` — Make the Zod lock and source digest independent of a linked checkout’s Git pointer. Prove that real source drift still fails in the same checkout.
- `2026-12-30T18:39:55.216Z` by `zod-owner-native`: `scripts/check-console-external-consumer.mjs`, `tests/console-external-consumer.test.mjs`, `tools/repository/console-consumer-lock.yaml`, `tools/repository/console-release-boundary-policy.json`, `tools/skopos/actions/console-release-boundary-check.yaml`, `tools/skopos/guards/console-release-boundary-check.yaml` — Fix the external consumer lock drift found by Ops verification. Preserve all release acceptance checks and freeze the reviewed transitive registry graph.
- `2026-12-30T18:47:01.980Z` by `zod-owner-native`: `packages/web-runtime/src/tracking/__tests__/gtm.test.ts`, `packages/web-runtime/src/tracking/next/gtm.ts` — Resolve the web-runtime lint failure found by Ops verification. Preserve the Google command queue callback identity and native arguments contract and check both in the existing regression.
- `2026-12-30T18:54:28.239Z` by `zod-owner-native`: `packages/provider-meta/src/meta/connection.test.ts`, `packages/provider-meta/src/meta/connection.ts` — Fix the offline Meta connection presentation uncovered by Ops verification. Honor the assessed expiry of a previously active credential and retain the original service and privacy checks at a deterministic time.
- `2026-12-30T18:58:05.990Z` by `zod-owner-native`: `scripts/private-release.mjs` — Correct the Ops private consumer ENAMETOOLONG on long checkout paths with short staged archive names and exact copy, manifest and installed identity checks. No publication or workflow change.

## Steps

- [x] **Record Task risk and detail before editing** (implementation, complete) — Confirm whether Task risk is light, standard, or high-impact. Keep the active Task current, use a Plan only for multi-Task direction, add a Decision for durable choices, and add or update a Finding for structural gaps.
- [x] **Review the current pattern in unisane-ops** (implementation, complete) — Use the compact references to confirm the current scope, command surface, and docs entrypoints before editing code.
- [x] **Implement the smallest scoped change** (implementation, complete) — Carry out "Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements" inside the resolved scope before widening impact to adjacent areas.
- [x] **Sync docs and instruction surfaces if touched** (docs, complete) — Keep docs, instruction mirrors, and generated project knowledge aligned with the implementation.

## Actions And Guards

- No Action or Guard is selected.

## Evidence And Readiness

- Ops owns its schemas with native Zod 4.6.7 or compatible fixes and the lock excludes older validation runtimes. (closure, agent-observation)
- Synchronous and asynchronous size rejection and provider defaults have tests and package, integrity and type checks pass. (closure, agent-observation)

## Memory Obligations

- [complete] standard: High-impact work must review and synchronize the existing standard Memory for Scope workspace. (target: `docs/standards/13-unisane-ops-product-architecture-baseline.md`); resolution: reviewed-no-change

## Portable Task State

This machine-readable block is the durable source used to rebuild local Skopos state.

<!-- skopos:task-state:start -->
```json
{
  "schemaVersion": 1,
  "id": "T-aed3bc7c",
  "type": "task",
  "status": "durable",
  "generatedAt": "2026-12-30T17:51:00.496Z",
  "updatedAt": "2026-12-30T19:01:53.934Z",
  "planIds": [],
  "childTasks": [],
  "state": "complete",
  "detail": "detailed",
  "title": "Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements",
  "goal": "Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements",
  "scope": {
    "query": "workspace",
    "matchedBy": "id",
    "scope": {
      "id": "workspace",
      "kind": "workspace",
      "title": "unisane-ops",
      "path": ".",
      "aliases": [
        "root",
        "unisane-ops"
      ],
      "summary": "unisane-ops (public-package-product).",
      "confidence": "high",
      "ancestorIds": [],
      "profile": "public-package-product",
      "memoryRoot": "docs",
      "codeRoots": [
        "."
      ],
      "dependsOn": [],
      "owners": [
        "ops-maintainers"
      ]
    }
  },
  "contract": {
    "acceptanceCriteria": [
      "Ops owns its schemas with native Zod 4.6.7 or compatible fixes and the lock excludes older validation runtimes.",
      "Synchronous and asynchronous size rejection and provider defaults have tests and package, integrity and type checks pass."
    ],
    "nonGoals": [
      "No external publication, release workflow change, deployment or unrelated checkout edits."
    ],
    "constraints": [
      "Use supported package coordinates, preserve permissions and published contract behavior, and keep existing owner work intact."
    ]
  },
  "risk": "high-impact",
  "admission": {
    "recommendedRisk": "high-impact",
    "recommendedDetail": "detailed",
    "selectedRisk": "high-impact",
    "selectedDetail": "detailed",
    "selectionSource": "explicit-override",
    "workflow": "strict",
    "reasons": [
      "Declared ownership spans 36 paths."
    ],
    "signals": {
      "goalSignals": [],
      "ownedPathCount": 36,
      "affectedScopeIds": [
        "workspace"
      ],
      "impactCategories": [
        "docs",
        "workspace-file"
      ],
      "proofSubjectKind": "task-closure"
    }
  },
  "proofSubject": {
    "kind": "task-closure",
    "baselineId": "baseline-296085229d1aa1d6"
  },
  "priority": 0,
  "dependencyTaskIds": [],
  "steps": [
    {
      "id": "step-record-task-risk",
      "kind": "implementation",
      "title": "Record Task risk and detail before editing",
      "detail": "Confirm whether Task risk is light, standard, or high-impact. Keep the active Task current, use a Plan only for multi-Task direction, add a Decision for durable choices, and add or update a Finding for structural gaps.",
      "status": "complete"
    },
    {
      "id": "step-review-current-pattern",
      "kind": "implementation",
      "title": "Review the current pattern in unisane-ops",
      "detail": "Use the compact references to confirm the current scope, command surface, and docs entrypoints before editing code.",
      "status": "complete"
    },
    {
      "id": "step-implement-scoped-change",
      "kind": "implementation",
      "title": "Implement the smallest scoped change",
      "detail": "Carry out \"Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements\" inside the resolved scope before widening impact to adjacent areas.",
      "status": "complete"
    },
    {
      "id": "step-sync-knowledge",
      "kind": "docs",
      "title": "Sync docs and instruction surfaces if touched",
      "detail": "Keep docs, instruction mirrors, and generated project knowledge aligned with the implementation.",
      "status": "complete"
    }
  ],
  "selectedActions": [],
  "selectedGuardIds": [],
  "evidenceRequirements": [
    {
      "id": "acceptance-1",
      "acceptanceCriterion": "Ops owns its schemas with native Zod 4.6.7 or compatible fixes and the lock excludes older validation runtimes.",
      "phase": "closure",
      "actionIds": [],
      "guardIds": [],
      "evidence": "agent-observation"
    },
    {
      "id": "acceptance-2",
      "acceptanceCriterion": "Synchronous and asynchronous size rejection and provider defaults have tests and package, integrity and type checks pass.",
      "phase": "closure",
      "actionIds": [],
      "guardIds": [],
      "evidence": "agent-observation"
    }
  ],
  "memoryObligations": [
    {
      "id": "memory-standard-2653e0fd89",
      "role": "standard",
      "reason": "High-impact work must review and synchronize the existing standard Memory for Scope workspace.",
      "status": "complete",
      "targetPath": "docs/standards/13-unisane-ops-product-architecture-baseline.md",
      "resolution": "reviewed-no-change",
      "resolutionReason": "The existing standard defines transport-neutral schemas and typed action boundaries. Migrating their validator and preserving nested defaults leaves the owner boundaries intact. The new finding records affected dependencies and review criteria.",
      "resolvedAt": "2026-12-30T17:55:10.455Z",
      "resolvedByActorId": "zod-owner-native"
    }
  ],
  "questions": [],
  "recommendations": [
    {
      "id": "start-bounded-child-task",
      "title": "Start a bounded child Task",
      "summary": "The Task may be drifting from its admitted subject because ownership expanded 5 times. Keep this Task intact and move the suggested paths into focused follow-up work.",
      "priority": "medium",
      "actionKind": "start-child-task",
      "command": "skopos task child start 'T-aed3bc7c' 'Continue Use native Zod 4 for Ops validation, preserve nested defaults and reject oversized lists before visiting their elements as bounded follow-up work' . --scope 'workspace' --own 'packages/provider-meta/src/meta/connection.test.ts' --own 'packages/provider-meta/src/meta/connection.ts' --own 'packages/web-runtime/src/tracking/__tests__/gtm.test.ts' --own 'packages/web-runtime/src/tracking/next/gtm.ts' --own 'scripts/check-console-external-consumer.mjs' --own 'scripts/check-repository-integrity.mjs' --own 'scripts/private-release.mjs' --own 'tests/console-external-consumer.test.mjs' --own 'tests/repository-integrity.test.mjs' --own 'tools/repository/console-consumer-lock.yaml' --own 'tools/repository/console-release-boundary-policy.json' --own 'tools/skopos/actions/console-release-boundary-check.yaml' --own 'tools/skopos/guards/console-release-boundary-check.yaml' --reason 'The Task may be drifting from its admitted subject because ownership expanded 5 times.' --actor 'zod-owner-native'",
      "ownedPaths": [
        "packages/provider-meta/src/meta/connection.test.ts",
        "packages/provider-meta/src/meta/connection.ts",
        "packages/web-runtime/src/tracking/__tests__/gtm.test.ts",
        "packages/web-runtime/src/tracking/next/gtm.ts",
        "scripts/check-console-external-consumer.mjs",
        "scripts/check-repository-integrity.mjs",
        "scripts/private-release.mjs",
        "tests/console-external-consumer.test.mjs",
        "tests/repository-integrity.test.mjs",
        "tools/repository/console-consumer-lock.yaml",
        "tools/repository/console-release-boundary-policy.json",
        "tools/skopos/actions/console-release-boundary-check.yaml",
        "tools/skopos/guards/console-release-boundary-check.yaml"
      ],
      "scopeId": "workspace",
      "reason": "The Task may be drifting from its admitted subject because ownership expanded 5 times.",
      "blocking": false,
      "status": "open"
    }
  ],
  "ownershipExpansions": [
    {
      "paths": [
        "scripts/check-repository-integrity.mjs",
        "tests/repository-integrity.test.mjs"
      ],
      "reason": "Make the Zod lock and source digest independent of a linked checkout’s Git pointer. Prove that real source drift still fails in the same checkout.",
      "actorId": "zod-owner-native",
      "recordedAt": "2026-12-30T17:54:23.159Z",
      "baselinePaths": [
        {
          "path": "scripts/check-repository-integrity.mjs",
          "digest": "1e9198da0415e93e309f7fad686b41e56025d64bec836644be871732ea711ae8",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tests/repository-integrity.test.mjs",
          "digest": "5dc0bcd27ec224eed2c26b35eb26c706358ef811c28c131b62131aec943bfce2",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        }
      ],
      "classification": "within-scope",
      "priorScopeId": "workspace",
      "nextScopeId": "workspace",
      "affectedScopeIds": [
        "workspace"
      ]
    },
    {
      "paths": [
        "scripts/check-console-external-consumer.mjs",
        "tests/console-external-consumer.test.mjs",
        "tools/repository/console-consumer-lock.yaml",
        "tools/repository/console-release-boundary-policy.json",
        "tools/skopos/actions/console-release-boundary-check.yaml",
        "tools/skopos/guards/console-release-boundary-check.yaml"
      ],
      "reason": "Fix the external consumer lock drift found by Ops verification. Preserve all release acceptance checks and freeze the reviewed transitive registry graph.",
      "actorId": "zod-owner-native",
      "recordedAt": "2026-12-30T18:39:55.216Z",
      "baselinePaths": [
        {
          "path": "scripts/check-console-external-consumer.mjs",
          "digest": "07b58355ecafc4d84b200f669c2da176ffd13dc6df393c109b92cdb76921e0ef",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tests/console-external-consumer.test.mjs",
          "digest": "041034ffc1d389640c2f0332bb7d3e30b959f96f3b603221de2351138199a3f9",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tools/repository/console-consumer-lock.yaml",
          "digest": "c741529fff138771ffe43897f86e2e2b8d499014fabec9dec3d459ae8419bb24",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tools/repository/console-release-boundary-policy.json",
          "digest": "dea133170c47a601c8119e7958d7ea76cbd59c43b3aa17a2c7cfc5dc5df5b6e5",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tools/skopos/actions/console-release-boundary-check.yaml",
          "digest": "eba2dcc7ba72356ee934c5822f2f5b3f1c2b78703b5f8b1fd45c6d8ede282286",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "tools/skopos/guards/console-release-boundary-check.yaml",
          "digest": "488890d4d8c0e81be675dd682eeead5f418fb21d0720f73c9850f959bc26e39f",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        }
      ],
      "classification": "within-scope",
      "priorScopeId": "workspace",
      "nextScopeId": "workspace",
      "affectedScopeIds": [
        "workspace"
      ]
    },
    {
      "paths": [
        "packages/web-runtime/src/tracking/__tests__/gtm.test.ts",
        "packages/web-runtime/src/tracking/next/gtm.ts"
      ],
      "reason": "Resolve the web-runtime lint failure found by Ops verification. Preserve the Google command queue callback identity and native arguments contract and check both in the existing regression.",
      "actorId": "zod-owner-native",
      "recordedAt": "2026-12-30T18:47:01.980Z",
      "baselinePaths": [
        {
          "path": "packages/web-runtime/src/tracking/__tests__/gtm.test.ts",
          "digest": "ba629d30136c50c5d6092a6bef0eec03e2c0ef66235094db4ed712a1d692d3ea",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "packages/web-runtime/src/tracking/next/gtm.ts",
          "digest": "b37b6ff978b296a7cbd089c5b098ede97f4bee3fbf23a7d59c0e6e13d6b55e03",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        }
      ],
      "classification": "within-scope",
      "priorScopeId": "workspace",
      "nextScopeId": "workspace",
      "affectedScopeIds": [
        "workspace"
      ]
    },
    {
      "paths": [
        "packages/provider-meta/src/meta/connection.test.ts",
        "packages/provider-meta/src/meta/connection.ts"
      ],
      "reason": "Fix the offline Meta connection presentation uncovered by Ops verification. Honor the assessed expiry of a previously active credential and retain the original service and privacy checks at a deterministic time.",
      "actorId": "zod-owner-native",
      "recordedAt": "2026-12-30T18:54:28.239Z",
      "baselinePaths": [
        {
          "path": "packages/provider-meta/src/meta/connection.test.ts",
          "digest": "fe8d6f59871ae8ba191681c0c1da623646f2101183b9e83f220644460d8b341c",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        },
        {
          "path": "packages/provider-meta/src/meta/connection.ts",
          "digest": "acdba0226a29a7bf4cc2401f6d35793635ea0e559d55ded57ec9be7b791c2547",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        }
      ],
      "classification": "within-scope",
      "priorScopeId": "workspace",
      "nextScopeId": "workspace",
      "affectedScopeIds": [
        "workspace"
      ]
    },
    {
      "paths": [
        "scripts/private-release.mjs"
      ],
      "reason": "Correct the Ops private consumer ENAMETOOLONG on long checkout paths with short staged archive names and exact copy, manifest and installed identity checks. No publication or workflow change.",
      "actorId": "zod-owner-native",
      "recordedAt": "2026-12-30T18:58:05.990Z",
      "baselinePaths": [
        {
          "path": "scripts/private-release.mjs",
          "digest": "39e02a1ed7e2e1788816ac1cc7249f1f413e3360b4093c5e3c334cc83e7a3a21",
          "digestAlgorithm": "skopos-path-v2-code-unit-segment-dfs"
        }
      ],
      "classification": "within-scope",
      "priorScopeId": "workspace",
      "nextScopeId": "workspace",
      "affectedScopeIds": [
        "workspace"
      ]
    }
  ],
  "declaredOwnedPaths": [
    "apps/hosted-runtime/package.json",
    "docs/findings/F-20261230-ops-zod-native-validation.md",
    "docs/reference/generated/repository/standalone-repository-integrity.json",
    "packages/cloud/package.json",
    "packages/cloud/src/cloudflare-resources.ts",
    "packages/growth/package.json",
    "packages/growth/src/config.ts",
    "packages/growth/src/gtm/evidence.ts",
    "packages/growth/src/marketing/registry/load-registries.ts",
    "packages/growth/src/marketing/schema/ads-plan.ts",
    "packages/growth/src/marketing/schema/conversion-registry.ts",
    "packages/growth/src/marketing/schema/event-registry.ts",
    "packages/growth/src/marketing/schema/execution-context.ts",
    "packages/growth/src/marketing/schema/report.ts",
    "packages/growth/src/marketing/tracking/audit-observations.ts",
    "packages/growth/src/reports/history.ts",
    "packages/growth/src/reports/input.ts",
    "packages/growth/src/seo/schema/config.ts",
    "packages/growth/src/validation.test.ts",
    "packages/hosted-postgresql/package.json",
    "packages/ops-engine/package.json",
    "packages/ops-engine/src/actions.ts",
    "packages/ops-engine/src/hosted-credentials.ts",
    "packages/ops-mcp/package.json",
    "packages/provider-aws/package.json",
    "packages/provider-aws/src/config-schema.ts",
    "packages/provider-cloudflare/package.json",
    "packages/provider-cloudflare/src/index.ts",
    "packages/provider-google/package.json",
    "packages/provider-meta/package.json",
    "packages/provider-meta/src/meta/connection.test.ts",
    "packages/provider-meta/src/meta/connection.ts",
    "packages/unisane-ops/package.json",
    "packages/unisane-ops/src/config/schema.ts",
    "packages/web-runtime/package.json",
    "packages/web-runtime/src/contracts/tracking-observation.ts",
    "packages/web-runtime/src/conversions/delivery/contract.ts",
    "packages/web-runtime/src/tracking/__tests__/gtm.test.ts",
    "packages/web-runtime/src/tracking/next/gtm.ts",
    "pnpm-lock.yaml",
    "scripts/check-console-external-consumer.mjs",
    "scripts/check-repository-integrity.mjs",
    "scripts/private-release.mjs",
    "tests/console-external-consumer.test.mjs",
    "tests/repository-integrity.test.mjs",
    "tools/repository/console-consumer-lock.yaml",
    "tools/repository/console-release-boundary-policy.json",
    "tools/skopos/actions/console-release-boundary-check.yaml",
    "tools/skopos/guards/console-release-boundary-check.yaml"
  ]
}
```
<!-- skopos:task-state:end -->
