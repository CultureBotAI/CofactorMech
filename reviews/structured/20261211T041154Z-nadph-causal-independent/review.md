# Independent review of nadph graph additions at 48d2a33

- Review: 20261211T041154Z-nadph-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:03:23Z
- Finished UTC: 2026-12-11T04:11:54Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph(s) and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. This verdict does not reassess legacy relations.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/nadph.yaml at exact revision 48d2a331486389bff6a692edc742e15df736a990.

Selection: Explicit single-record selection from the seven-record corrinoid/nicotinamide tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 48d2a331486389bff6a692edc742e15df736a990.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:nadph | data/cofactors/nadph.yaml # /causal_graphs | maintained | nadph causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:nadph | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 523.57 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:nadph | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:nadph | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:nadph | All seven input sets match the immutable pin. Eight graphs and twelve edges were added; prior fields/events/sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:nadph.

CHEBI:16474 identifies reduced NADPH and preserves its extra phosphate relative to NADH. Reference-form anchoring does not identify the exact assay or bound charge state.

### Edge donor-dependent-reduction

graph: supported. Targets: CofactorMech:nadph.

The donor-concentration response supports the conditional NADPH ENABLES edge.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:nadph.

The comparison is concentration-dependent; the graph does not assert a universal fixed activity ratio.

### Sufficiency for the declared graph endpoint

completeness: supported. Targets: CofactorMech:nadph.

The represented relations suffice for the declared experimental endpoint. No material missing causal link was identified within that bounded scope; a complete pathway or universal physiological mechanism is not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:nadph.

The new event and sidecar agree; prior scientific fields, history events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/data/cofactors/nadph.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the new graphs. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/history/records/nadph/2026-12-11T040123Z-codex-causal-curator-b16a27.yaml; Complete appended AI-agent event sidecar | supports | The sidecar identifies the correct record, actor and EDIT event; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:16474; Live identity/structure/charge page and matching pinned source projection | supports | Identifier, named chemical, formal reference charge and conjugate-form relationships were checked independently; role membership was not used as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-06/pin-and-history.json; results entry for nadph | supports | Pinned input hashes match; non-graph fields, old events and old history sidecars are unchanged. |
| nfsa | https://pmc.ncbi.nlm.nih.gov/articles/PMC9912195/; PMID 35648111; Methods steady-state assays/crystallography; Results NADP(H) kinetics; Figures 2A, 3, 5 and Table 1 | supports | The inspected experiments distinguish reduced donor turnover from oxidized-product binding and inhibition. |
| native-gate | .temp/causal-expansion-20261211/check-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |

## Limits And Additional Notes

- Full-text methods/results and relevant figure captions and kinetic table were inspected; raw measurements were not reanalysed.
- Reference-form identifiers do not independently establish assay protonation. Redox state and covalent ligand identity remain distinct.
- The verdict covers the new graph statements and history only; it neither replaces earlier retained record reviews nor resolves their unrelated findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- Selected source files were reused from private retained artifacts. The two new PMC full-text hashes match shared-library catalog entries; their Drive publication remains pending according to curator receipts. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments above provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T041154Z-nadph-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of nadph graph additions at 48d2a33
started_at: '2026-12-11T04:03:23Z'
finished_at: '2026-12-11T04:11:54Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author these records or graphs. Prior general speciation
    advice is disclosed; final committed record bytes, source text, chemical identities
    and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 48d2a331486389bff6a692edc742e15df736a990
  state: git_commit
  inputs:
  - path: data/cofactors/nadph.yaml
    sha256: d2dd38870a3f3efcddb056da55c06552709a056b50cd7aef8a0277f7a9106a09
    role: target
  - path: data/provenance/seed_sources.json
    sha256: a90545e6cec930f2c338d8b88ea98223fc75d93a3f9957029e20755a456af0f4
    role: context
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/nadph/2026-12-11T040123Z-codex-causal-curator-b16a27.yaml
    sha256: d52e7c8ab2ffae3f418c2b5411bbc20b74886da06063b80ac3ced91b95dfade4
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:nadph
  path: data/cofactors/nadph.yaml
  label: nadph causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nadph.yaml
    role: maintained scientific record
  selector: /causal_graphs
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:nadph
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 523.57 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed record, source projection, schema and history bytes match
    the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:nadph
  summary: All 22 governed artifacts match the pinned claw revision.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed record, source projection, schema and history bytes match
    the historical review pin.
