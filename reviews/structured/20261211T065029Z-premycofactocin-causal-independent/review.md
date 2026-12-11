# Independent review of premycofactocin graph additions at 1894767

- Review: 20261211T065029Z-premycofactocin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T06:27:34Z
- Finished UTC: 2026-12-11T06:50:29Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/premycofactocin.yaml at exact revision 18947670df7727e0d177784cca9e60157a88fd10.

Selection: Explicit single-record selection from the eight-record redox-cofactor and metal-ion tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 18947670df7727e0d177784cca9e60157a88fd10.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:premycofactocin | data/cofactors/premycofactocin.yaml # /causal_graphs | maintained | premycofactocin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:premycofactocin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 1387.79 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:premycofactocin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:premycofactocin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:premycofactocin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:premycofactocin | All eight input sets match the immutable pin. Eight graphs and nine edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:premycofactocin.

CHEBI:150862 is the oxidized unglycosylated PMFT core, C13H15NO3. The pinned issuing projection distinguishes reduced premycofactocinol; glycosylated mature mycofactocins and PMFTH2 are separate forms. No absolute stereochemical detail beyond the reference entry is inferred.

### Edge supports-carveol-oxidation

graph: supported. Targets: CofactorMech:premycofactocin.

Primary Results/Figure 6C-D support conditional ENABLES: purified Msmeg_1410, carveol and PMFT produce carvone by HPLC and a cofactor product with mass consistent with PMFTH2. Enzyme-bound NADH is oxidized while the free-NADH control is negative, supporting the stated direction without a resolved electron trajectory.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:premycofactocin.

The assay uses M. smegmatis mc2 155 carveol dehydrogenase Msmeg_1410. It does not characterize all physiological mycofactocin pools or all dependent proteins. The abstract/body redox-potential sign discrepancy is immaterial because no potential is asserted.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:premycofactocin.

The one-edge graph captures the experimentally observed enzyme-dependent oxidative endpoint with cofactor reduction. A complete cellular recycling pathway or atomic electron-transfer chain is outside scope and not needed to support this result.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:premycofactocin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/data/cofactors/premycofactocin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/history/records/premycofactocin/2026-12-11T062436Z-codex-causal-curator-3e5bee.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:150862; Live official and Tavily ChEBI retrieval failed during preflight; exact CHEBI:150862 issuing projection in pinned data/provenance/seed_sources.json inspected, including formula and relationship to reduced premycofactocinol. | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-14/pin-and-history.json; results entry for premycofactocin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-31381312 | https://pubmed.ncbi.nlm.nih.gov/31381312/; Primary-study metadata and complete abstract inspected; full article not implied | supports | Primary abstract identifies oxidized premycofactocin formation and in-vitro redox activity; detailed turnover support is from the separately inspected rendered Results. |
| pmft-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC6716157/; Rendered primary Results: PMFT is Redox and Functionally Active In Vitro; Figure 6C-D; MsCDH-Carveol Modification Reactions | supports | HPLC identifies carvone, UV/visible measurements distinguish bound and free NADH, and mass spectrometry detects a species consistent with reduced PMFT. This is a rendered text response, not original HTML or raw spectra. |
| native-gate | .temp/causal-expansion-20261211/check-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract and relevant rendered Results, Figure 6C-D and Methods were inspected. The response is not original publisher HTML; raw chromatograms and spectra were not reprocessed. Live chemical access failed, so pinned issuing-ontology metadata is explicitly the identity source.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 10 selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Eight metadata abstracts and two rendered primary-text responses are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T065029Z-premycofactocin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of premycofactocin graph additions at 1894767
started_at: '2026-12-11T06:27:34Z'
finished_at: '2026-12-11T06:50:29Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them. The reviewer made no record edits. Final immutable record bytes, primary
    evidence, identities, graph scope and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 18947670df7727e0d177784cca9e60157a88fd10
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-14.yaml
    sha256: dd1a258ab24e858afe2c6ff8aa25a08304e35b86b0172de825ce4681f1053276
    role: context
  - path: data/cofactors/premycofactocin.yaml
    sha256: b8bc972fcaec1de0db2d0907cacd07b2319f15883117896ee97849e0158f5440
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
  - path: history/records/premycofactocin/2026-12-11T062436Z-codex-causal-curator-3e5bee.yaml
    sha256: d0b57e46434b59d14a1ca61b6e343e042aa87264fda623abd886d5927dd4f7ba
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:premycofactocin
  path: data/cofactors/premycofactocin.yaml
  label: premycofactocin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/premycofactocin.yaml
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
  - CofactorMech:premycofactocin
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 1387.79 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:premycofactocin
  summary: All 22 governed artifacts match the pinned claw revision.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: site
  name: Generated catalogue integrity
  command: just build-site && just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:premycofactocin
  summary: Build/check succeeded at the reviewed revision with 122 records and 123
    pages; bound hashes, local links and fragments valid.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: schema
  name: Closed LinkML schema
  command: just validate-schema
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:premycofactocin
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-14/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:premycofactocin
  summary: All eight input sets match the immutable pin. Eight graphs and nine edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/data/cofactors/premycofactocin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: b8bc972fcaec1de0db2d0907cacd07b2319f15883117896ee97849e0158f5440
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/history/records/premycofactocin/2026-12-11T062436Z-codex-causal-curator-3e5bee.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: d0b57e46434b59d14a1ca61b6e343e042aa87264fda623abd886d5927dd4f7ba
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:150862
  locator: Live official and Tavily ChEBI retrieval failed during preflight; exact
    CHEBI:150862 issuing projection in pinned data/provenance/seed_sources.json inspected,
    including formula and relationship to reduced premycofactocinol.
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-14/pin-and-history.json
  locator: results entry for premycofactocin
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: d4efd975b8e431d531ec0b7e93de4867989e759f0e0cf7aabc4c48f6e7e51807
- evidence_id: pmid-31381312
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/31381312/
  locator: Primary-study metadata and complete abstract inspected; full article not
    implied
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Primary abstract identifies oxidized premycofactocin formation and in-vitro
    redox activity; detailed turnover support is from the separately inspected rendered
    Results.
  snapshot_sha256: 81a5a3424a77488bf1380197893216891129aea5d62d621cd1e7e9dc06bb686a
