---
title: "Task: Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development"
status: complete
owner: "zod-owner-native"
id: T-f78b27ac
scope: "workspace"
role: task
lifecycle: historical
authority: canonical
provenance: accepted
view: exception
risk: standard
proofSubject: task-closure
proofBaseline: baseline-1cf9eaa6a4d62213
lastUpdated: 2026-12-30
---

# Task: Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development

## Changelog

- `2026-12-30`: Synchronized Task state `complete` from Skopos.

## Goal

Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development

## Acceptance

- Frozen install, zero affected minimatch versions, no changed shared dependency or private archive pin and complete Ops verification

## Non-Goals

- No publication or hosted changes, no edits to product runtime or developer rules

## Constraints

- None declared.

## Admission And Workflow

- Workflow: `tracked`
- Selected risk/detail: `standard` / `standard`
- Recommended risk/detail: `standard` / `standard`
- Selection source: `explicit-override`
- Reason: The work changes multiple paths, durable guidance, configuration, or a normal coordinated surface.

## Owned Paths

- `docs/findings/F-20261230-ops-zod-native-validation.md`
- `docs/reference/generated/repository/standalone-repository-integrity.json`
- `package.json`
- `pnpm-lock.yaml`

## Ownership Expansions

- None recorded.

## Steps

- [x] **Record Task risk and detail before editing** (implementation, complete) — Confirm whether Task risk is light, standard, or high-impact. Keep the active Task current, use a Plan only for multi-Task direction, add a Decision for durable choices, and add or update a Finding for structural gaps.
- [x] **Review the current pattern in unisane-ops** (implementation, complete) — Use the compact references to confirm the current scope, command surface, and docs entrypoints before editing code.
- [x] **Implement the smallest scoped change** (implementation, complete) — Carry out "Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development" inside the resolved scope before widening impact to adjacent areas.
- [x] **Sync docs and instruction surfaces if touched** (docs, complete) — Keep docs, instruction mirrors, and generated project knowledge aligned with the implementation.

## Actions And Guards

- No Action or Guard is selected.

## Evidence And Readiness

- Frozen install, zero affected minimatch versions, no changed shared dependency or private archive pin and complete Ops verification (closure, agent-observation)

## Memory Obligations

- No durable Memory obligation is inferred.

## Portable Task State

This machine-readable block is the durable source used to rebuild local Skopos state.

<!-- skopos:task-state:start -->
```json
{
  "schemaVersion": 1,
  "id": "T-f78b27ac",
  "type": "task",
  "status": "durable",
  "generatedAt": "2026-12-30T20:07:47.942Z",
  "updatedAt": "2026-12-30T20:10:52.836Z",
  "planIds": [],
  "childTasks": [],
  "state": "complete",
  "detail": "standard",
  "title": "Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development",
  "goal": "Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development",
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
      "Frozen install, zero affected minimatch versions, no changed shared dependency or private archive pin and complete Ops verification"
    ],
    "nonGoals": [
      "No publication or hosted changes, no edits to product runtime or developer rules"
    ],
    "constraints": []
  },
  "risk": "standard",
  "admission": {
    "recommendedRisk": "standard",
    "recommendedDetail": "standard",
    "selectedRisk": "standard",
    "selectedDetail": "standard",
    "selectionSource": "explicit-override",
    "workflow": "tracked",
    "reasons": [
      "The work changes multiple paths, durable guidance, configuration, or a normal coordinated surface."
    ],
    "signals": {
      "goalSignals": [],
      "ownedPathCount": 4,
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
    "baselineId": "baseline-1cf9eaa6a4d62213"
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
      "detail": "Carry out \"Update the Ops ESLint parser toolchain to remove the same two affected minimatch paths from local development\" inside the resolved scope before widening impact to adjacent areas.",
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
      "acceptanceCriterion": "Frozen install, zero affected minimatch versions, no changed shared dependency or private archive pin and complete Ops verification",
      "phase": "closure",
      "actionIds": [],
      "guardIds": [],
      "evidence": "agent-observation"
    }
  ],
  "memoryObligations": [],
  "questions": [],
  "recommendations": [],
  "declaredOwnedPaths": [
    "docs/findings/F-20261230-ops-zod-native-validation.md",
    "docs/reference/generated/repository/standalone-repository-integrity.json",
    "package.json",
    "pnpm-lock.yaml"
  ]
}
```
<!-- skopos:task-state:end -->
