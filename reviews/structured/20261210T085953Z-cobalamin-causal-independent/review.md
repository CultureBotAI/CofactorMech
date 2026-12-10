# Independent review of cobalamin causal-graph additions at 7b5c5ac

- Review: 20261210T085953Z-cobalamin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:55:50Z
- Finished UTC: 2026-12-10T08:59:53Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 2 directed edges are supported within the declared experimental scope. No confirmed actionable finding was identified in the graph additions or appended history. Legacy relations remain outside this verdict.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition in one record, including chemical identity, source support, scope sufficiency and the appended history event.

Selection: Explicit one-record selection from the final nine-record organic-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7b5c5ac903c491ee8b6210e89877372ea13f880d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:cobalamin | data/cofactors/cobalamin.yaml # /causal_graphs | maintained | cobalamin causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:cobalamin | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:cobalamin | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:cobalamin | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:cobalamin | All nine reviewed input sets match committed blobs, appended history sidecars are included, prior events and non-graph fields are unchanged, and selected source hashes match committed manifests. |

## Scientific And Domain Assessments

### Identity and speciation

identity: supported. Targets: CofactorMech:cobalamin.

The oxidation-unspecified anchor is restricted to its verified cob(I)alamin member; the separately identified AdoCbl product is not an alias for the class.

### pduo-adenosylation

graph: supported. Targets: CofactorMech:cobalamin.

Component omission, spectra and photolysis support conversion of cob(I)alamin to AdoCbl by the active inclusion-body preparation.

### adocbl-mutant-growth

graph: supported. Targets: CofactorMech:cobalamin.

Separately supplied AdoCbl permits BE121 growth under the tested conditions without restoring the wild-type rate.

### Experimental boundaries

scope: supported. Targets: CofactorMech:cobalamin.

The graph distinguishes the E. coli expression preparation from S. enterica LT2-derived BE121 and does not imply experimental transfer between the two assays.

### Sufficiency for the declared mechanism

completeness: supported. Targets: CofactorMech:cobalamin.

The observed conversion and separate product-supported growth endpoint are sufficient within the declared conditions; no continuous material-transfer experiment or universal requirement is claimed.

### Append-only curation history

provenance: supported. Targets: CofactorMech:cobalamin.

The appended AI-agent event has a corresponding sidecar; the pre-existing record fields and earlier events are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/cobalamin.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the only changes from the pre-tranche revision are the graph and appended event. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/cobalamin/2026-12-10T085459Z-codex-f7cf78.yaml; Appended AI-agent curation event | supports | Sidecar read and included in pinned inputs; prior events remain unchanged. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:30411; Chemical definition, names, structure/charge where defined and ontology | supports | The named reference identity is correct; the ontology is not used as experimental evidence. |
| primary | https://pubmed.ncbi.nlm.nih.gov/11160088/; Abstract and full-text methods/results; Figures 3 and 5 | supports | The primary study distinguishes PduO-mediated cob(I)alamin adenosylation from AdoCbl supplementation of the double mutant. |
| cob-i | https://www.ebi.ac.uk/chebi/CHEBI:15982; Definition and outgoing is-a relation | supports | Cob(I)alamin is explicitly a member of CHEBI:30411. |
| adocbl | https://www.ebi.ac.uk/chebi/CHEBI:18408; Names, definition and ontology | supports | Cobamamide is the separately identified adenosylcobalamin product. |
| fulltext | https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/; Table 1; assay and growth methods; PduO activity and partial growth rescue results; Figures 3 and 5 captions | supports | The methods, controls and product identification support the two distinct experimental edges. |

## Limits And Additional Notes

