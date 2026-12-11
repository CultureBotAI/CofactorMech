# Independent review of riboflavin graph additions at 758eadb

- Review: 20261211T055911Z-riboflavin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:50:05Z
- Finished UTC: 2026-12-11T05:59:11Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/riboflavin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 758eadb77c40cb92d45affc0a38975ecdfade3a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:riboflavin | data/cofactors/riboflavin.yaml # /causal_graphs | maintained | riboflavin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:riboflavin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 548.29 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:riboflavin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:riboflavin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:riboflavin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:riboflavin | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:riboflavin.

Live CHEBI:17015 is unphosphorylated riboflavin, distinct from FMN, FAD and FMN-threonine groups. Direct extraction without acid pretreatment counters FMN-cleavage artifact; identification of extracted riboflavin does not establish a unique bound redox distribution.

### Edge complex-association

graph: supported. Targets: CofactorMech:riboflavin.

Direct flavin analysis and NQR subcomplex comparisons support riboflavin association with NqrB-containing complexes. Strong loss upon NqrB deletion establishes dependence within those preparations, while unsuccessful isolated NqrB expression leaves sufficiency unresolved. The protein node correctly remains a complex.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:riboflavin.

The study concerns V. cholerae NQR expressed in the chromosomal deletion background. Other subunits are varied in purified subcomplexes; low residual signal without NqrB is not converted into a universal absolute-zero statement.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:riboflavin.

One association edge is sufficient for this measured endpoint. Atomic NqrB contacts, isolated-subunit binding, respiratory electron-transfer steps and sodium-pumping causality are not required to state the observed complex association.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:riboflavin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/riboflavin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/riboflavin/2026-12-11T054814Z-codex-causal-curator-88b029.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:17015; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json; results entry for riboflavin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid20558724 | https://pubmed.ncbi.nlm.nih.gov/20558724/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Riboflavin associates with Na+-NQR complexes containing NqrB. Subunit deletion and flavin analysis support the association, rather than proving binding to isolated NqrB or identifying atomic contacts. |
| riboflavin-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC2930708/; Rendered primary Results and Figures 2/5; subcomplex analysis; Discussion | supports | Direct flavin TLC without acid pretreatment supports unphosphorylated riboflavin rather than acid cleavage of FMN. NqrB-containing complexes retain riboflavin; loss of NqrB strongly reduces it. Isolated NqrB could not be expressed, so necessity is not sufficiency. |
| native-gate | .temp/causal-expansion-20261211/check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and rendered primary Results/Figures 2/5/Discussion were inspected. Original HTML, raw chromatograms and complete complex coordinates were not independently reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending local receipts matched at the scientific pin; the subsequently completed PMID 21871890 receipt verifies the original object hash and durable local registration. The pinned manifest correctly reports its workflow as in progress and contains no invented registration hash. All 14 now have verified durable local receipts with Drive publication pending, not successful sharing. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T055911Z-riboflavin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of riboflavin graph additions at 758eadb
started_at: '2026-12-11T05:50:05Z'
finished_at: '2026-12-11T05:59:11Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them, including a recommendation to name the separate FMN-threonine peptide-residue
    identifier; the curator made that clarification. The reviewer made no record edits.
    Final immutable record bytes, primary evidence, identities, graph scope and history
    were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 758eadb77c40cb92d45affc0a38975ecdfade3a1
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-12.yaml
    sha256: e5c710f96e3e7a60ccedee3e771194ab6d4e1033c1d2de126ce077dd81968fb9
    role: context
  - path: data/cofactors/riboflavin.yaml
    sha256: 1c6f0c75594310a03abdcc365be696962c12847f295691087bd74b75ece74dce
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
  - path: history/records/riboflavin/2026-12-11T054814Z-codex-causal-curator-88b029.yaml
    sha256: fdc00231a6a7af32d3a85dff6b43a62fdb92e33ef3b06b1f3ff13f2f146c2019
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:riboflavin
  path: data/cofactors/riboflavin.yaml
  label: riboflavin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/riboflavin.yaml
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
  - CofactorMech:riboflavin
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 548.29 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:riboflavin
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
  - CofactorMech:riboflavin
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
  - CofactorMech:riboflavin
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-12/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:riboflavin
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/riboflavin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 1c6f0c75594310a03abdcc365be696962c12847f295691087bd74b75ece74dce
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/riboflavin/2026-12-11T054814Z-codex-causal-curator-88b029.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: fdc00231a6a7af32d3a85dff6b43a62fdb92e33ef3b06b1f3ff13f2f146c2019
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:17015
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json
  locator: results entry for riboflavin
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: a0e4846c00ce0e14c590957c1aa811432a88ad85e6c9b583cc8aaad0796befa5
- evidence_id: pmid20558724
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20558724/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Riboflavin associates with Na+-NQR complexes containing NqrB. Subunit deletion
    and flavin analysis support the association, rather than proving binding to isolated
    NqrB or identifying atomic contacts.
  snapshot_sha256: 8ee28684d88ec7bdd2602eadecfe316bf951f3adaf470dbd19f4de7377949f37
