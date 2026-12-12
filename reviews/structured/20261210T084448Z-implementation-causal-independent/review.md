# Independent adversarial review of native causal-graph implementation at ccead6a

- Review: 20261210T084448Z-implementation-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:39:00Z
- Finished UTC: 2026-12-10T08:44:48Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

The inspected implementation preserves closed-schema validation, per-edge evidence, local-reference integrity and append-only native authoring. No confirmed actionable implementation finding was identified; this is not a scientific verdict.

## Scope And Provenance

Native graph schema, semantic validator, history recipe forwarding, HTML rendering and their regression tests.

Selection: Six maintained implementation files changed by the first three commits of PR #23.
Coverage: full; 6 reviewed / 6 in the declared population.
Source: git_commit at Git base ccead6ac3a9dcdb394a2baeaea19422e8f76133e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| implementation:1 | src/cofactormech/schema/cofactormech.yaml | maintained | src/cofactormech/schema/cofactormech.yaml |
| implementation:2 | src/cofactormech/validate.py | maintained | src/cofactormech/validate.py |
| implementation:3 | src/cofactormech/site_templates/record.html | maintained | src/cofactormech/site_templates/record.html |
| implementation:4 | justfile | maintained | justfile |
| implementation:5 | tests/test_native.py | maintained | tests/test_native.py |
| implementation:6 | tests/test_site.py | maintained | tests/test_site.py |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | implementation:1, implementation:2, implementation:3, implementation:4, implementation:5, implementation:6 | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural results do not establish scientific truth. |
| Pinned governance payload | passed | True | implementation:1, implementation:2, implementation:3, implementation:4, implementation:5, implementation:6 | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | implementation:1, implementation:2, implementation:3, implementation:4, implementation:5, implementation:6 | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | implementation:1, implementation:2, implementation:3, implementation:4, implementation:5, implementation:6 | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |
| Regression sensitivity under implementation reversion | passed | True | implementation:1, implementation:2, implementation:3, implementation:4, implementation:5, implementation:6 | Harness exited 0 after independently observing both expected failing pytest subprocesses (exit 1). |

## Scientific And Domain Assessments

### Closed graph and evidence structure

schema: supported. Targets: implementation:1.

Graph, node, edge and nested evidence fields are closed, typed and cardinality-checked; scientific evidence remains a curator judgement.

### Topology and chemical identity

graph: supported. Targets: implementation:2.

Duplicate IDs/relations, dangling endpoints, incompatible node kinds, self edges, wrong focal chemistry and unreachable nodes are rejected. Cycles are explicitly allowed.

### Evidence and scope in catalogue

representation: supported. Targets: implementation:3.

Graph text uses the existing autoescaped HTML environment and safe reference macro; all edge statements, evidence, organism context and limitations are rendered.

### Literal history metadata

provenance: supported. Targets: implementation:4.

Per-recipe positional forwarding preserves whitespace and shell metacharacters. The native writer retains complete graph data and append-only events.

### Native regression coverage

consistency: supported. Targets: implementation:5.

Tests exercise invalid graph shape, semantic integrity, writer persistence and literal argument transport; fresh-process negative controls demonstrate sensitivity.

### Rendered graph coverage

consistency: supported. Targets: implementation:6.

Site tests inspect graph statements, references, organism and limitations while preserving deterministic output and source downloads.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| code-1 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/schema/cofactormech.yaml; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| code-2 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/validate.py; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| code-3 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/site_templates/record.html; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| code-4 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/justfile; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| code-5 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/tests/test_native.py; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| code-6 | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/tests/test_site.py; Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd | supports | Inspected implementation and existing integration context. |
| negative-controls | .temp/causal-20261210/review-first-three/mutation/results.json; Fresh-process pytest runs in isolated copies | supports | Removing graph semantic validation failed 11 cases; restoring raw history interpolation failed the argument-preservation regression. |

## Limits And Additional Notes