- Primary full text was inspected through retained and independently refreshed PMC extraction; figure captions and textual results were assessed without re-estimating plotted values.
- The chemical reference identifier does not establish the exact assay or enzyme-bound protonation state. Redox forms, covalent derivatives and named members remain distinguished.
- Legacy ingredient, pathway and protein-trait relations were read for context and checked unchanged, but not scientifically reassessed.
- Three native tests were skipped. Validation and site integrity are structural checks and are separate from this scientific assessment.
- Drive publication of retained literature was not re-verified. Selected local source hashes match the committed curation manifests.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T085953Z-cobalamin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of cobalamin causal-graph additions at 7b5c5ac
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
  - path: data/cofactors/cobalamin.yaml
    sha256: 1754196d1d63c2f1e2d60ae9f9304d22f03dde77b2600a615f95ca9efb46368a
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/cobalamin/2026-12-10T085459Z-codex-f7cf78.yaml
    sha256: 4130954040d823455d6652eae29f510c356c9165b7d2f9cf137cb774746274be
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:cobalamin
  path: data/cofactors/cobalamin.yaml
  selector: /causal_graphs
  label: cobalamin causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cobalamin.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cobalamin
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
  - CofactorMech:cobalamin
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
  - CofactorMech:cobalamin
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
  - CofactorMech:cobalamin
  summary: All nine reviewed input sets match committed blobs, appended history sidecars
    are included, prior events and non-graph fields are unchanged, and selected source
    hashes match committed manifests.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/cobalamin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Complete file read; the only changes from the pre-tranche revision are
    the graph and appended event.
  snapshot_sha256: 1754196d1d63c2f1e2d60ae9f9304d22f03dde77b2600a615f95ca9efb46368a
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/cobalamin/2026-12-10T085459Z-codex-f7cf78.yaml
  locator: Appended AI-agent curation event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Sidecar read and included in pinned inputs; prior events remain unchanged.
  snapshot_sha256: 4130954040d823455d6652eae29f510c356c9165b7d2f9cf137cb774746274be
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30411
  locator: Chemical definition, names, structure/charge where defined and ontology
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The named reference identity is correct; the ontology is not used as experimental
    evidence.
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11160088/
  locator: Abstract and full-text methods/results; Figures 3 and 5
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The primary study distinguishes PduO-mediated cob(I)alamin adenosylation
    from AdoCbl supplementation of the double mutant.
  snapshot_sha256: c7f5a08cc74de766e0df7297be2e47aa8ab99bf2aada9439d860f7e306b11dca
- evidence_id: cob-i
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:15982
  locator: Definition and outgoing is-a relation
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Cob(I)alamin is explicitly a member of CHEBI:30411.
- evidence_id: adocbl
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:18408
  locator: Names, definition and ontology
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Cobamamide is the separately identified adenosylcobalamin product.
- evidence_id: fulltext
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/
  locator: Table 1; assay and growth methods; PduO activity and partial growth rescue
    results; Figures 3 and 5 captions
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The methods, controls and product identification support the two distinct
    experimental edges.
  snapshot_sha256: 8c281d95e59d2d3a3cd680871ca8c7d752a60f3cbfda16b5e067261df3f37c49
assessments:
- assessment_id: identity
  area: identity
  topic: Identity and speciation
  outcome: supported
  summary: The oxidation-unspecified anchor is restricted to its verified cob(I)alamin
    member; the separately identified AdoCbl product is not an alias for the class.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - chemical
  - record
  - cob-i
  - adocbl
- assessment_id: pduo-adenosylation
  area: graph
  topic: pduo-adenosylation
  outcome: supported
  summary: Component omission, spectra and photolysis support conversion of cob(I)alamin
    to AdoCbl by the active inclusion-body preparation.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - primary
  - fulltext
  - record
- assessment_id: adocbl-mutant-growth
  area: graph
  topic: adocbl-mutant-growth
  outcome: supported
  summary: Separately supplied AdoCbl permits BE121 growth under the tested conditions
    without restoring the wild-type rate.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - primary
  - fulltext
  - record
- assessment_id: scope
  area: scope
  topic: Experimental boundaries
  outcome: supported
  summary: The graph distinguishes the E. coli expression preparation from S. enterica
    LT2-derived BE121 and does not imply experimental transfer between the two assays.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - primary
  - fulltext
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared mechanism
  outcome: supported
  summary: The observed conversion and separate product-supported growth endpoint
    are sufficient within the declared conditions; no continuous material-transfer
    experiment or universal requirement is claimed.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - primary
  - fulltext
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only curation history
  outcome: supported
  summary: The appended AI-agent event has a corresponding sidecar; the pre-existing
    record fields and earlier events are preserved.
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - record
  - history
findings: []
actions: []
limitations:
- Primary full text was inspected through retained and independently refreshed PMC
  extraction; figure captions and textual results were assessed without re-estimating
  plotted values.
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
summary: The 2 directed edges are supported within the declared experimental scope.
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
  - CofactorMech:cobalamin
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
