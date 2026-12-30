---
title: "Task: Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts"
status: complete
owner: "ops-native-pilot"
id: T-e968c91e
scope: "workspace"
role: task
lifecycle: historical
authority: canonical
provenance: accepted
view: exception
risk: high-impact
proofSubject: task-closure
proofBaseline: baseline-7842f9c651555309
lastUpdated: 2026-12-30
---

# Task: Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts

## Changelog

- `2026-12-30`: Synchronized Task state `complete` from Skopos.

## Goal

Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts

## Acceptance

- All eleven stable package versions and seven manifest seals match, the isolated consumer verifies exact archives, and the protected release checks the complete set and preserves latest before registry publication.

## Non-Goals

- Local preparation and verification only. Any registry action and GitHub push follow separately. No deployment, production activation, public release or changes outside Ops.

## Constraints

- None declared.

## Admission And Workflow

- Workflow: `strict`
- Selected risk/detail: `high-impact` / `detailed`
- Recommended risk/detail: `high-impact` / `detailed`
- Selection source: `explicit-override`
- Reason: The goal contains high-impact signal: release.

## Owned Paths

- `.github/pilot.json`
- `.github/pilot.py`
- `.github/workflows/ci.yml`
- `.github/workflows/publish-private.yml`
- `docs/findings/F-20261230-ops-zod-native-validation.md`
- `docs/reference/generated/repository/standalone-repository-integrity.json`
- `packages/cloud/pack.manifest.json`
- `packages/cloud/package.json`
- `packages/framework-ops/package.json`
- `packages/growth/pack.manifest.json`
- `packages/growth/package.json`
- `packages/ops-engine/package.json`
- `packages/ops-mcp/package.json`
- `packages/provider-aws/pack.manifest.json`
- `packages/provider-aws/package.json`
- `packages/provider-cloudflare/pack.manifest.json`
- `packages/provider-cloudflare/package.json`
- `packages/provider-google/pack.manifest.json`
- `packages/provider-google/package.json`
- `packages/provider-meta/pack.manifest.json`
- `packages/provider-meta/package.json`
- `packages/unisane-ops/core.manifest.json`
- `packages/unisane-ops/package.json`
- `packages/web-runtime/package.json`
- `scripts/private-release.mjs`
- `tests/private-pilot.py`
- `tests/private-pilot.test.mjs`

## Ownership Expansions

- `2026-12-30T21:39:10.180Z` by `ops-native-pilot`: `.github/workflows/ci.yml` — Build and test the sealed stable package family in the unprivileged CI run whose exact archive and SHA are required for manual trusted publication.
- `2026-12-30T21:40:10.168Z` by `ops-native-pilot`: `tests/private-pilot.py` — Exercise the trusted release verifier and registry guard in process with synthetic package data, without credentials or external calls.

## Steps

- [x] **Record Task risk and detail before editing** (implementation, complete) — Confirm whether Task risk is light, standard, or high-impact. Keep the active Task current, use a Plan only for multi-Task direction, add a Decision for durable choices, and add or update a Finding for structural gaps.
- [x] **Review the current pattern in unisane-ops** (implementation, complete) — Use the compact references to confirm the current scope, command surface, and docs entrypoints before editing code.
- [x] **Implement the smallest scoped change** (implementation, complete) — Carry out "Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts" inside the resolved scope before widening impact to adjacent areas.
- [x] **Sync docs and instruction surfaces if touched** (docs, complete) — Keep docs, instruction mirrors, and generated project knowledge aligned with the implementation.

## Actions And Guards

- No Action or Guard is selected.

## Evidence And Readiness

- All eleven stable package versions and seven manifest seals match, the isolated consumer verifies exact archives, and the protected release checks the complete set and preserves latest before registry publication. (closure, agent-observation)

## Memory Obligations

- [complete] standard: High-impact work must review and synchronize the existing standard Memory for Scope workspace. (target: `docs/standards/13-unisane-ops-product-architecture-baseline.md`); resolution: reviewed-no-change

## Portable Task State

This machine-readable block is the durable source used to rebuild local Skopos state.

