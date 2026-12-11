# Independent review of bis-molybdopterin-tungsten graph additions at f0b46c7

- Review: 20261211T071431Z-bis-molybdopterin-tungsten-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:00:00Z
- Finished UTC: 2026-12-11T07:14:31Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/bis-molybdopterin-tungsten.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.

Selection: Explicit single-record selection from the ten-record molybdenum, tungsten, heme and nickel-iron cluster tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0b46c77693bbe9f642ece2329e4f070e54c6119.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:bis-molybdopterin-tungsten | data/cofactors/bis-molybdopterin-tungsten.yaml # /causal_graphs | maintained | bis-molybdopterin-tungsten causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:bis-molybdopterin-tungsten | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 822.99 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:bis-molybdopterin-tungsten | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:bis-molybdopterin-tungsten | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:bis-molybdopterin-tungsten | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:bis-molybdopterin-tungsten | All ten input sets match the immutable pin. Ten graphs and twelve edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:bis-molybdopterin-tungsten.

CHEBI:30402 is the magnesium-containing bis-pyranopterin tungsten reference scaffold, distinct from nucleotide-bearing tungsten bis-MGD. Official structure and 1AOR component 58M plus separate Mg support this identity without equating the separate Fe-S cluster or assigning all ligand protons.

### Edge aor-tungstopterin-binding

graph: supported. Targets: CofactorMech:bis-molybdopterin-tungsten.

The 2.3-angstrom P. furiosus AOR structure directly places a bis-pyranopterin W site in each subunit, with four dithiolene sulfur ligands. BINDS is sufficient for the measured structural association; no activity is inferred from the crystal.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:bis-molybdopterin-tungsten.

Archaeal AOR and its bound cofactor are the selected endpoint. Guanine dinucleotides, W redox transitions, aldehyde electron-transfer steps and catalytic reconstitution are not imported.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:bis-molybdopterin-tungsten.

A single structural association edge fully supports the declared endpoint. A catalytic chain is neither promised nor supported by the selected abstract alone.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:bis-molybdopterin-tungsten.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/bis-molybdopterin-tungsten.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/bis-molybdopterin-tungsten/2026-12-11T065531Z-codex-causal-curator-92a444.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:30402; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json; results entry for bis-molybdopterin-tungsten | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-7878465 | https://pubmed.ncbi.nlm.nih.gov/7878465/; Primary metadata and complete abstract inspected; full article access not implied | supports | Primary abstract resolves the P. furiosus AOR cofactor as W coordinated by four dithiolene sulfurs of two cyclized pyranopterins. |
| aor-identity | https://www.rcsb.org/structure/1AOR; Retained official RCSB 1AOR small molecules and relevant official chemical-identity response | supports | 1AOR distinguishes tungstopterin component 58M and magnesium from the separate iron-sulfur cluster; the chemical anchor is the Mg-containing non-MGD reference scaffold. |
| native-gate | .temp/causal-expansion-20261211/check-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Scientific access comprises the inspected primary abstract and declared chemical-identity resources; no complete primary article or raw crystallographic/spectroscopic reanalysis is claimed. Official RCSB identity evidence was additionally inspected.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 16 selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Twelve metadata abstracts, two rendered primary-text responses and two official database response artifacts are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T071431Z-bis-molybdopterin-tungsten-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of bis-molybdopterin-tungsten graph additions at f0b46c7
started_at: '2026-12-11T07:00:00Z'
finished_at: '2026-12-11T07:14:31Z'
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
  git_revision: f0b46c77693bbe9f642ece2329e4f070e54c6119
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-15.yaml
    sha256: 696abf16a05f29497f2bf8e63b4cb54d9591fbbe414081ea4b21cad250a1beeb
    role: context
  - path: data/cofactors/bis-molybdopterin-tungsten.yaml
    sha256: bbf021f4165ba8811d45c8bf8e37b0bec3a5f8c0bcf862591a6366d545232165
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
  - path: history/records/bis-molybdopterin-tungsten/2026-12-11T065531Z-codex-causal-curator-92a444.yaml
    sha256: 2f94f72e5a8bc802c49289412df736ebb6bc4a4d359105f0c17ccbd4a7ac8ea1
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:bis-molybdopterin-tungsten
  path: data/cofactors/bis-molybdopterin-tungsten.yaml
  label: bis-molybdopterin-tungsten causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bis-molybdopterin-tungsten.yaml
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
  - CofactorMech:bis-molybdopterin-tungsten
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 822.99 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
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
  - CofactorMech:bis-molybdopterin-tungsten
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
  - CofactorMech:bis-molybdopterin-tungsten
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-15/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  summary: All ten input sets match the immutable pin. Ten graphs and twelve edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/bis-molybdopterin-tungsten.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: bbf021f4165ba8811d45c8bf8e37b0bec3a5f8c0bcf862591a6366d545232165
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/bis-molybdopterin-tungsten/2026-12-11T065531Z-codex-causal-curator-92a444.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 2f94f72e5a8bc802c49289412df736ebb6bc4a4d359105f0c17ccbd4a7ac8ea1
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30402
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json
  locator: results entry for bis-molybdopterin-tungsten
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: e5ce7f34703a8cff36187b94259b3b6ae45759b639701d92640bdbe70fb01709
- evidence_id: pmid-7878465
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7878465/
  locator: Primary metadata and complete abstract inspected; full article access not
    implied
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Primary abstract resolves the P. furiosus AOR cofactor as W coordinated
    by four dithiolene sulfurs of two cyclized pyranopterins.
  snapshot_sha256: 40ee9a7a95a10ef4b613026aba8e33b40eb7eee682f088823a31d8edf91f745e
