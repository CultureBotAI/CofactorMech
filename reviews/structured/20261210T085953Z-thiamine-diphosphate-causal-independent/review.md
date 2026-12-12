# Independent review of thiamine-diphosphate causal-graph additions at 7b5c5ac

- Review: 20261210T085953Z-thiamine-diphosphate-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:55:50Z
- Finished UTC: 2026-12-10T08:59:53Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 directed edge is supported within the declared experimental scope. No confirmed actionable finding was identified in the graph additions or appended history. Legacy relations remain outside this verdict.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition in one record, including chemical identity, source support, scope sufficiency and the appended history event.

Selection: Explicit one-record selection from the final nine-record organic-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7b5c5ac903c491ee8b6210e89877372ea13f880d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:thiamine-diphosphate | data/cofactors/thiamine-diphosphate.yaml # /causal_graphs | maintained | thiamine-diphosphate causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:thiamine-diphosphate | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:thiamine-diphosphate | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:thiamine-diphosphate | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:thiamine-diphosphate | All nine reviewed input sets match committed blobs, appended history sidecars are included, prior events and non-graph fields are unchanged, and selected source hashes match committed manifests. |

## Scientific And Domain Assessments

### Identity and speciation

identity: supported. Targets: CofactorMech:thiamine-diphosphate.

The ThDP reference reagent is not equated to a resolved solution protonation state or catalytic intermediate.

### conditional-reactivation

graph: supported. Targets: CofactorMech:thiamine-diphosphate.

The conditional ENABLES edge preserves magnesium and the studied apoenzyme as necessary experimental context.

### Experimental boundaries

scope: supported. Targets: CofactorMech:thiamine-diphosphate.

The graph concerns biochemical reactivation rather than ethanol production, cellular requirement or asserted elementary binding pathways.

### Sufficiency for the declared mechanism

completeness: supported. Targets: CofactorMech:thiamine-diphosphate.

One edge captures the observed restoration of activity. The model-dependent microscopic steps are appropriately omitted.

### Append-only curation history

provenance: supported. Targets: CofactorMech:thiamine-diphosphate.

The appended AI-agent event has a corresponding sidecar; the pre-existing record fields and earlier events are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/thiamine-diphosphate.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the only changes from the pre-tranche revision are the graph and appended event. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/thiamine-diphosphate/2026-12-10T085303Z-codex-84547c.yaml; Appended AI-agent curation event | supports | Sidecar read and included in pinned inputs; prior events remain unchanged. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:9532; Chemical definition, names, structure/charge where defined and ontology | supports | The named reference identity is correct; the ontology is not used as experimental evidence. |
| primary | https://pubmed.ncbi.nlm.nih.gov/2049073/; Abstract: apoenzyme preparation, cofactor-dependent reactivation and model distinction | supports | Cofactor-depleted Z. mobilis pyruvate decarboxylase is reactivated with ThDP and magnesium; the two alternative binding sequences are a proposed kinetic model. |

## Limits And Additional Notes

- Only the primary-study abstract was inspected. The supported verdict is bounded to its explicit claims; no full-text methodological or protonation-state assessment is claimed.
- The chemical reference identifier does not establish the exact assay or enzyme-bound protonation state. Redox forms, covalent derivatives and named members remain distinguished.
- Legacy ingredient, pathway and protein-trait relations were read for context and checked unchanged, but not scientifically reassessed.
- Three native tests were skipped. Validation and site integrity are structural checks and are separate from this scientific assessment.
- Drive publication of retained literature was not re-verified. Selected local source hashes match the committed curation manifests.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T085953Z-thiamine-diphosphate-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of thiamine-diphosphate causal-graph additions at 7b5c5ac
started_at: '2026-12-10T08:55:50Z'
finished_at: '2026-12-10T08:59:53Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author the maintained records. Provided prior general
    speciation advice, then independently inspected each final pinned record, its
    primary source and chemical identity.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 7b5c5ac903c491ee8b6210e89877372ea13f880d
  state: git_commit
  inputs:
  - path: data/cofactors/thiamine-diphosphate.yaml
    sha256: bb81734ea838a47399643756d6af987a4efbd735863d1fb0795517651ba5a888
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/thiamine-diphosphate/2026-12-10T085303Z-codex-84547c.yaml
    sha256: 40395e44bf1d1c7a30e724f34ce9ae44313ed5d74dd214fed8b9b3529426d695
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:thiamine-diphosphate
  path: data/cofactors/thiamine-diphosphate.yaml
  selector: /causal_graphs
  label: thiamine-diphosphate causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/thiamine-diphosphate.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:thiamine-diphosphate
  summary: 243 tests passed and 3 skipped; lint, 14-record validation and seed audit
    passed. Structural checks do not establish scientific truth.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:thiamine-diphosphate
  summary: All 22 governed artifacts match the immutable claw pin.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
