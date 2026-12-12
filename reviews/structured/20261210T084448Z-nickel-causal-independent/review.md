# Independent review of nickel causal-graph additions at ccead6a

- Review: 20261210T084448Z-nickel-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:39:00Z
- Finished UTC: 2026-12-10T08:44:48Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 2 directed edges are supported within the stated experimental scope. The verdict covers /causal_graphs at the pinned commit, not the entire record or the corpus.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition in this one record, with identity and history-preservation cross-checks.

Selection: Explicit record selected from the first three graph-bearing records in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ccead6ac3a9dcdb394a2baeaea19422e8f76133e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:nickel | data/cofactors/nickel.yaml # /causal_graphs | maintained | nickel causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:nickel | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural results do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:nickel | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:nickel | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:nickel | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor anchor

identity: supported. Targets: CofactorMech:nickel.

The focal ChEBI ID and charge agree with the record and the metal species used in the cited context.

### Edge nickel-binding

graph: supported. Targets: CofactorMech:nickel.

The binding edge is supported by nickel occupancy in inactive preparations; it does not assert that binding alone produces activity.

### Edge activated-urease-catalysis

graph: supported. Targets: CofactorMech:nickel.

The catalysis edge retains the experimentally required nickel/CO2 treatment and partial activation scope.

### Organism and assay generalization

scope: supported. Targets: CofactorMech:nickel.

Purified K. aerogenes urease preparations under source nomenclature; no universal nickel-supply or cellular-growth claim.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/nickel.yaml; /causal_graphs and /curation_history | supports | Complete record read; graph additions and append-only event compared with the base revision. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:49786; Entity name, net charge and cofactor role | supports | The graph anchor denotes the same divalent ion as the parent cofactor record. |
| paper-7855593 | https://pubmed.ncbi.nlm.nih.gov/7855593/; Primary-study abstract; retained CBORG Valency response | supports | Primary abstract supports activation with nickel plus carbon dioxide. |
| paper-8611523 | https://pubmed.ncbi.nlm.nih.gov/8611523/; Primary-study abstract; retained CBORG Valency response | supports | Primary abstract distinguishes inactive nickel occupancy from partial activation under combined treatment. |

## Limits And Additional Notes

- Nickel study full texts were not inspected; both graph edges are restricted to observations explicitly stated in the primary-study abstracts.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait links, nor an all-record graph-completeness assessment.
- The native gate reports three skipped tests. Required schema/data/history, lint, seed and vendored gates completed successfully.
- External literature Drive publication was not re-verified; retained local source artifacts were checked by SHA-256 and source content.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084448Z-nickel-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of nickel causal-graph additions at ccead6a
started_at: '2026-12-10T08:39:00Z'
finished_at: '2026-12-10T08:44:48Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Separate context-aware reviewer; did not author the records
    or implementation and independently inspected pinned inputs, sources and tests.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: ccead6ac3a9dcdb394a2baeaea19422e8f76133e
  state: git_commit
  inputs:
  - path: data/cofactors/nickel.yaml
    sha256: 898c171e002d95370d657192e788f7f2cc11b121f9f105134adc91ec7f398a0d
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:nickel
  path: data/cofactors/nickel.yaml
  selector: /causal_graphs
  label: nickel causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:nickel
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
  - CofactorMech:nickel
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
  - CofactorMech:nickel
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
  - CofactorMech:nickel
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/nickel.yaml
  locator: /causal_graphs and /curation_history
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Complete record read; graph additions and append-only event compared with
    the base revision.
  snapshot_sha256: 898c171e002d95370d657192e788f7f2cc11b121f9f105134adc91ec7f398a0d
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:49786
  locator: Entity name, net charge and cofactor role
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: The graph anchor denotes the same divalent ion as the parent cofactor record.
- evidence_id: paper-7855593
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7855593/
  locator: Primary-study abstract; retained CBORG Valency response
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Primary abstract supports activation with nickel plus carbon dioxide.
  snapshot_sha256: e5f01b8467192022ba02e09b95f240302bf06b488f3ee05958445c00281cca6e
- evidence_id: paper-8611523
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8611523/
  locator: Primary-study abstract; retained CBORG Valency response
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Primary abstract distinguishes inactive nickel occupancy from partial activation
    under combined treatment.
  snapshot_sha256: 2a7a13539eca2dbd76bd4c78eeb249e5f30d5ce08bce4b93e2e1a6d34ee6e512
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor anchor
  outcome: supported
  summary: The focal ChEBI ID and charge agree with the record and the metal species
    used in the cited context.
  target_ids:
  - CofactorMech:nickel
  evidence_ids:
  - chemical
  - record
- assessment_id: nickel-binding
  area: graph
  topic: Edge nickel-binding
  outcome: supported
  summary: The binding edge is supported by nickel occupancy in inactive preparations;
    it does not assert that binding alone produces activity.
  target_ids:
  - CofactorMech:nickel
  evidence_ids:
  - paper-8611523
  - record
- assessment_id: activated-urease-catalysis
  area: graph
  topic: Edge activated-urease-catalysis
  outcome: supported
  summary: The catalysis edge retains the experimentally required nickel/CO2 treatment
    and partial activation scope.
  target_ids:
  - CofactorMech:nickel
  evidence_ids:
  - paper-7855593
  - paper-8611523
  - record
- assessment_id: scope
  area: scope
  topic: Organism and assay generalization
  outcome: supported
  summary: Purified K. aerogenes urease preparations under source nomenclature; no
    universal nickel-supply or cellular-growth claim.
  target_ids:
  - CofactorMech:nickel
  evidence_ids:
  - record
  - paper-7855593
  - paper-8611523
findings: []
actions: []
limitations:
- Nickel study full texts were not inspected; both graph edges are restricted to observations
  explicitly stated in the primary-study abstracts.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait
  links, nor an all-record graph-completeness assessment.
- The native gate reports three skipped tests. Required schema/data/history, lint,
  seed and vendored gates completed successfully.
- External literature Drive publication was not re-verified; retained local source
  artifacts were checked by SHA-256 and source content.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
notes:
- No confirmed actionable findings in this bounded review. No GitHub issues were created,
  and no curation or status promotion was performed.
summary: The 2 directed edges are supported within the stated experimental scope.
  The verdict covers /causal_graphs at the pinned commit, not the entire record or
  the corpus.
scope:
  description: Scientific review of the complete /causal_graphs addition in this one
    record, with identity and history-preservation cross-checks.
  selection: 'Explicit record selected from the first three graph-bearing records
    in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:nickel
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
