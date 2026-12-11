# Independent review of adenosylcobalamin graph additions at 48d2a33

- Review: 20261211T041154Z-adenosylcobalamin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:03:23Z
- Finished UTC: 2026-12-11T04:11:54Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 2 graph(s) and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. This verdict does not reassess legacy relations.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/adenosylcobalamin.yaml at exact revision 48d2a331486389bff6a692edc742e15df736a990.

Selection: Explicit single-record selection from the seven-record corrinoid/nicotinamide tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 48d2a331486389bff6a692edc742e15df736a990.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:adenosylcobalamin | data/cofactors/adenosylcobalamin.yaml # /causal_graphs | maintained | adenosylcobalamin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:adenosylcobalamin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 523.57 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:adenosylcobalamin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:adenosylcobalamin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:adenosylcobalamin | All seven input sets match the immutable pin. Eight graphs and twelve edges were added; prior fields/events/sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:adenosylcobalamin.

CHEBI:18408 is cobamamide/adenosylcobalamin, with the adenosyl upper ligand. The graphs distinguish it from cyanocobalamin and damaged bound corrinoids.

### Edge coenzyme-dependent-reactivation

graph: supported. Targets: CofactorMech:adenosylcobalamin.

The abstract directly supports factor-dependent recovery with adenosylcobalamin and the stated nucleotide/metal requirements.

### Edge adocbl-growth-support

graph: supported. Targets: CofactorMech:adenosylcobalamin.

The separate BE121 comparison supports growth with adenosylcobalamin, without claiming restoration to the wild-type growth rate.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:adenosylcobalamin.

The enzyme-reactivation experiment and mutant supplementation experiment are retained as separate graphs; no unmeasured enzyme-to-cell causal bridge is introduced.

### Sufficiency for the declared graph endpoint

completeness: supported. Targets: CofactorMech:adenosylcobalamin.

The represented relations suffice for the declared experimental endpoint. No material missing causal link was identified within that bounded scope; a complete pathway or universal physiological mechanism is not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:adenosylcobalamin.

The new event and sidecar agree; prior scientific fields, history events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/data/cofactors/adenosylcobalamin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the new graphs. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/history/records/adenosylcobalamin/2026-12-11T040057Z-codex-causal-curator-970ce2.yaml; Complete appended AI-agent event sidecar | supports | The sidecar identifies the correct record, actor and EDIT event; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:18408; Live identity/structure/charge page and matching pinned source projection | supports | Identifier, named chemical, formal reference charge and conjugate-form relationships were checked independently; role membership was not used as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-06/pin-and-history.json; results entry for adenosylcobalamin | supports | Pinned input hashes match; non-graph fields, old events and old history sidecars are unchanged. |
| gdr | https://pubmed.ncbi.nlm.nih.gov/11470792/; Abstract; purified GdrA/GdrB reactivation and coenzyme exchange | supports | Purified-factor experiments report activity recovery with free adenosylcobalamin, ATP and Mg2+. |
| pduo | https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/; PMID 11160088; Methods ATP:cob(I)alamin assays; Results and Figures 3 and 5 | supports | Omission controls, spectra and photolysis support adenosylation; the separate BE121 supplementation experiment shows partial growth rescue. |
| native-gate | .temp/causal-expansion-20261211/check-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-06.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from scientific assessment. |

## Limits And Additional Notes