<!-- skopos:task-state:start -->
```json
{
  "schemaVersion": 1,
  "id": "T-e968c91e",
  "type": "task",
  "status": "durable",
  "generatedAt": "2026-12-30T21:38:30.488Z",
  "updatedAt": "2026-12-30T21:47:14.829Z",
  "planIds": [],
  "childTasks": [],
  "state": "complete",
  "detail": "detailed",
  "title": "Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts",
  "goal": "Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts",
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
      "All eleven stable package versions and seven manifest seals match, the isolated consumer verifies exact archives, and the protected release checks the complete set and preserves latest before registry publication."
    ],
    "nonGoals": [
      "Local preparation and verification only. Any registry action and GitHub push follow separately. No deployment, production activation, public release or changes outside Ops."
    ],
    "constraints": []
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
      "The goal contains high-impact signal: release."
    ],
    "signals": {
      "goalSignals": [
        "release"
      ],
      "ownedPathCount": 25,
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
    "baselineId": "baseline-7842f9c651555309"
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
      "detail": "Carry out \"Prepare and verify eleven restricted Ops packages on the native Zod release with a protected pilot workflow and source-bound SHA-512 receipts\" inside the resolved scope before widening impact to adjacent areas.",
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
      "acceptanceCriterion": "All eleven stable package versions and seven manifest seals match, the isolated consumer verifies exact archives, and the protected release checks the complete set and preserves latest before registry publication.",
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
      "resolutionReason": "This scoped release preserves the eleven-package boundary, one binary, provider and engine separation and sealed trusted pack protocol. The release-specific controls and proof belong to the native validation finding.",
      "resolvedAt": "2026-12-30T21:39:17.489Z",
      "resolvedByActorId": "ops-native-pilot"
    }
  ],
  "questions": [],
  "recommendations": [],
  "ownershipExpansions": [
    {
      "paths": [
        ".github/workflows/ci.yml"
      ],
      "reason": "Build and test the sealed stable package family in the unprivileged CI run whose exact archive and SHA are required for manual trusted publication.",
      "actorId": "ops-native-pilot",
      "recordedAt": "2026-12-30T21:39:10.180Z",
      "baselinePaths": [
        {
          "path": ".github/workflows/ci.yml",
          "digest": "20bf7b312c0b71db2dd82bef94fdd8c45ecacaef2050b558efbe081c72b8f069",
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
        "tests/private-pilot.py"
      ],
      "reason": "Exercise the trusted release verifier and registry guard in process with synthetic package data, without credentials or external calls.",
      "actorId": "ops-native-pilot",
      "recordedAt": "2026-12-30T21:40:10.168Z",
      "baselinePaths": [
        {
          "path": "tests/private-pilot.py",
          "digest": "c741529fff138771ffe43897f86e2e2b8d499014fabec9dec3d459ae8419bb24",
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
    ".github/pilot.json",
    ".github/pilot.py",
    ".github/workflows/ci.yml",
    ".github/workflows/publish-private.yml",
    "docs/findings/F-20261230-ops-zod-native-validation.md",
    "docs/reference/generated/repository/standalone-repository-integrity.json",
    "packages/cloud/pack.manifest.json",
    "packages/cloud/package.json",
    "packages/framework-ops/package.json",
    "packages/growth/pack.manifest.json",
    "packages/growth/package.json",
    "packages/ops-engine/package.json",
    "packages/ops-mcp/package.json",
    "packages/provider-aws/pack.manifest.json",
    "packages/provider-aws/package.json",
    "packages/provider-cloudflare/pack.manifest.json",
    "packages/provider-cloudflare/package.json",
    "packages/provider-google/pack.manifest.json",
    "packages/provider-google/package.json",
    "packages/provider-meta/pack.manifest.json",
    "packages/provider-meta/package.json",
    "packages/unisane-ops/core.manifest.json",
    "packages/unisane-ops/package.json",
    "packages/web-runtime/package.json",
    "scripts/private-release.mjs",
    "tests/private-pilot.py",
    "tests/private-pilot.test.mjs"
  ]
}
```
<!-- skopos:task-state:end -->
