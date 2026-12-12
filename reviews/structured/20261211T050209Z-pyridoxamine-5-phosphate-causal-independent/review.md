# Independent review of pyridoxamine-5-phosphate graph additions at afb52b8

- Review: 20261211T050209Z-pyridoxamine-5-phosphate-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:47:36Z
- Finished UTC: 2026-12-11T05:02:09Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/pyridoxamine-5-phosphate.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.

Selection: Explicit single-record selection from the three-record CoB/F420/PMP tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base afb52b8b07260b943ad00f310068515974343845.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:pyridoxamine-5-phosphate | data/cofactors/pyridoxamine-5-phosphate.yaml # /causal_graphs | maintained | pyridoxamine-5-phosphate causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:pyridoxamine-5-phosphate | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 850.74 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:pyridoxamine-5-phosphate | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:pyridoxamine-5-phosphate | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:pyridoxamine-5-phosphate | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:pyridoxamine-5-phosphate | All three input sets match the immutable pin. Three graphs and six edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

CHEBI:18335 identifies PMP, distinct from PNP, PLP and FMN. COFACTOR marks the record anchor; the graph explicitly assigns PMP a substrate role in this reaction and FMN the catalytic flavin role, without assigning solution protonation.

### Edge pmp-substrate-turnover

graph: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

The primary abstract directly reports PMP turnover by purified FMN-containing E. coli K-12 PdxH with oxygen. The edge states a substrate dependency, not a bound-cofactor requirement.

### Edge peroxide-formation

graph: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

The abstract explicitly reports hydrogen peroxide production during aerobic PNP/PMP oxidation. The graph does not assign an exact yield or infer oxidative stress in cells.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

The in-vitro substrate assay is separated from physiological preference: the authors favor PNP based on relative catalytic efficiencies. A substrate role here does not certify PMP-dependent catalysis in an aminotransferase.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

The two edges cover the declared PMP-utilization and peroxide endpoint. They are sufficient for that assay scope, while PLP biosynthesis, complete stoichiometry and physiological flux remain outside the graph.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:pyridoxamine-5-phosphate.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/pyridoxamine-5-phosphate.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/pyridoxamine-5-phosphate/2026-12-11T044600Z-codex-causal-curator-ea788d.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:18335; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json; results entry for pyridoxamine-5-phosphate | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pdxh | https://pubmed.ncbi.nlm.nih.gov/7860596/; Primary abstract; purified enzyme FMN content, oxygen-dependent PNP/PMP kinetics and hydrogen peroxide production | supports | PMP is a substrate of the purified FMN enzyme under aerobic conditions, with peroxide production; relative efficiencies favor PNP physiologically. |
| native-gate | .temp/causal-expansion-20261211/check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract was inspected and matched to the live PubMed text. Full-text reaction stoichiometry, raw peroxide measurements and cellular flux were not independently assessed.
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
review_id: 20261211T050209Z-pyridoxamine-5-phosphate-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of pyridoxamine-5-phosphate graph additions at afb52b8
started_at: '2026-12-11T04:47:36Z'
finished_at: '2026-12-11T05:02:09Z'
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
  git_revision: afb52b8b07260b943ad00f310068515974343845
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-09.yaml
    sha256: 93af3ceaa98f1576a1c0ccbb8629641ae68a742f8845b85d58e3ba382c68a85e
    role: context
  - path: data/cofactors/pyridoxamine-5-phosphate.yaml
    sha256: 26ec80ec2611e2cccba27a85324b67051c29361f10504696d999ef0c4894c8cf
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
  - path: history/records/pyridoxamine-5-phosphate/2026-12-11T044600Z-codex-causal-curator-ea788d.yaml
    sha256: 3365e9f81201fbd0538286ac13029ae9ce764e8f12336bf41304272ccba117e0
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:pyridoxamine-5-phosphate
  path: data/cofactors/pyridoxamine-5-phosphate.yaml
  label: pyridoxamine-5-phosphate causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyridoxamine-5-phosphate.yaml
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
  - CofactorMech:pyridoxamine-5-phosphate
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 850.74 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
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
  - CofactorMech:pyridoxamine-5-phosphate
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
  - CofactorMech:pyridoxamine-5-phosphate
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-09/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  summary: All three input sets match the immutable pin. Three graphs and six edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/pyridoxamine-5-phosphate.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 26ec80ec2611e2cccba27a85324b67051c29361f10504696d999ef0c4894c8cf
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/pyridoxamine-5-phosphate/2026-12-11T044600Z-codex-causal-curator-ea788d.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 3365e9f81201fbd0538286ac13029ae9ce764e8f12336bf41304272ccba117e0
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:18335
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json
  locator: results entry for pyridoxamine-5-phosphate
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 093f92955949069db70b27d01766913c7025640d36a64fbecc7d3aff53090140
- evidence_id: pdxh
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7860596/
  locator: Primary abstract; purified enzyme FMN content, oxygen-dependent PNP/PMP
    kinetics and hydrogen peroxide production
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: PMP is a substrate of the purified FMN enzyme under aerobic conditions,
    with peroxide production; relative efficiencies favor PNP physiologically.
  snapshot_sha256: 44ed136699f2d450cadbe289bdd2616dbb189065449fea85fc12c09298635119
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 919ee017371d4d07d679f02bca05f7aebc4559a90ad4a78d8e2b80b725e00ee4
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:18335 identifies PMP, distinct from PNP, PLP and FMN. COFACTOR marks
    the record anchor; the graph explicitly assigns PMP a substrate role in this reaction
    and FMN the catalytic flavin role, without assigning solution protonation.
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  evidence_ids:
  - chemical
  - record
- assessment_id: pmp-substrate-turnover
  area: graph
  topic: Edge pmp-substrate-turnover
  outcome: supported
  summary: The primary abstract directly reports PMP turnover by purified FMN-containing
    E. coli K-12 PdxH with oxygen. The edge states a substrate dependency, not a bound-cofactor
    requirement.
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  evidence_ids:
  - pdxh
  - record
- assessment_id: peroxide-formation
  area: graph
  topic: Edge peroxide-formation
  outcome: supported
  summary: The abstract explicitly reports hydrogen peroxide production during aerobic
    PNP/PMP oxidation. The graph does not assign an exact yield or infer oxidative
    stress in cells.
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  evidence_ids:
  - pdxh
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: 'The in-vitro substrate assay is separated from physiological preference:
    the authors favor PNP based on relative catalytic efficiencies. A substrate role
    here does not certify PMP-dependent catalysis in an aminotransferase.'
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  evidence_ids:
  - pdxh
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two edges cover the declared PMP-utilization and peroxide endpoint.
    They are sufficient for that assay scope, while PLP biosynthesis, complete stoichiometry
    and physiological flux remain outside the graph.
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  evidence_ids:
  - pdxh
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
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
    history in data/cofactors/pyridoxamine-5-phosphate.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.
  selection: 'Explicit single-record selection from the three-record CoB/F420/PMP
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:pyridoxamine-5-phosphate
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract was inspected and matched to the live PubMed text. Full-text
  reaction stoichiometry, raw peroxide measurements and cellular flux were not independently
  assessed.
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