- PMID 11470792 was assessed from its inspected primary abstract only. PMID 11160088 was assessed from full-text growth methods/results and Figure 3 caption; no extra method claims were inferred for the abstract-only graph.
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
review_id: 20261211T041154Z-adenosylcobalamin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of adenosylcobalamin graph additions at 48d2a33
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
  - path: data/cofactors/adenosylcobalamin.yaml
    sha256: 7c70534793a9fe45c468365e47a0852b4b8cc2f336f725abbfcab729e08f0c51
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
  - path: history/records/adenosylcobalamin/2026-12-11T040057Z-codex-causal-curator-970ce2.yaml
    sha256: 907dcdc1a54ec2a0f0319e40ba19293e9b81a903ab7f77e991360cd388f49ac6
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:adenosylcobalamin
  path: data/cofactors/adenosylcobalamin.yaml
  label: adenosylcobalamin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/adenosylcobalamin.yaml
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
  - CofactorMech:adenosylcobalamin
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
  - CofactorMech:adenosylcobalamin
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
  - CofactorMech:adenosylcobalamin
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
  - CofactorMech:adenosylcobalamin
  summary: All seven input sets match the immutable pin. Eight graphs and twelve edges
    were added; prior fields/events/sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/data/cofactors/adenosylcobalamin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the new graphs.
    Prior fields are unchanged.
  snapshot_sha256: 7c70534793a9fe45c468365e47a0852b4b8cc2f336f725abbfcab729e08f0c51
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/48d2a331486389bff6a692edc742e15df736a990/history/records/adenosylcobalamin/2026-12-11T040057Z-codex-causal-curator-970ce2.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: The sidecar identifies the correct record, actor and EDIT event; earlier
    history is preserved.
  snapshot_sha256: 907dcdc1a54ec2a0f0319e40ba19293e9b81a903ab7f77e991360cd388f49ac6
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:18408
  locator: Live identity/structure/charge page and matching pinned source projection
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Identifier, named chemical, formal reference charge and conjugate-form
    relationships were checked independently; role membership was not used as experimental
    mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-06/pin-and-history.json
  locator: results entry for adenosylcobalamin
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Pinned input hashes match; non-graph fields, old events and old history
    sidecars are unchanged.
  snapshot_sha256: 7355524ea29d6b9aba12df6eb4602a444ebf6ec6e6267c2b7ae2fe445b418aa1
- evidence_id: gdr
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11470792/
  locator: Abstract; purified GdrA/GdrB reactivation and coenzyme exchange
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Purified-factor experiments report activity recovery with free adenosylcobalamin,
    ATP and Mg2+.
  snapshot_sha256: e1441b101dc9199c13f6b1196959854065dd3b5ba65f2af515a67e825d2b5452
- evidence_id: pduo
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/
  locator: PMID 11160088; Methods ATP:cob(I)alamin assays; Results and Figures 3 and
    5
  accessed_at: '2026-12-11T04:11:54Z'
  support: supports
  summary: Omission controls, spectra and photolysis support adenosylation; the separate
    BE121 supplementation experiment shows partial growth rescue.
  snapshot_sha256: 8c281d95e59d2d3a3cd680871ca8c7d752a60f3cbfda16b5e067261df3f37c49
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
  summary: CHEBI:18408 is cobamamide/adenosylcobalamin, with the adenosyl upper ligand.
    The graphs distinguish it from cyanocobalamin and damaged bound corrinoids.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - chemical
  - record
- assessment_id: coenzyme-dependent-reactivation
  area: graph
  topic: Edge coenzyme-dependent-reactivation
  outcome: supported
  summary: The abstract directly supports factor-dependent recovery with adenosylcobalamin
    and the stated nucleotide/metal requirements.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - gdr
  - record
- assessment_id: adocbl-growth-support
  area: graph
  topic: Edge adocbl-growth-support
  outcome: supported
  summary: The separate BE121 comparison supports growth with adenosylcobalamin, without
    claiming restoration to the wild-type growth rate.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - pduo
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The enzyme-reactivation experiment and mutant supplementation experiment
    are retained as separate graphs; no unmeasured enzyme-to-cell causal bridge is
    introduced.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - gdr
  - pduo
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared graph endpoint
  outcome: supported
  summary: The represented relations suffice for the declared experimental endpoint.
    No material missing causal link was identified within that bounded scope; a complete
    pathway or universal physiological mechanism is not claimed.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - gdr
  - pduo
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, history events
    and sidecars are unchanged.
  target_ids:
  - CofactorMech:adenosylcobalamin
  evidence_ids:
  - record
  - history
  - pin
findings: []
actions: []
summary: The 2 graph(s) and 2 directed edge(s) are supported within their declared
  scope. No confirmed actionable finding in the additions or appended history. This
  verdict does not reassess legacy relations.
scope:
  description: Scientific review of the complete /causal_graphs addition and appended
    history in data/cofactors/adenosylcobalamin.yaml at exact revision 48d2a331486389bff6a692edc742e15df736a990.
  selection: 'Explicit single-record selection from the seven-record corrinoid/nicotinamide
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:adenosylcobalamin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- PMID 11470792 was assessed from its inspected primary abstract only. PMID 11160088
  was assessed from full-text growth methods/results and Figure 3 caption; no extra
  method claims were inferred for the abstract-only graph.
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