- check_id: site
  name: Generated site integrity
  command: just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:thiamine-diphosphate
  summary: Read-only check passed for 14 records, 15 pages, local links and bound
    hashes.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
- check_id: pin
  name: Pinned input and prior-history preservation
  command: uv run python .temp/causal-20261210/review-organic-nine/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:thiamine-diphosphate
  summary: All nine reviewed input sets match committed blobs, appended history sidecars
    are included, prior events and non-graph fields are unchanged, and selected source
    hashes match committed manifests.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/thiamine-diphosphate.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Complete file read; the only changes from the pre-tranche revision are
    the graph and appended event.
  snapshot_sha256: bb81734ea838a47399643756d6af987a4efbd735863d1fb0795517651ba5a888
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/thiamine-diphosphate/2026-12-10T085303Z-codex-84547c.yaml
  locator: Appended AI-agent curation event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Sidecar read and included in pinned inputs; prior events remain unchanged.
  snapshot_sha256: 40395e44bf1d1c7a30e724f34ce9ae44313ed5d74dd214fed8b9b3529426d695
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:9532
  locator: Chemical definition, names, structure/charge where defined and ontology
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The named reference identity is correct; the ontology is not used as experimental
    evidence.
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2049073/
  locator: 'Abstract: apoenzyme preparation, cofactor-dependent reactivation and model
    distinction'
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Cofactor-depleted Z. mobilis pyruvate decarboxylase is reactivated with
    ThDP and magnesium; the two alternative binding sequences are a proposed kinetic
    model.
  snapshot_sha256: 87a59d5efe8463c814179736d715e8720d5a7a6205ccfd92d9241c9e8d0eedcd
assessments:
- assessment_id: identity
  area: identity
  topic: Identity and speciation
  outcome: supported
  summary: The ThDP reference reagent is not equated to a resolved solution protonation
    state or catalytic intermediate.
  target_ids:
  - CofactorMech:thiamine-diphosphate
  evidence_ids:
  - chemical
  - record
- assessment_id: conditional-reactivation
  area: graph
  topic: conditional-reactivation
  outcome: supported
  summary: The conditional ENABLES edge preserves magnesium and the studied apoenzyme
    as necessary experimental context.
  target_ids:
  - CofactorMech:thiamine-diphosphate
  evidence_ids:
  - primary
  - record
- assessment_id: scope
  area: scope
  topic: Experimental boundaries
  outcome: supported
  summary: The graph concerns biochemical reactivation rather than ethanol production,
    cellular requirement or asserted elementary binding pathways.
  target_ids:
  - CofactorMech:thiamine-diphosphate
  evidence_ids:
  - primary
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared mechanism
  outcome: supported
  summary: One edge captures the observed restoration of activity. The model-dependent
    microscopic steps are appropriately omitted.
  target_ids:
  - CofactorMech:thiamine-diphosphate
  evidence_ids:
  - primary
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only curation history
  outcome: supported
  summary: The appended AI-agent event has a corresponding sidecar; the pre-existing
    record fields and earlier events are preserved.
  target_ids:
  - CofactorMech:thiamine-diphosphate
  evidence_ids:
  - record
  - history
findings: []
actions: []
limitations:
- Only the primary-study abstract was inspected. The supported verdict is bounded
  to its explicit claims; no full-text methodological or protonation-state assessment
  is claimed.
- The chemical reference identifier does not establish the exact assay or enzyme-bound
  protonation state. Redox forms, covalent derivatives and named members remain distinguished.
- Legacy ingredient, pathway and protein-trait relations were read for context and
  checked unchanged, but not scientifically reassessed.
- Three native tests were skipped. Validation and site integrity are structural checks
  and are separate from this scientific assessment.
- Drive publication of retained literature was not re-verified. Selected local source
  hashes match the committed curation manifests.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
notes:
- No confirmed actionable findings in this bounded review. No GitHub issues were created,
  and no curation or status promotion was performed.
summary: The 1 directed edge is supported within the declared experimental scope.
  No confirmed actionable finding was identified in the graph additions or appended
  history. Legacy relations remain outside this verdict.
scope:
  description: Scientific review of the complete /causal_graphs addition in one record,
    including chemical identity, source support, scope sufficiency and the appended
    history event.
  selection: 'Explicit one-record selection from the final nine-record organic-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:thiamine-diphosphate
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
