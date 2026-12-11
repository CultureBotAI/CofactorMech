# Independent review of bacteriochlorophyll-a graph additions at 72fc7c8

- Review: 20261211T051905Z-bacteriochlorophyll-a-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:10:18Z
- Finished UTC: 2026-12-11T05:19:05Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/bacteriochlorophyll-a.yaml at exact revision 72fc7c8b0856b48787e6d912556c1cce2bb7b817.

Selection: Explicit single-record selection from the thirteen-record pigment tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 72fc7c8b0856b48787e6d912556c1cce2bb7b817.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:bacteriochlorophyll-a | data/cofactors/bacteriochlorophyll-a.yaml # /causal_graphs | maintained | bacteriochlorophyll-a causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:bacteriochlorophyll-a | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 498.95 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:bacteriochlorophyll-a | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:bacteriochlorophyll-a | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:bacteriochlorophyll-a | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:bacteriochlorophyll-a | All thirteen input sets match the immutable pin. Thirteen graphs and twenty edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:bacteriochlorophyll-a.

CHEBI:30033 is phytylated BChl a. Its ester tail differs from the geranylgeranyl pigment in the mutant; the neutral reference identifier is not used to assign an experimental protonation or coordination microstate.

### Edge native-pigment-binding

graph: supported. Targets: CofactorMech:bacteriochlorophyll-a.

The purified wild-type comparator contains phytylated BChl a. Primary HPLC/MS passages corroborate that identity and association with FMO; partial assembly of the mutant does not imply absolute dependence on phytol.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:bacteriochlorophyll-a.

The graph concerns wild-type Chlorobaculum tepidum FMO, with a bchP deletion preparation as the comparator. The mutant pigment is a separate species, and an apo-protein degradation mechanism is not asserted.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:bacteriochlorophyll-a.

A single binding edge suffices for the declared pigment-FMO association. It does not promise a complete energy-transfer or assembly mechanism, and no additional causal step is needed to support that endpoint.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:bacteriochlorophyll-a.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/data/cofactors/bacteriochlorophyll-a.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/history/records/bacteriochlorophyll-a/2026-12-11T050801Z-codex-causal-curator-73699e.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:30033; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-10/pin-and-history.json; results entry for bacteriochlorophyll-a | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| 20521767 | https://pubmed.ncbi.nlm.nih.gov/20521767/; Primary abstract: Wild-type pigment identity and purified FMO comparison | supports | The study distinguishes normal phytylated BChl a from a geranylgeranyl variant in purified FMO. |
| fmo | https://pmc.ncbi.nlm.nih.gov/articles/PMC3954975/; Wild-type/variant FMO passages; pigment analysis; assembly discussion | supports | Selected passages corroborate pigment identity, purified FMO comparison and the limits of assembly interpretation. |
| fmo-live | https://pmc.ncbi.nlm.nih.gov/articles/PMC3954975/; Live primary Methods: C. tepidum mutagenesis, culture, FMO purification and pigment analysis; Results Figure 3 discussion | supports | Live passages independently confirm bchP deletion, purification of both preparations and HPLC/MS identification of the wild-type phytylated pigment. |
| native-gate | .temp/causal-expansion-20261211/check-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The abstract, retained selected passages and live primary Methods/Results were inspected. No complete structural model, raw HPLC/MS data or spectroscopy was reanalysed.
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
review_id: 20261211T051905Z-bacteriochlorophyll-a-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of bacteriochlorophyll-a graph additions at 72fc7c8
started_at: '2026-12-11T05:10:18Z'
finished_at: '2026-12-11T05:19:05Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Before commitment,
    provided independent scope preflight and recommended adding the later R155L citation
    to the hydroxyechinenone edge; the curator made that edit. Final pinned bytes,
    primary evidence, identities and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 72fc7c8b0856b48787e6d912556c1cce2bb7b817
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-10.yaml
    sha256: 3e0680f94a4026ba71b1f3be594517fc6c1b14a02952a2e55696aaebb155cf13
    role: context
  - path: data/cofactors/bacteriochlorophyll-a.yaml
    sha256: aaa47fc58015ab11348385f9f566e32462713359216e6c32cfdc20d01bb52a0d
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
  - path: history/records/bacteriochlorophyll-a/2026-12-11T050801Z-codex-causal-curator-73699e.yaml
    sha256: 58293bc4b4ca20c9611c4ebd8ae6aa47d9dfdbea3522480730d8ad79865f5a9d
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:bacteriochlorophyll-a
  path: data/cofactors/bacteriochlorophyll-a.yaml
  label: bacteriochlorophyll-a causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bacteriochlorophyll-a.yaml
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
  - CofactorMech:bacteriochlorophyll-a
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 498.95 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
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
  - CofactorMech:bacteriochlorophyll-a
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
  - CofactorMech:bacteriochlorophyll-a
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-10/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  summary: All thirteen input sets match the immutable pin. Thirteen graphs and twenty
    edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/data/cofactors/bacteriochlorophyll-a.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: aaa47fc58015ab11348385f9f566e32462713359216e6c32cfdc20d01bb52a0d
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/history/records/bacteriochlorophyll-a/2026-12-11T050801Z-codex-causal-curator-73699e.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 58293bc4b4ca20c9611c4ebd8ae6aa47d9dfdbea3522480730d8ad79865f5a9d
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30033
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-10/pin-and-history.json
  locator: results entry for bacteriochlorophyll-a
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5cc81b99a4ace740dbecabbe9c642e11fc676b52b07ca596fed79b0c364bf616
- evidence_id: '20521767'
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20521767/
  locator: 'Primary abstract: Wild-type pigment identity and purified FMO comparison'
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: The study distinguishes normal phytylated BChl a from a geranylgeranyl
    variant in purified FMO.
  snapshot_sha256: 70a210260052f711ccf7984dc7f41e6fda6776c8198a4b56d998cd692c4fcdaa