- check_id: site
  name: Generated catalogue integrity
  command: just build-site && just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:nadph
  summary: Build/check succeeded at the reviewed revision with 122 records and 123
    pages; bound hashes, local links and fragments valid.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed record, source projection, schema and history bytes match
    the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-06/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:nadph
  summary: All seven input sets match the immutable pin. Eight graphs and twelve edges
    were added; prior fields/events/sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/data/cofactors/nadph.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the new graphs.
    Prior fields are unchanged.
  snapshot_sha256: d2dd38870a3f3efcddb056da55c06552709a056b50cd7aef8a0277f7a9106a09
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/history/records/nadph/2026-12-11T040123Z-codex-causal-curator-b16a27.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: The sidecar identifies the correct record, actor and EDIT event; earlier
    history is preserved.
  snapshot_sha256: d52e7c8ab2ffae3f418c2b5411bbc20b74886da06063b80ac3ced91b95dfade4
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:16474
  locator: Live identity/structure/charge page and matching pinned source projection
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Identifier, named chemical, formal reference charge and conjugate-form
    relationships were checked independently; role membership was not used as experimental
    mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-06/pin-and-history.json
  locator: results entry for nadph
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Pinned input hashes match; non-graph fields, old events and old history
    sidecars are unchanged.
  snapshot_sha256: 7355524ea29d6b9aba12df6eb4602a444ebf6ec6e6267c2b7ae2fe445b418aa1
- evidence_id: nfsa
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9912195/
  locator: PMID 35648111; Methods steady-state assays/crystallography; Results NADP(H)
    kinetics; Figures 2A, 3, 5 and Table 1
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: The inspected experiments distinguish reduced donor turnover from oxidized-product
    binding and inhibition.
  snapshot_sha256: 8c8060662f54c50a67a6e5f1d5e623521bdb3bc26bb60d9bbe0a9fd1baee9dba
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-06.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:11:54Z'
  support: context_only
  summary: Structural result is recorded separately from scientific assessment.
  snapshot_sha256: 374798a3d178f9c5f29715ea8b9bab6d87934118c050a532bd8c7d59c8470332
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-06.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:11:54Z'
  support: context_only
  summary: Structural result is recorded separately from scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-06.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:11:54Z'
  support: context_only
  summary: Structural result is recorded separately from scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:16474 identifies reduced NADPH and preserves its extra phosphate
    relative to NADH. Reference-form anchoring does not identify the exact assay or
    bound charge state.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - chemical
  - record
- assessment_id: donor-dependent-reduction
  area: graph
  topic: Edge donor-dependent-reduction
  outcome: supported
  summary: The donor-concentration response supports the conditional NADPH ENABLES
    edge.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - nfsa
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The comparison is concentration-dependent; the graph does not assert a
    universal fixed activity ratio.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - nfsa
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared graph endpoint
  outcome: supported
  summary: The represented relations suffice for the declared experimental endpoint.
    No material missing causal link was identified within that bounded scope; a complete
    pathway or universal physiological mechanism is not claimed.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - nfsa
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, history events
    and sidecars are unchanged.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - record
  - history
  - pin
findings: []
actions: []
summary: The 1 graph(s) and 1 directed edge(s) are supported within their declared
  scope. No confirmed actionable finding in the additions or appended history. This
  verdict does not reassess legacy relations.
scope:
  description: Scientific review of the complete /causal_graphs addition and appended
    history in data/cofactors/nadph.yaml at exact revision 48d2a331486389bff6a692edc742e15df736a990.
  selection: 'Explicit single-record selection from the seven-record corrinoid/nicotinamide
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:nadph
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Full-text methods/results and relevant figure captions and kinetic table were inspected;
  raw measurements were not reanalysed.
- Reference-form identifiers do not independently establish assay protonation. Redox
  state and covalent ligand identity remain distinct.
- The verdict covers the new graph statements and history only; it neither replaces
  earlier retained record reviews nor resolves their unrelated findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- Selected source files were reused from private retained artifacts. The two new PMC
  full-text hashes match shared-library catalog entries; their Drive publication remains
  pending according to curator receipts. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  above provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
