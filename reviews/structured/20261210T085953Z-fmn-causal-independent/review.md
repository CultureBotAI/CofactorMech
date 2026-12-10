# Independent review of fmn causal-graph additions at 7b5c5ac

- Review: 20261210T085953Z-fmn-causal-independent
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
| CofactorMech:fmn | data/cofactors/fmn.yaml # /causal_graphs | maintained | fmn causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:fmn | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:fmn | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:fmn | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:fmn | All nine reviewed input sets match committed blobs, appended history sidecars are included, prior events and non-graph fields are unchanged, and selected source hashes match committed manifests. |

## Scientific And Domain Assessments

### Identity and speciation

identity: supported. Targets: CofactorMech:fmn.

Native FMN is separated from altered FMN variants and from the reduced states populated during catalysis.

### fmn-supported-turnover

graph: supported. Targets: CofactorMech:fmn.

The native cofactor condition is experimentally represented in the NfsA turnover comparison.

### hydroxylamine-product

graph: supported. Targets: CofactorMech:fmn.

The hydroxylamine outcome for the named substrate agrees with the reported product profiles; the detection limit statement is condition-specific.

### Experimental boundaries

scope: supported. Targets: CofactorMech:fmn.

This is E. coli NfsA in the reported reducing assays, without an organism-wide product or resistance inference.

### Sufficiency for the declared mechanism

completeness: supported. Targets: CofactorMech:fmn.

Turnover and the observed product are represented; the graph does not claim a resolved elementary reduction mechanism.

### Append-only curation history

provenance: supported. Targets: CofactorMech:fmn.

The appended AI-agent event has a corresponding sidecar; the pre-existing record fields and earlier events are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/fmn.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the only changes from the pre-tranche revision are the graph and appended event. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/fmn/2026-12-10T085401Z-codex-bfadfe.yaml; Appended AI-agent curation event | supports | Sidecar read and included in pinned inputs; prior events remain unchanged. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:17621; Chemical definition, names, structure/charge where defined and ontology | supports | The named reference identity is correct; the ontology is not used as experimental evidence. |
| primary | https://pubmed.ncbi.nlm.nih.gov/41779958/; Abstract: native-FMN comparator, four-substrate product profiling and hydroxylamine challenge | supports | The native-FMN enzyme is a kinetic comparator; the tested substrate set includes 4-nitroacetophenone and yields hydroxylamine products without detected amines. |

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
review_id: 20261210T085953Z-fmn-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of fmn causal-graph additions at 7b5c5ac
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
  - path: data/cofactors/fmn.yaml
    sha256: 64614448240e37ce3039d2d57e6e70ac7d210f86bda65a8875ad92bfa71bc902
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/fmn/2026-12-10T085401Z-codex-bfadfe.yaml
    sha256: a827eb15da78491e5626fcd89ca6b778107d20c3cc5f3451317afa2b0a3bd4eb
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:fmn
  path: data/cofactors/fmn.yaml
  selector: /causal_graphs
  label: fmn causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fmn.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:fmn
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
  - CofactorMech:fmn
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
  - CofactorMech:fmn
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
  - CofactorMech:fmn
  summary: All nine reviewed input sets match committed blobs, appended history sidecars
    are included, prior events and non-graph fields are unchanged, and selected source
    hashes match committed manifests.
  scope_note: Validation ran in the active worktree. This record, its appended history
    sidecar and contextual input bytes were independently matched to the pinned commit.
    The scientific verdict is confined to this declared record scope.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/data/cofactors/fmn.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Complete file read; the only changes from the pre-tranche revision are
    the graph and appended event.
  snapshot_sha256: 64614448240e37ce3039d2d57e6e70ac7d210f86bda65a8875ad92bfa71bc902
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7b5c5ac903c491ee8b6210e89877372ea13f880d/history/records/fmn/2026-12-10T085401Z-codex-bfadfe.yaml
  locator: Appended AI-agent curation event
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: Sidecar read and included in pinned inputs; prior events remain unchanged.
  snapshot_sha256: a827eb15da78491e5626fcd89ca6b778107d20c3cc5f3451317afa2b0a3bd4eb
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:17621
  locator: Chemical definition, names, structure/charge where defined and ontology
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The named reference identity is correct; the ontology is not used as experimental
    evidence.
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/41779958/
  locator: 'Abstract: native-FMN comparator, four-substrate product profiling and
    hydroxylamine challenge'
  accessed_at: '2026-12-10T08:59:53Z'
  support: supports
  summary: The native-FMN enzyme is a kinetic comparator; the tested substrate set
    includes 4-nitroacetophenone and yields hydroxylamine products without detected
    amines.
  snapshot_sha256: 5e95a34740b4ac9eef303973fed7f4ca36c39f436678e93f62c3a5559a559e89
assessments:
- assessment_id: identity
  area: identity
  topic: Identity and speciation
  outcome: supported
  summary: Native FMN is separated from altered FMN variants and from the reduced
    states populated during catalysis.
  target_ids:
  - CofactorMech:fmn
  evidence_ids:
  - chemical
  - record
- assessment_id: fmn-supported-turnover
  area: graph
  topic: fmn-supported-turnover
  outcome: supported
  summary: The native cofactor condition is experimentally represented in the NfsA
    turnover comparison.
  target_ids:
  - CofactorMech:fmn
  evidence_ids:
  - primary
  - record
- assessment_id: hydroxylamine-product
  area: graph
  topic: hydroxylamine-product
  outcome: supported
  summary: The hydroxylamine outcome for the named substrate agrees with the reported
    product profiles; the detection limit statement is condition-specific.
  target_ids:
  - CofactorMech:fmn
  evidence_ids:
  - primary
  - record
- assessment_id: scope
  area: scope
  topic: Experimental boundaries
  outcome: supported
  summary: This is E. coli NfsA in the reported reducing assays, without an organism-wide
    product or resistance inference.
  target_ids:
  - CofactorMech:fmn
  evidence_ids:
  - primary
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared mechanism
  outcome: supported
  summary: Turnover and the observed product are represented; the graph does not claim
    a resolved elementary reduction mechanism.
  target_ids:
  - CofactorMech:fmn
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
  - CofactorMech:fmn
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
  - CofactorMech:fmn
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
