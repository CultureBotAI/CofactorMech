# Independent review of iron-molybdenum-cofactor graph additions at 79fca4a

- Review: 20261211T073416Z-iron-molybdenum-cofactor-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:21:23Z
- Finished UTC: 2026-12-11T07:34:16Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/iron-molybdenum-cofactor.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.

Selection: Explicit single-record selection from the twenty-three-record pigment, redox-form, prosthetic-group and chemical-model tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79fca4a08d9098bab4081a0bff8abffb93772d52.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:iron-molybdenum-cofactor | data/cofactors/iron-molybdenum-cofactor.yaml # /causal_graphs | maintained | iron-molybdenum-cofactor causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:iron-molybdenum-cofactor | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 744.21 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:iron-molybdenum-cofactor | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:iron-molybdenum-cofactor | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:iron-molybdenum-cofactor | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:iron-molybdenum-cofactor | All twenty-three input sets match the immutable pin. Twenty-three graphs and twenty-four edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:iron-molybdenum-cofactor.

Current CHEBI:30409 is the carbon-containing Fe7MoS9C-homocitrate cofactor, rather than the obsolete carbon-free formulation. RCSB3U7Q stores inorganic ICS and homocitrate HCA separately; their associated scaffold is represented. The P-cluster and Mo-free precursor are distinct.

### Edge femoco-protein-association

graph: supported. Targets: CofactorMech:iron-molybdenum-cofactor.

The primary 1.0 A model resolves FeMo cofactors within A. vinelandii MoFe protein and assigns their central atoms to carbon. Uniform 13C versus 15N labeling and ESEEM provide complementary carbon-sensitive evidence. RCSB3U7Q confirms the protein, resolution, ICS and HCA components. This directly supports the bounded protein association.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:iron-molybdenum-cofactor.

The selected bacterial MoFe protein structure and isotope-labeled preparations do not establish every metal valence, proton or electron count.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:iron-molybdenum-cofactor.

Structural association is adequate. Nitrogen binding, stepwise hydrogenation and catalytic sufficiency require different experiments and are correctly excluded.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:iron-molybdenum-cofactor.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/iron-molybdenum-cofactor.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/iron-molybdenum-cofactor/2026-12-11T071954Z-codex-causal-curator-27289f.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:30409; Official ChEBI identity and structure inspected during independent preflight; preserved pinned source projection compared | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json; results entry for iron-molybdenum-cofactor | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s30 | https://pubmed.ncbi.nlm.nih.gov/22096190/; Primary-study metadata and abstract | supports | Primary-study metadata and abstract Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s36 | https://www.ebi.ac.uk/chebi/CHEBI:30409; Official methylene-THF, R-dihydrolipoamide and FeMoco reference identities; FeFe/V entries retained for unresolved gap comparison. | supports | Official methylene-THF, R-dihydrolipoamide and FeMoco reference identities; FeFe/V entries retained for unresolved gap comparison. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s37 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3268367/; Primary 1.0angstrom FeMoco structure and isotope-ESEEM Results; structure3U7Q and separated ICS/HCA components. | supports | Primary 1.0angstrom FeMoco structure and isotope-ESEEM Results; structure3U7Q and separated ICS/HCA components. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract, the complete rendered one-page primary article and official RCSB3U7Q entry were inspected. Raw diffraction/ESEEM data and supplementary material were not reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 40 selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Metadata abstracts, rendered primary text, indexed primary passages and official database response artifacts are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073416Z-iron-molybdenum-cofactor-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of iron-molybdenum-cofactor graph additions at 79fca4a
started_at: '2026-12-11T07:21:23Z'
finished_at: '2026-12-11T07:34:16Z'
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
  git_revision: 79fca4a08d9098bab4081a0bff8abffb93772d52
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-16.yaml
    sha256: 9da09726359e629d486251957381747c6daa946af1c1a904b6a81e64f7fcc57c
    role: context
  - path: data/cofactors/iron-molybdenum-cofactor.yaml
    sha256: 02dd972cdb23c618c187108ee9b706ef9f217798ebb65b6a39ff0d96bf7dca98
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
  - path: history/records/iron-molybdenum-cofactor/2026-12-11T071954Z-codex-causal-curator-27289f.yaml
    sha256: 713eedebe7660903578660ac78ef6ba3beeb293ecaa3971fb0732aaf44127bf5
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:iron-molybdenum-cofactor
  path: data/cofactors/iron-molybdenum-cofactor.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-molybdenum-cofactor.yaml
    role: maintained scientific record
  selector: /causal_graphs
  label: iron-molybdenum-cofactor causal-graph additions
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 744.21 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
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
  - CofactorMech:iron-molybdenum-cofactor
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
  - CofactorMech:iron-molybdenum-cofactor
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-16/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  summary: All twenty-three input sets match the immutable pin. Twenty-three graphs
    and twenty-four edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/iron-molybdenum-cofactor.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 02dd972cdb23c618c187108ee9b706ef9f217798ebb65b6a39ff0d96bf7dca98
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/iron-molybdenum-cofactor/2026-12-11T071954Z-codex-causal-curator-27289f.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 713eedebe7660903578660ac78ef6ba3beeb293ecaa3971fb0732aaf44127bf5
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30409
  locator: Official ChEBI identity and structure inspected during independent preflight;
    preserved pinned source projection compared
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json
  locator: results entry for iron-molybdenum-cofactor
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5f5d858fb7e20127949239e2b216e5e230414a68264b9d5ce6f2fad24eccd72e
- evidence_id: s30
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/22096190/
  locator: Primary-study metadata and abstract
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary-study metadata and abstract Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: 910e56ac77f67437572fd76c7052ca7a36cfc35d873a1868d6630408d2f51b00
- evidence_id: s36
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30409
  locator: Official methylene-THF, R-dihydrolipoamide and FeMoco reference identities;
    FeFe/V entries retained for unresolved gap comparison.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Official methylene-THF, R-dihydrolipoamide and FeMoco reference identities;
    FeFe/V entries retained for unresolved gap comparison. Original response access
    scope was independently checked; exact source hash and durable local receipt verified.
    Drive publication remains pending.
  snapshot_sha256: 3e954556e77da477d5243d1c0c56c3bb858accfeb3ec9cee14ec3aa25efae522