- evidence_id: pmft-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6716157/
  locator: 'Rendered primary Results: PMFT is Redox and Functionally Active In Vitro;
    Figure 6C-D; MsCDH-Carveol Modification Reactions'
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: HPLC identifies carvone, UV/visible measurements distinguish bound and
    free NADH, and mass spectrometry detects a species consistent with reduced PMFT.
    This is a rendered text response, not original HTML or raw spectra.
  snapshot_sha256: e1fae65a56bcf9c2405ca36f4c4d3f68f0aaec17beec152d75aecbae645db0f3
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: e2bfa1afd4877c77f627c27593ac5b5548e386593d50b28cb2deb19e2c38be4c
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:150862 is the oxidized unglycosylated PMFT core, C13H15NO3. The pinned
    issuing projection distinguishes reduced premycofactocinol; glycosylated mature
    mycofactocins and PMFTH2 are separate forms. No absolute stereochemical detail
    beyond the reference entry is inferred.
  target_ids:
  - CofactorMech:premycofactocin
  evidence_ids:
  - chemical
  - record
- assessment_id: supports-carveol-oxidation
  area: graph
  topic: Edge supports-carveol-oxidation
  outcome: supported
  summary: 'Primary Results/Figure 6C-D support conditional ENABLES: purified Msmeg_1410,
    carveol and PMFT produce carvone by HPLC and a cofactor product with mass consistent
    with PMFTH2. Enzyme-bound NADH is oxidized while the free-NADH control is negative,
    supporting the stated direction without a resolved electron trajectory.'
  target_ids:
  - CofactorMech:premycofactocin
  evidence_ids:
  - pmid-31381312
  - pmft-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The assay uses M. smegmatis mc2 155 carveol dehydrogenase Msmeg_1410. It
    does not characterize all physiological mycofactocin pools or all dependent proteins.
    The abstract/body redox-potential sign discrepancy is immaterial because no potential
    is asserted.
  target_ids:
  - CofactorMech:premycofactocin
  evidence_ids:
  - pmid-31381312
  - pmft-text
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The one-edge graph captures the experimentally observed enzyme-dependent
    oxidative endpoint with cofactor reduction. A complete cellular recycling pathway
    or atomic electron-transfer chain is outside scope and not needed to support this
    result.
  target_ids:
  - CofactorMech:premycofactocin
  evidence_ids:
  - pmid-31381312
  - pmft-text
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:premycofactocin
  evidence_ids:
  - record
  - history
  - pin
findings: []
actions: []
summary: The 1 graph and 1 directed edge(s) are supported within their declared scope.
  No confirmed actionable finding in the additions or appended history. Legacy relations
  were not reassessed.
scope:
  description: Scientific review of the complete /causal_graphs addition and appended
    history in data/cofactors/premycofactocin.yaml at exact revision 18947670df7727e0d177784cca9e60157a88fd10.
  selection: 'Explicit single-record selection from the eight-record redox-cofactor
    and metal-ion tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:premycofactocin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract and relevant rendered Results, Figure 6C-D and Methods were
  inspected. The response is not original publisher HTML; raw chromatograms and spectra
  were not reprocessed. Live chemical access failed, so pinned issuing-ontology metadata
  is explicitly the identity source.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 10 selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Eight metadata
  abstracts and two rendered primary-text responses are distinguished by access scope.
  No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
