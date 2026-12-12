# Independent review of cadmium graph additions at 6a9a8e1

- Review: 20261211T042906Z-cadmium-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:19:40Z
- Finished UTC: 2026-12-11T04:29:06Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/cadmium.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.

Selection: Explicit single-record selection from the six-record quinoprotein assay tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:cadmium | data/cofactors/cadmium.yaml # /causal_graphs | maintained | cadmium causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:cadmium | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 554.02 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:cadmium | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:cadmium | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:cadmium | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:cadmium | All six input sets match the immutable pin. Six graphs and eight edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:cadmium.

CHEBI:48775 identifies Cd2+, distinct from elemental cadmium and any complete reagent salt. The graph does not assert a measured free-ion activity or exact bound coordination state.

### Edge metal-supported-dimerization

graph: supported. Targets: CofactorMech:cadmium.

The abstract directly includes Cd2+ among the ions supporting M-to-D conversion.

### Edge metal-supported-activation

graph: supported. Targets: CofactorMech:cadmium.

Cd2+ is an effective substitute for the additional activating metal in prepared Holo-X. The starting Holo-X is a PQQ-containing dimer with structural calcium; the graph does not claim that cadmium alone assembles the enzyme.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:cadmium.

The two relations concern separate prepared enzyme states. Cadmium is an in-vitro substitute for this soluble Acinetobacter calcoaceticus enzyme, with no inferred physiological cadmium requirement or established atomic binding geometry.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:cadmium.

The represented relations suffice for the declared endpoint under the stated cofactor and preparation conditions. No material missing causal link was identified in this bounded scope; a complete catalytic pathway or universal physiological mechanism is not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:cadmium.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/cadmium.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/cadmium/2026-12-11T041744Z-codex-causal-curator-6ab90d.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:48775; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json; results entry for cadmium | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| sgdh-metals | https://pubmed.ncbi.nlm.nih.gov/9266710/; Primary abstract; enzyme forms M, D and Holo-X; metal-dependent interconversion experiments | supports | Ca2+ and Cd2+ support monomer dimerization and activation of prepared Holo-X in separate in-vitro experiments. |
| native-gate | .temp/causal-expansion-20261211/check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary-study abstract was inspected; no full-text concentrations, raw interconversion data or atomic structures were independently assessed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably registered locally; Drive publication was pending in the inspected curator receipts. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T042906Z-cadmium-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of cadmium graph additions at 6a9a8e1
started_at: '2026-12-11T04:19:40Z'
finished_at: '2026-12-11T04:29:06Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author these records or graphs. Final pinned record
    bytes, cited primary evidence, chemical identities and append-only history were
    independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 6a9a8e18c931101d8050e7bd25f7cd0febb4c083
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-07.yaml
    sha256: b65c548211f35d487c66e934baaab06d338487987a15b28d61c4a061ee8a933d
    role: context
  - path: data/cofactors/cadmium.yaml
    sha256: c997efc94f442e1f7ae0312b959e66be07285ed438a0284897faac5c8a54202e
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
  - path: history/records/cadmium/2026-12-11T041744Z-codex-causal-curator-6ab90d.yaml
    sha256: 0b57706cfbe409d7451b6d2f38927544ba376f5d55755371e048684061548eaa
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:cadmium
  path: data/cofactors/cadmium.yaml
  label: cadmium causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cadmium.yaml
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
  - CofactorMech:cadmium
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 554.02 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cadmium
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
  - CofactorMech:cadmium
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
  - CofactorMech:cadmium
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-07/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cadmium
  summary: All six input sets match the immutable pin. Six graphs and eight edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/cadmium.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: c997efc94f442e1f7ae0312b959e66be07285ed438a0284897faac5c8a54202e
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/cadmium/2026-12-11T041744Z-codex-causal-curator-6ab90d.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 0b57706cfbe409d7451b6d2f38927544ba376f5d55755371e048684061548eaa
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:48775
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json
  locator: results entry for cadmium
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 219b77af81131f7987e6f4cdd45594f33547b9cf17860d3a56353f337c76fdf0
- evidence_id: sgdh-metals
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/9266710/
  locator: Primary abstract; enzyme forms M, D and Holo-X; metal-dependent interconversion
    experiments
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Ca2+ and Cd2+ support monomer dimerization and activation of prepared Holo-X
    in separate in-vitro experiments.
  snapshot_sha256: b4231a8eae0e48c0b2b271d96e6ff7965a3a2a948b72fb51ead06f14cb89e30c
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 52b18b56b5a9cc07e98a491f5daf11aa9c178aeb0b91003d9ebb541c61dc6c42
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:48775 identifies Cd2+, distinct from elemental cadmium and any complete
    reagent salt. The graph does not assert a measured free-ion activity or exact
    bound coordination state.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - chemical
  - record
- assessment_id: metal-supported-dimerization
  area: graph
  topic: Edge metal-supported-dimerization
  outcome: supported
  summary: The abstract directly includes Cd2+ among the ions supporting M-to-D conversion.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - sgdh-metals
  - record
- assessment_id: metal-supported-activation
  area: graph
  topic: Edge metal-supported-activation
  outcome: supported
  summary: Cd2+ is an effective substitute for the additional activating metal in
    prepared Holo-X. The starting Holo-X is a PQQ-containing dimer with structural
    calcium; the graph does not claim that cadmium alone assembles the enzyme.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - sgdh-metals
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The two relations concern separate prepared enzyme states. Cadmium is an
    in-vitro substitute for this soluble Acinetobacter calcoaceticus enzyme, with
    no inferred physiological cadmium requirement or established atomic binding geometry.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - sgdh-metals
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The represented relations suffice for the declared endpoint under the stated
    cofactor and preparation conditions. No material missing causal link was identified
    in this bounded scope; a complete catalytic pathway or universal physiological
    mechanism is not claimed.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - sgdh-metals
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:cadmium
  evidence_ids:
  - record
  - history
  - pin
findings: []
actions: []
summary: The 1 graph and 2 directed edge(s) are supported within their declared scope.
  No confirmed actionable finding in the additions or appended history. Legacy relations
  were not reassessed.
scope:
  description: Scientific review of the complete /causal_graphs addition and appended
    history in data/cofactors/cadmium.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
  selection: 'Explicit single-record selection from the six-record quinoprotein assay
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:cadmium
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary-study abstract was inspected; no full-text concentrations, raw interconversion
  data or atomic structures were independently assessed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably
  registered locally; Drive publication was pending in the inspected curator receipts.
  No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