- evidence_id: fmo
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3954975/
  locator: Wild-type/variant FMO passages; pigment analysis; assembly discussion
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Selected passages corroborate pigment identity, purified FMO comparison
    and the limits of assembly interpretation.
  snapshot_sha256: e59a88ec723e13624fa11749058b52a0e133c1b68ed97d37859fe92f86ea0947
- evidence_id: fmo-live
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3954975/
  locator: 'Live primary Methods: C. tepidum mutagenesis, culture, FMO purification
    and pigment analysis; Results Figure 3 discussion'
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Live passages independently confirm bchP deletion, purification of both
    preparations and HPLC/MS identification of the wild-type phytylated pigment.
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b2ab77c44d4d845d24e6d49e1d45a2b4741a75c19c1fe99d37110950a7e62ea3
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:30033 is phytylated BChl a. Its ester tail differs from the geranylgeranyl
    pigment in the mutant; the neutral reference identifier is not used to assign
    an experimental protonation or coordination microstate.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  evidence_ids:
  - chemical
  - record
- assessment_id: native-pigment-binding
  area: graph
  topic: Edge native-pigment-binding
  outcome: supported
  summary: The purified wild-type comparator contains phytylated BChl a. Primary HPLC/MS
    passages corroborate that identity and association with FMO; partial assembly
    of the mutant does not imply absolute dependence on phytol.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  evidence_ids:
  - '20521767'
  - fmo
  - fmo-live
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The graph concerns wild-type Chlorobaculum tepidum FMO, with a bchP deletion
    preparation as the comparator. The mutant pigment is a separate species, and an
    apo-protein degradation mechanism is not asserted.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  evidence_ids:
  - '20521767'
  - fmo
  - fmo-live
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: A single binding edge suffices for the declared pigment-FMO association.
    It does not promise a complete energy-transfer or assembly mechanism, and no additional
    causal step is needed to support that endpoint.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  evidence_ids:
  - '20521767'
  - fmo
  - fmo-live
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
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
    history in data/cofactors/bacteriochlorophyll-a.yaml at exact revision 72fc7c8b0856b48787e6d912556c1cce2bb7b817.
  selection: 'Explicit single-record selection from the thirteen-record pigment tranche
    in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:bacteriochlorophyll-a
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The abstract, retained selected passages and live primary Methods/Results were inspected.
  No complete structural model, raw HPLC/MS data or spectroscopy was reanalysed.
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