- evidence_id: aor-identity
  kind: database
  reference: https://www.rcsb.org/structure/1AOR
  locator: Retained official RCSB 1AOR small molecules and relevant official chemical-identity
    response
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: 1AOR distinguishes tungstopterin component 58M and magnesium from the separate
    iron-sulfur cluster; the chemical anchor is the Mg-containing non-MGD reference
    scaffold.
  snapshot_sha256: e0697358921740cc450f4bbe79378abdd5e9ba54a3c9de9c9773d89bef0b70c9
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 13d03380c23a28328205003bdf6d661dded9562cba947c3ab5ac14551f96311e
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:30402 is the magnesium-containing bis-pyranopterin tungsten reference
    scaffold, distinct from nucleotide-bearing tungsten bis-MGD. Official structure
    and 1AOR component 58M plus separate Mg support this identity without equating
    the separate Fe-S cluster or assigning all ligand protons.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  evidence_ids:
  - chemical
  - record
- assessment_id: aor-tungstopterin-binding
  area: graph
  topic: Edge aor-tungstopterin-binding
  outcome: supported
  summary: The 2.3-angstrom P. furiosus AOR structure directly places a bis-pyranopterin
    W site in each subunit, with four dithiolene sulfur ligands. BINDS is sufficient
    for the measured structural association; no activity is inferred from the crystal.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  evidence_ids:
  - pmid-7878465
  - aor-identity
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: Archaeal AOR and its bound cofactor are the selected endpoint. Guanine
    dinucleotides, W redox transitions, aldehyde electron-transfer steps and catalytic
    reconstitution are not imported.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  evidence_ids:
  - pmid-7878465
  - aor-identity
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: A single structural association edge fully supports the declared endpoint.
    A catalytic chain is neither promised nor supported by the selected abstract alone.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  evidence_ids:
  - pmid-7878465
  - aor-identity
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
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
    history in data/cofactors/bis-molybdopterin-tungsten.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.
  selection: 'Explicit single-record selection from the ten-record molybdenum, tungsten,
    heme and nickel-iron cluster tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Scientific access comprises the inspected primary abstract and declared chemical-identity
  resources; no complete primary article or raw crystallographic/spectroscopic reanalysis
  is claimed. Official RCSB identity evidence was additionally inspected.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 16 selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Twelve metadata
  abstracts, two rendered primary-text responses and two official database response
  artifacts are distinguished by access scope. No full text is included in this review
  bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
