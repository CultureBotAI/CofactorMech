# Independent review of tetrahydromonapterin graph additions at dff0393

- Review: 20261211T054024Z-tetrahydromonapterin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:34:18Z
- Finished UTC: 2026-12-11T05:40:24Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/tetrahydromonapterin.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dff0393aaaabb9258407bce928514b6b09d04e0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:tetrahydromonapterin | data/cofactors/tetrahydromonapterin.yaml # /causal_graphs | maintained | tetrahydromonapterin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:tetrahydromonapterin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 459.85 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:tetrahydromonapterin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:tetrahydromonapterin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:tetrahydromonapterin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:tetrahydromonapterin | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:tetrahydromonapterin.

Live CHEBI:71177 represents tetrahydromonapterin with specified side-chain stereochemistry and unspecified ring C6 configuration. It is distinct from tetrahydrobiopterin and oxidized monapterin; the graph does not universalize all stereoisomers.

### Edge physiological-cofactor

graph: supported. Targets: CofactorMech:tetrahydromonapterin.

Selective monapterin loss, gene complementation and PhhA-dependent growth jointly support the authors' physiological cofactor assignment. AUTHOR_INTERPRETATION is appropriate because oxidized pterin profiling and genetic dependence do not directly visualize bound reduced cofactor or purified-cofactor add-back.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:tetrahydromonapterin.

PAO1 tyrA loss makes PhhA necessary for tyrosine; folX loss removes that rescue. E. coli data use heterologous Pseudomonas PhhA/PhhB, and folM/folX complementation is not incorrectly assigned to native E. coli PhhA.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:tetrahydromonapterin.

The bounded physiological interpretation is supported by complementary chemical and genetic evidence. No additional directly observed binding or redox edge is necessary to state that interpretation honestly.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:tetrahydromonapterin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/tetrahydromonapterin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/tetrahydromonapterin/2026-12-11T052903Z-codex-causal-curator-ea9908.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:71177; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json; results entry for tetrahydromonapterin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid19897652 | https://pubmed.ncbi.nlm.nih.gov/19897652/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Selective monapterin loss, folX/folM genetic dependence and complementation support the physiological PhhA cofactor interpretation in heterologous E. coli and tyrA-deficient P. aeruginosa. |
| monapterin-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC2805310/; Rendered primary article: Methods, strains and pterin analysis; Results and Figures 3D/5 | supports | Pterins are oxidized before HPLC. E. coli rescue uses heterologous PhhA/PhhB and folX/folM complementation; PAO1 tyrA/folX deletions establish conditional tyrosine auxotrophy. The physiological reduced-cofactor assignment integrates these findings. |
| native-gate | .temp/causal-expansion-20261211/check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and rendered article Methods/Results/Figures 3D/5 were inspected. HPLC after oxidation cannot independently establish secreted pterin reduction state, as the graph explicitly notes.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 17 selected source artifacts match the pinned manifest and durable local registration receipts. Drive publication is pending, not successful sharing. The PMC4988493 receipt completed after the scientific commit and confirms the same object/record hashes; its pinned manifest correctly records publication in progress at commitment. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T054024Z-tetrahydromonapterin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of tetrahydromonapterin graph additions at dff0393
started_at: '2026-12-11T05:34:18Z'
finished_at: '2026-12-11T05:40:24Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them. Final immutable record bytes, primary evidence, identities, graph scope
    and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: dff0393aaaabb9258407bce928514b6b09d04e0b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-11.yaml
    sha256: a901f97512a5d44bdc45607b545ce2e8817988189fdc354395e37625a0c53e37
    role: context
  - path: data/cofactors/tetrahydromonapterin.yaml
    sha256: 606d8bd00f3efa17ca333fc34638d943b8579734849292209c26a36b26f45da9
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
  - path: history/records/tetrahydromonapterin/2026-12-11T052903Z-codex-causal-curator-ea9908.yaml
    sha256: 553425a8d4520e733e588482f9ab89fefe1b8d6f10d31048886d9a2be04103a9
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:tetrahydromonapterin
  path: data/cofactors/tetrahydromonapterin.yaml
  label: tetrahydromonapterin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydromonapterin.yaml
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
  - CofactorMech:tetrahydromonapterin
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 459.85 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:tetrahydromonapterin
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
  - CofactorMech:tetrahydromonapterin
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
  - CofactorMech:tetrahydromonapterin
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-11/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:tetrahydromonapterin
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/tetrahydromonapterin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 606d8bd00f3efa17ca333fc34638d943b8579734849292209c26a36b26f45da9
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/tetrahydromonapterin/2026-12-11T052903Z-codex-causal-curator-ea9908.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 553425a8d4520e733e588482f9ab89fefe1b8d6f10d31048886d9a2be04103a9
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71177
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json
  locator: results entry for tetrahydromonapterin
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1dfef63900887e2eec4983f451806c9f3a836e90694503b2fa950b9c6795d5ba
- evidence_id: pmid19897652
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19897652/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Selective monapterin loss, folX/folM genetic dependence and complementation
    support the physiological PhhA cofactor interpretation in heterologous E. coli
    and tyrA-deficient P. aeruginosa.
  snapshot_sha256: 2fddf0cdd241ec7f8c6165b04b9094f43b3d1d4ed150a2a5edb988a677e30805