- The graph field remains optional for legacy records; a structural pass does not certify full-corpus graph coverage or source truth.
- The implementation review does not activate the inert workflow candidate or establish deployment readiness.
- Remote CI was not used as proof in this review; branch-wide final checks and scientific review of later additions remain the parent task responsibility.
- Three native tests were skipped in the observed gate; completed required checks are recorded separately.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084448Z-implementation-causal-independent
kind: repository
repository: CultureBotAI/CofactorMech
title: Independent adversarial review of native causal-graph implementation at ccead6a
started_at: '2026-12-10T08:39:00Z'
finished_at: '2026-12-10T08:44:48Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Separate context-aware reviewer; did not author the records
    or implementation and independently inspected pinned inputs, sources and tests.
skill: .claude/skills/curate-cofactor/SKILL.md (independent PR review required by
  AGENTS.md)
completion: completed
verdict: pass_with_limitations
scientific_review: false
source:
  git_revision: ccead6ac3a9dcdb394a2baeaea19422e8f76133e
  state: git_commit
  inputs:
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: justfile
    sha256: 2620069b84ada551abbd6bdc9c9a9f09fa0d0f005e64135e0b4561de3eb4df53
    role: target
  - path: src/cofactormech/cli.py
    sha256: e5af98b4f88d3885bd112d6a114b4ffde7ac0f152e4da975394f8188144335cd
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: target
  - path: src/cofactormech/site.py
    sha256: 5d250753893c69319391bf8333cd5cae392082ab5b20126d2f2a447389fc9287
    role: context
  - path: src/cofactormech/site_templates/record.html
    sha256: c9e9d263099607cee221e276bbd484a16e4d43fc77f57825975d0f7300bdc5a1
    role: target
  - path: src/cofactormech/validate.py
    sha256: e59582c5193bf7b8754a533e4b2a0867482a6dbdd17d3e7df68cf4ccceb5b60e
    role: target
  - path: tests/test_native.py
    sha256: 60fcf9491cc38542276e61fb4faafe95743d0fbff1e21c3f9a4e9da1139d5d53
    role: target
  - path: tests/test_site.py
    sha256: 29e1ed7aadfce42643d7cbb3159d9c0773aeba66d25a9dc62fdea7812d65a349
    role: target
targets:
- target_id: implementation:1
  path: src/cofactormech/schema/cofactormech.yaml
  label: src/cofactormech/schema/cofactormech.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/schema/cofactormech.yaml
    role: maintained implementation
- target_id: implementation:2
  path: src/cofactormech/validate.py
  label: src/cofactormech/validate.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/validate.py
    role: maintained implementation
- target_id: implementation:3
  path: src/cofactormech/site_templates/record.html
  label: src/cofactormech/site_templates/record.html
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/site_templates/record.html
    role: maintained implementation
- target_id: implementation:4
  path: justfile
  label: justfile
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: justfile
    role: maintained implementation
- target_id: implementation:5
  path: tests/test_native.py
  label: tests/test_native.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_native.py
    role: maintained implementation
- target_id: implementation:6
  path: tests/test_site.py
  label: tests/test_site.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_site.py
    role: maintained implementation
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  summary: 243 tests passed and 3 skipped; lint, 14-record validation and seed audit
    passed. Structural results do not establish scientific truth.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  summary: All 22 governed artifacts match the immutable claw pin.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: site
  name: Generated site integrity
  command: just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  summary: Read-only check passed for 14 records, 15 pages, local links and bound
    hashes.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: pin
  name: Pinned input and prior-history preservation
  command: uv run python .temp/causal-20261210/review-first-three/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: negative-controls
  name: Regression sensitivity under implementation reversion
  command: uv run python .temp/causal-20261210/review-first-three/mutation_checks.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  summary: Harness exited 0 after independently observing both expected failing pytest
    subprocesses (exit 1).
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: code-1
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/schema/cofactormech.yaml
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
- evidence_id: code-2
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/validate.py
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: e59582c5193bf7b8754a533e4b2a0867482a6dbdd17d3e7df68cf4ccceb5b60e
- evidence_id: code-3
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/src/cofactormech/site_templates/record.html
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: c9e9d263099607cee221e276bbd484a16e4d43fc77f57825975d0f7300bdc5a1
- evidence_id: code-4
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/justfile
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: 2620069b84ada551abbd6bdc9c9a9f09fa0d0f005e64135e0b4561de3eb4df53
- evidence_id: code-5
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/tests/test_native.py
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: 60fcf9491cc38542276e61fb4faafe95743d0fbff1e21c3f9a4e9da1139d5d53
- evidence_id: code-6
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/tests/test_site.py
  locator: Complete file and diff from 1af737829b74a619610a7ee81972357d7fe178fd
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Inspected implementation and existing integration context.
  snapshot_sha256: 29e1ed7aadfce42643d7cbb3159d9c0773aeba66d25a9dc62fdea7812d65a349
