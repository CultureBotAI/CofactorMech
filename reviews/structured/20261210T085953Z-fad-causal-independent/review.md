# Independent review of fad causal-graph additions at 7b5c5ac

- Review: 20261210T085953Z-fad-causal-independent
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
| CofactorMech:fad | data/cofactors/fad.yaml # /causal_graphs | maintained | fad causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:fad | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:fad | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:fad | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:fad | All nine reviewed input sets match committed blobs, appended history sidecars are included, prior events and non-graph fields are unchanged, and selected source hashes match committed manifests. |

## Scientific And Domain Assessments

### Identity and speciation

identity: supported. Targets: CofactorMech:fad.

Oxidized FAD is the reference reconstitution reagent, without assignment of fixed protonation or redox state through turnover.

### fad-dependent-recovery

graph: supported. Targets: CofactorMech:fad.

FAD addition and measured activity recovery support the conditional ENABLES edge.

### Experimental boundaries

scope: supported. Targets: CofactorMech:fad.

The source organism name P. cepacia is retained; NADH and the other assay components remain required.

### Sufficiency for the declared mechanism

completeness: supported. Targets: CofactorMech:fad.

One edge adequately captures the measured restoration endpoint. It does not purport to encode all flavin chemistry or a necessary later conformational step.

### Append-only curation history

provenance: supported. Targets: CofactorMech:fad.

The appended AI-agent event has a corresponding sidecar; the pre-existing record fields and earlier events are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/fad.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the only changes from the pre-tranche revision are the graph and appended event. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/fad/2026-12-10T085349Z-codex-0ccb3b.yaml; Appended AI-agent curation event | supports | Sidecar read and included in pinned inputs; prior events remain unchanged. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:16238; Chemical definition, names, structure/charge where defined and ontology | supports | The named reference identity is correct; the ontology is not used as experimental evidence. |
| primary | https://pubmed.ncbi.nlm.nih.gov/6693380/; Abstract: FAD stoichiometry, NADH effect, and activity recovery at 6 and 23 degrees C | supports | The apoenzyme binds one FAD per monomer; activity recovery tracks binding at the reported temperatures, and the later slow transition does not materially improve catalysis. |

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
review_id: 20261210T085953Z-fad-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of fad causal-graph additions at 7b5c5ac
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
  - path: data/cofactors/fad.yaml
    sha256: 31c731c4c04c330852cfc99ffee65180e972da0344e13e115c44c9eb38311f5e
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/fad/2026-12-10T085349Z-codex-0ccb3b.yaml
    sha256: 804cd982b43f78b79048d04679e60e925c8123a0910f2db08e8f49aa1ce8173b
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:fad
  path: data/cofactors/fad.yaml
  selector: /causal_graphs
  label: fad causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fad.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:fad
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
  - CofactorMech:fad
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
  - CofactorMech:fad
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
  - CofactorMech:fad
  summary: All nine reviewed input sets match committed blobs, appended history sidecars
    are included, prior events and non-graph fields are unchanged, and selected source
    hashes match committed manifests.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/fad.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Complete file read; the only changes from the pre-tranche revision are
    the graph and appended event.
  snapshot_sha256: 31c731c4c04c330852cfc99ffee65180e972da0344e13e115c44c9eb38311f5e
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/fad/2026-12-10T085349Z-codex-0ccb3b.yaml
  locator: Appended AI-agent curation event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Sidecar read and included in pinned inputs; prior events remain unchanged.
  snapshot_sha256: 804cd982b43f78b79048d04679e60e925c8123a0910f2db08e8f49aa1ce8173b
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:16238
  locator: Chemical definition, names, structure/charge where defined and ontology
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The named reference identity is correct; the ontology is not used as experimental
    evidence.
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/6693380/
  locator: 'Abstract: FAD stoichiometry, NADH effect, and activity recovery at 6 and
    23 degrees C'
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The apoenzyme binds one FAD per monomer; activity recovery tracks binding
    at the reported temperatures, and the later slow transition does not materially
    improve catalysis.
  snapshot_sha256: 3ddcf5a49bf20ee768a360ba58246171930f4595d236a6c22b8550b08ac0ab07
assessments:
- assessment_id: identity
  area: identity
  topic: Identity and speciation
  outcome: supported
  summary: Oxidized FAD is the reference reconstitution reagent, without assignment
    of fixed protonation or redox state through turnover.
  target_ids:
  - CofactorMech:fad
  evidence_ids:
  - chemical
  - record
- assessment_id: fad-dependent-recovery
  area: graph
  topic: fad-dependent-recovery
  outcome: supported
  summary: FAD addition and measured activity recovery support the conditional ENABLES
    edge.
  target_ids:
  - CofactorMech:fad
  evidence_ids:
  - primary
  - record
- assessment_id: scope
  area: scope
  topic: Experimental boundaries
  outcome: supported
  summary: The source organism name P. cepacia is retained; NADH and the other assay
    components remain required.
  target_ids:
  - CofactorMech:fad
  evidence_ids:
  - primary
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared mechanism
  outcome: supported
  summary: One edge adequately captures the measured restoration endpoint. It does
    not purport to encode all flavin chemistry or a necessary later conformational
    step.
  target_ids:
  - CofactorMech:fad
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
  - CofactorMech:fad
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
  - CofactorMech:fad
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