- evidence_id: monapterin-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2805310/
  locator: 'Rendered primary article: Methods, strains and pterin analysis; Results
    and Figures 3D/5'
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Pterins are oxidized before HPLC. E. coli rescue uses heterologous PhhA/PhhB
    and folX/folM complementation; PAO1 tyrA/folX deletions establish conditional
    tyrosine auxotrophy. The physiological reduced-cofactor assignment integrates
    these findings.
  snapshot_sha256: 9a3ec51439104c2ba9f7788cbbc706fe7889e0d238fa48fca4de626d46bab491
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 9559d3237203cd5a1196e0fde2d27cad90706ffbc4d13e9d8288b6aca4397ecd
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: Live CHEBI:71177 represents tetrahydromonapterin with specified side-chain
    stereochemistry and unspecified ring C6 configuration. It is distinct from tetrahydrobiopterin
    and oxidized monapterin; the graph does not universalize all stereoisomers.
  target_ids:
  - CofactorMech:tetrahydromonapterin
  evidence_ids:
  - chemical
  - record
- assessment_id: physiological-cofactor
  area: graph
  topic: Edge physiological-cofactor
  outcome: supported
  summary: Selective monapterin loss, gene complementation and PhhA-dependent growth
    jointly support the authors' physiological cofactor assignment. AUTHOR_INTERPRETATION
    is appropriate because oxidized pterin profiling and genetic dependence do not
    directly visualize bound reduced cofactor or purified-cofactor add-back.
  target_ids:
  - CofactorMech:tetrahydromonapterin
  evidence_ids:
  - pmid19897652
  - monapterin-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: PAO1 tyrA loss makes PhhA necessary for tyrosine; folX loss removes that
    rescue. E. coli data use heterologous Pseudomonas PhhA/PhhB, and folM/folX complementation
    is not incorrectly assigned to native E. coli PhhA.
  target_ids:
  - CofactorMech:tetrahydromonapterin
  evidence_ids:
  - pmid19897652
  - monapterin-text
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The bounded physiological interpretation is supported by complementary
    chemical and genetic evidence. No additional directly observed binding or redox
    edge is necessary to state that interpretation honestly.
  target_ids:
  - CofactorMech:tetrahydromonapterin
  evidence_ids:
  - pmid19897652
  - monapterin-text
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:tetrahydromonapterin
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
    history in data/cofactors/tetrahydromonapterin.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:tetrahydromonapterin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and rendered article Methods/Results/Figures 3D/5 were inspected.
  HPLC after oxidation cannot independently establish secreted pterin reduction state,
  as the graph explicitly notes.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 17 selected source artifacts match the pinned manifest and durable local registration
  receipts. Drive publication is pending, not successful sharing. The PMC4988493 receipt
  completed after the scientific commit and confirms the same object/record hashes;
  its pinned manifest correctly records publication in progress at commitment. No
  full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
