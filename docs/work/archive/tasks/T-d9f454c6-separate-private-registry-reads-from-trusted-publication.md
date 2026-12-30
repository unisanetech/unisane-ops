---
title: "Task: Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation"
status: complete
owner: "ops-pilot-read"
id: T-d9f454c6
scope: "workspace"
role: task
lifecycle: historical
authority: canonical
provenance: accepted
view: exception
risk: high-impact
proofSubject: task-closure
proofBaseline: baseline-23bcb5d7389d8180
lastUpdated: 2026-12-30
---

# Task: Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation

## Changelog

- `2026-12-30`: Synchronized Task state `complete` from Skopos.

## Goal

Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation

## Acceptance

- Read metadata and package bytes only with the dedicated private reader. Fail closed on missing access, mismatched identity or invalid reads. Use an isolated allowlisted OIDC write environment without npm credentials. Keep the main CI, archive integrity and tag checks.

## Non-Goals

- Local workflow repair only. No package payload changes, live reads, publication, deployment or token changes.

## Constraints

- None declared.

## Admission And Workflow

- Workflow: `strict`
- Selected risk/detail: `high-impact` / `detailed`
- Recommended risk/detail: `standard` / `standard`
- Selection source: `explicit-override`
- Reason: The work changes multiple paths, durable guidance, configuration, or a normal coordinated surface.
- Reason: The caller explicitly selected high-impact; Skopos recommended standard and kept both values visible.

## Owned Paths

- `.github/pilot.py`
- `.github/workflows/publish-private.yml`
- `docs/findings/F-20261230-ops-zod-native-validation.md`
- `docs/reference/generated/repository/standalone-repository-integrity.json`
- `tests/private-pilot.py`

## Ownership Expansions

- None recorded.

## Steps

- [x] **Record Task risk and detail before editing** (implementation, complete) — Confirm whether Task risk is light, standard, or high-impact. Keep the active Task current, use a Plan only for multi-Task direction, add a Decision for durable choices, and add or update a Finding for structural gaps.
- [x] **Review the current pattern in unisane-ops** (implementation, complete) — Use the compact references to confirm the current scope, command surface, and docs entrypoints before editing code.
- [x] **Implement the smallest scoped change** (implementation, complete) — Carry out "Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation" inside the resolved scope before widening impact to adjacent areas.
- [x] **Sync docs and instruction surfaces if touched** (docs, complete) — Keep docs, instruction mirrors, and generated project knowledge aligned with the implementation.

## Actions And Guards

- No Action or Guard is selected.

## Evidence And Readiness

- Read metadata and package bytes only with the dedicated private reader. Fail closed on missing access, mismatched identity or invalid reads. Use an isolated allowlisted OIDC write environment without npm credentials. Keep the main CI, archive integrity and tag checks. (closure, agent-observation)

## Memory Obligations

- [complete] standard: High-impact work must review and synchronize the existing standard Memory for Scope workspace. (target: `docs/standards/13-unisane-ops-product-architecture-baseline.md`); resolution: reviewed-no-change

## Portable Task State

This machine-readable block is the durable source used to rebuild local Skopos state.

<!-- skopos:task-state:start -->
```json
{
  "schemaVersion": 1,
  "id": "T-d9f454c6",
  "type": "task",
  "status": "durable",
  "generatedAt": "2026-12-30T22:08:12.770Z",
  "updatedAt": "2026-12-30T22:10:12.305Z",
  "planIds": [],
  "childTasks": [],
  "state": "complete",
  "detail": "detailed",
  "title": "Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation",
  "goal": "Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation",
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
      "Read metadata and package bytes only with the dedicated private reader. Fail closed on missing access, mismatched identity or invalid reads. Use an isolated allowlisted OIDC write environment without npm credentials. Keep the main CI, archive integrity and tag checks."
    ],
    "nonGoals": [
      "Local workflow repair only. No package payload changes, live reads, publication, deployment or token changes."
    ],
    "constraints": []
  },
  "risk": "high-impact",
  "admission": {
    "recommendedRisk": "standard",
    "recommendedDetail": "standard",
    "selectedRisk": "high-impact",
    "selectedDetail": "detailed",
    "selectionSource": "explicit-override",
    "workflow": "strict",
    "reasons": [
      "The work changes multiple paths, durable guidance, configuration, or a normal coordinated surface.",
      "The caller explicitly selected high-impact; Skopos recommended standard and kept both values visible."
    ],
    "signals": {
      "goalSignals": [],
      "ownedPathCount": 5,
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
    "baselineId": "baseline-23bcb5d7389d8180"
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
      "detail": "Carry out \"Separate private registry reads from trusted publication to correct Ops 0.2.0 pilot preflight and validate fail-closed isolation\" inside the resolved scope before widening impact to adjacent areas.",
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
      "acceptanceCriterion": "Read metadata and package bytes only with the dedicated private reader. Fail closed on missing access, mismatched identity or invalid reads. Use an isolated allowlisted OIDC write environment without npm credentials. Keep the main CI, archive integrity and tag checks.",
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
      "resolutionReason": "The owner and trusted publishing model, operator approvals and package boundary remain unchanged. The workflow credential split and failed run belong to the release finding.",
      "resolvedAt": "2026-12-30T22:08:47.088Z",
      "resolvedByActorId": "ops-pilot-read"
    }
  ],
  "questions": [],
  "recommendations": [],
  "declaredOwnedPaths": [
    ".github/pilot.py",
    ".github/workflows/publish-private.yml",
    "docs/findings/F-20261230-ops-zod-native-validation.md",
    "docs/reference/generated/repository/standalone-repository-integrity.json",
    "tests/private-pilot.py"
  ]
}
```
<!-- skopos:task-state:end -->