- evidence_id: negative-controls
  kind: validation
  reference: .temp/causal-20261210/review-first-three/mutation/results.json
  locator: Fresh-process pytest runs in isolated copies
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Removing graph semantic validation failed 11 cases; restoring raw history
    interpolation failed the argument-preservation regression.
  snapshot_sha256: 39ef7d939831f18b74c728c59442e1ddfafa8f3a6e00ee77a9c61d93064c6fd6
assessments:
- assessment_id: shape
  area: schema
  topic: Closed graph and evidence structure
  outcome: supported
  summary: Graph, node, edge and nested evidence fields are closed, typed and cardinality-checked;
    scientific evidence remains a curator judgement.
  target_ids:
  - implementation:1
  evidence_ids:
  - code-1
  - code-5
- assessment_id: integrity
  area: graph
  topic: Topology and chemical identity
  outcome: supported
  summary: Duplicate IDs/relations, dangling endpoints, incompatible node kinds, self
    edges, wrong focal chemistry and unreachable nodes are rejected. Cycles are explicitly
    allowed.
  target_ids:
  - implementation:2
  evidence_ids:
  - code-2
  - code-5
  - negative-controls
- assessment_id: rendering
  area: representation
  topic: Evidence and scope in catalogue
  outcome: supported
  summary: Graph text uses the existing autoescaped HTML environment and safe reference
    macro; all edge statements, evidence, organism context and limitations are rendered.
  target_ids:
  - implementation:3
  evidence_ids:
  - code-3
  - code-6
- assessment_id: arguments
  area: provenance
  topic: Literal history metadata
  outcome: supported
  summary: Per-recipe positional forwarding preserves whitespace and shell metacharacters.
    The native writer retains complete graph data and append-only events.
  target_ids:
  - implementation:4
  evidence_ids:
  - code-4
  - code-5
  - negative-controls
- assessment_id: native-tests
  area: consistency
  topic: Native regression coverage
  outcome: supported
  summary: Tests exercise invalid graph shape, semantic integrity, writer persistence
    and literal argument transport; fresh-process negative controls demonstrate sensitivity.
  target_ids:
  - implementation:5
  evidence_ids:
  - code-5
  - negative-controls
- assessment_id: site-tests
  area: consistency
  topic: Rendered graph coverage
  outcome: supported
  summary: Site tests inspect graph statements, references, organism and limitations
    while preserving deterministic output and source downloads.
  target_ids:
  - implementation:6
  evidence_ids:
  - code-6
findings: []
actions: []
limitations:
- The graph field remains optional for legacy records; a structural pass does not
  certify full-corpus graph coverage or source truth.
- The implementation review does not activate the inert workflow candidate or establish
  deployment readiness.
- Remote CI was not used as proof in this review; branch-wide final checks and scientific
  review of later additions remain the parent task responsibility.
- Three native tests were skipped in the observed gate; completed required checks
  are recorded separately.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
notes:
- No confirmed actionable findings in this bounded review. No GitHub issues were created,
  and no curation or status promotion was performed.
summary: The inspected implementation preserves closed-schema validation, per-edge
  evidence, local-reference integrity and append-only native authoring. No confirmed
  actionable implementation finding was identified; this is not a scientific verdict.
scope:
  description: Native graph schema, semantic validator, history recipe forwarding,
    HTML rendering and their regression tests.
  selection: 'Six maintained implementation files changed by the first three commits
    of PR #23.'
  coverage: full
  population_size: 6
  reviewed_target_ids:
  - implementation:1
  - implementation:2
  - implementation:3
  - implementation:4
  - implementation:5
  - implementation:6
  exclusions:
  - target: Later curation batches, complete corpus science, deployment and runtime
      workflow activation
    reason: Outside this pinned implementation review.
```