- evidence_id: s37
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3268367/
  locator: Primary 1.0angstrom FeMoco structure and isotope-ESEEM Results; structure3U7Q
    and separated ICS/HCA components.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary 1.0angstrom FeMoco structure and isotope-ESEEM Results; structure3U7Q
    and separated ICS/HCA components. Original response access scope was independently
    checked; exact source hash and durable local receipt verified. Drive publication
    remains pending.
  snapshot_sha256: 5459e5644b6acb132c01c3922ea0735ffaff1103387172682e05949aa7d1a9bd
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-16.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:34:16Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 14f8889adebc775fce8c7b0b600329aa9eeb1f440e625bad02197ff2054676d3
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-16.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:34:16Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-16.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:34:16Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-16.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:34:16Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: Current CHEBI:30409 is the carbon-containing Fe7MoS9C-homocitrate cofactor,
    rather than the obsolete carbon-free formulation. RCSB3U7Q stores inorganic ICS
    and homocitrate HCA separately; their associated scaffold is represented. The
    P-cluster and Mo-free precursor are distinct.
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  evidence_ids:
  - chemical
  - record
  - s36
- assessment_id: femoco-protein-association
  area: graph
  topic: Edge femoco-protein-association
  outcome: supported
  summary: The primary 1.0 A model resolves FeMo cofactors within A. vinelandii MoFe
    protein and assigns their central atoms to carbon. Uniform 13C versus 15N labeling
    and ESEEM provide complementary carbon-sensitive evidence. RCSB3U7Q confirms the
    protein, resolution, ICS and HCA components. This directly supports the bounded
    protein association.
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  evidence_ids:
  - s30
  - s37
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The selected bacterial MoFe protein structure and isotope-labeled preparations
    do not establish every metal valence, proton or electron count.
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  evidence_ids:
  - s30
  - s36
  - s37
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Structural association is adequate. Nitrogen binding, stepwise hydrogenation
    and catalytic sufficiency require different experiments and are correctly excluded.
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  evidence_ids:
  - s30
  - s36
  - s37
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:iron-molybdenum-cofactor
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
    history in data/cofactors/iron-molybdenum-cofactor.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.
  selection: 'Explicit single-record selection from the twenty-three-record pigment,
    redox-form, prosthetic-group and chemical-model tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:iron-molybdenum-cofactor
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract, the complete rendered one-page primary article and official RCSB3U7Q
  entry were inspected. Raw diffraction/ESEEM data and supplementary material were
  not reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 40 selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Metadata abstracts,
  rendered primary text, indexed primary passages and official database response artifacts
  are distinguished by access scope. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