- evidence_id: riboflavin-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2930708/
  locator: Rendered primary Results and Figures 2/5; subcomplex analysis; Discussion
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Direct flavin TLC without acid pretreatment supports unphosphorylated riboflavin
    rather than acid cleavage of FMN. NqrB-containing complexes retain riboflavin;
    loss of NqrB strongly reduces it. Isolated NqrB could not be expressed, so necessity
    is not sufficiency.
  snapshot_sha256: 3011333b3d1754bb2b9616ed6d2602a21d85d6b29d909239fd6feb11e4e977f7
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 5ee141be86ae42e86494a3a51b5b3047861a620e25d1b444b02786232a586ae8
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: Live CHEBI:17015 is unphosphorylated riboflavin, distinct from FMN, FAD
    and FMN-threonine groups. Direct extraction without acid pretreatment counters
    FMN-cleavage artifact; identification of extracted riboflavin does not establish
    a unique bound redox distribution.
  target_ids:
  - CofactorMech:riboflavin
  evidence_ids:
  - chemical
  - record
- assessment_id: complex-association
  area: graph
  topic: Edge complex-association
  outcome: supported
  summary: Direct flavin analysis and NQR subcomplex comparisons support riboflavin
    association with NqrB-containing complexes. Strong loss upon NqrB deletion establishes
    dependence within those preparations, while unsuccessful isolated NqrB expression
    leaves sufficiency unresolved. The protein node correctly remains a complex.
  target_ids:
  - CofactorMech:riboflavin
  evidence_ids:
  - pmid20558724
  - riboflavin-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The study concerns V. cholerae NQR expressed in the chromosomal deletion
    background. Other subunits are varied in purified subcomplexes; low residual signal
    without NqrB is not converted into a universal absolute-zero statement.
  target_ids:
  - CofactorMech:riboflavin
  evidence_ids:
  - pmid20558724
  - riboflavin-text
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One association edge is sufficient for this measured endpoint. Atomic NqrB
    contacts, isolated-subunit binding, respiratory electron-transfer steps and sodium-pumping
    causality are not required to state the observed complex association.
  target_ids:
  - CofactorMech:riboflavin
  evidence_ids:
  - pmid20558724
  - riboflavin-text
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:riboflavin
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
    history in data/cofactors/riboflavin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:riboflavin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and rendered primary Results/Figures 2/5/Discussion were inspected.
  Original HTML, raw chromatograms and complete complex coordinates were not independently
  reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending
  local receipts matched at the scientific pin; the subsequently completed PMID 21871890
  receipt verifies the original object hash and durable local registration. The pinned
  manifest correctly reports its workflow as in progress and contains no invented
  registration hash. All 14 now have verified durable local receipts with Drive publication
  pending, not successful sharing. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
