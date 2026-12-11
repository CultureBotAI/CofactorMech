# Independent review of mo-molybdopterin graph additions at 79fca4a

- Review: 20261211T073416Z-mo-molybdopterin-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/mo-molybdopterin.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.

Selection: Explicit single-record selection from the twenty-three-record pigment, redox-form, prosthetic-group and chemical-model tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79fca4a08d9098bab4081a0bff8abffb93772d52.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mo-molybdopterin | data/cofactors/mo-molybdopterin.yaml # /causal_graphs | maintained | mo-molybdopterin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mo-molybdopterin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 744.21 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mo-molybdopterin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mo-molybdopterin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:mo-molybdopterin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mo-molybdopterin | All twenty-three input sets match the immutable pin. Twenty-three graphs and twenty-four edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:mo-molybdopterin.

CHEBI:71306 is the dioxo-hydroxo molybdopterin reference scaffold. The remediated CCD DYI in 2W3R has the same elemental formula/scaffold with a different formal-charge representation, explicitly disclosed. Active sulfurated Moco is not substituted.

### Edge desulfo-moco-association

graph: supported. Targets: CofactorMech:mo-molybdopterin.

The primary abstract identifies an inactive desulfo R. capsulatus XDH/hypoxanthine crystal preparation. The official 2W3R v2.0 structure independently lists DYI, molybdopterin hydrox dioxo molybdenum, in the Mo-containing subunits at 2.90 A. This supports dioxo-scaffold association without claiming the crystal independently measured exact metal valence or ligand protonation.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:mo-molybdopterin.

R. capsulatus XDH expressed in E. coli is selected in its inactive desulfo form. Its retained cofactor is not interpreted as enabling normal XDH turnover.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:mo-molybdopterin.

A structural association edge is adequate because deposited scaffold identity corroborates the abstract. This differs from merely inferring an unknown ligand set from a destructive pterin assay.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:mo-molybdopterin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/mo-molybdopterin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/mo-molybdopterin/2026-12-11T071930Z-codex-causal-curator-47f8ae.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:71306; Official ChEBI identity and structure inspected during independent preflight; preserved pinned source projection compared | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json; results entry for mo-molybdopterin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s26 | https://pubmed.ncbi.nlm.nih.gov/19109249/; Primary-study metadata and abstract | supports | Primary-study metadata and abstract Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s32 | https://www.rcsb.org/structure/2W3R; Desulfo bacterial XDH structure2W3R version2.0 and remediated ligandDYI identity. | supports | Desulfo bacterial XDH structure2W3R version2.0 and remediated ligandDYI identity. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s33 | https://www.ebi.ac.uk/chebi/CHEBI:71306; Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI; unresolved formal-charge precision retained. | supports | Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI; unresolved formal-charge precision retained. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and official remediated RCSB2W3R/DYI entries were inspected. Full original primary Results were unavailable. A failed unrelated PMC request in the retained response is not counted as full-text access.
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
review_id: 20261211T073416Z-mo-molybdopterin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of mo-molybdopterin graph additions at 79fca4a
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
  - path: data/cofactors/mo-molybdopterin.yaml
    sha256: 29a7349919a6599d907fb935e279d30d7554dc0b36fe173226b2c68ee5e18475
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
  - path: history/records/mo-molybdopterin/2026-12-11T071930Z-codex-causal-curator-47f8ae.yaml
    sha256: 926c63b310e6e8d61d7ccdc0ab96f9853d4f15269d2cd3c72ba75a45c1f05d9c
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:mo-molybdopterin
  path: data/cofactors/mo-molybdopterin.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-molybdopterin.yaml
    role: maintained scientific record
  selector: /causal_graphs
  label: mo-molybdopterin causal-graph additions
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-molybdopterin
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
  - CofactorMech:mo-molybdopterin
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
  - CofactorMech:mo-molybdopterin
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
  - CofactorMech:mo-molybdopterin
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
  - CofactorMech:mo-molybdopterin
  summary: All twenty-three input sets match the immutable pin. Twenty-three graphs
    and twenty-four edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/mo-molybdopterin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 29a7349919a6599d907fb935e279d30d7554dc0b36fe173226b2c68ee5e18475
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/mo-molybdopterin/2026-12-11T071930Z-codex-causal-curator-47f8ae.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 926c63b310e6e8d61d7ccdc0ab96f9853d4f15269d2cd3c72ba75a45c1f05d9c
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71306
  locator: Official ChEBI identity and structure inspected during independent preflight;
    preserved pinned source projection compared
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json
  locator: results entry for mo-molybdopterin
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5f5d858fb7e20127949239e2b216e5e230414a68264b9d5ce6f2fad24eccd72e
- evidence_id: s26
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19109249/
  locator: Primary-study metadata and abstract
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary-study metadata and abstract Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: 21d01b7a36bbcfc9e5e2f2a31784ef17535a904f0d6daadee6d7503abd463196
- evidence_id: s32
  kind: database
  reference: https://www.rcsb.org/structure/2W3R
  locator: Desulfo bacterial XDH structure2W3R version2.0 and remediated ligandDYI
    identity.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Desulfo bacterial XDH structure2W3R version2.0 and remediated ligandDYI
    identity. Original response access scope was independently checked; exact source
    hash and durable local receipt verified. Drive publication remains pending.
  snapshot_sha256: 084f066eb6f1ab53e62fdaad291da254ee3317ea5b4a287b6dac069bad2199b9
- evidence_id: s33
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71306
  locator: Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI;
    unresolved formal-charge precision retained.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI;
    unresolved formal-charge precision retained. Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: e85206d61d1a7aac5870f470181cb80c63c43da250175f1aafef0f561851f0e5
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
  summary: CHEBI:71306 is the dioxo-hydroxo molybdopterin reference scaffold. The
    remediated CCD DYI in 2W3R has the same elemental formula/scaffold with a different
    formal-charge representation, explicitly disclosed. Active sulfurated Moco is
    not substituted.
  target_ids:
  - CofactorMech:mo-molybdopterin
  evidence_ids:
  - chemical
  - record
  - s32
  - s33
- assessment_id: desulfo-moco-association
  area: graph
  topic: Edge desulfo-moco-association
  outcome: supported
  summary: The primary abstract identifies an inactive desulfo R. capsulatus XDH/hypoxanthine
    crystal preparation. The official 2W3R v2.0 structure independently lists DYI,
    molybdopterin hydrox dioxo molybdenum, in the Mo-containing subunits at 2.90 A.
    This supports dioxo-scaffold association without claiming the crystal independently
    measured exact metal valence or ligand protonation.
  target_ids:
  - CofactorMech:mo-molybdopterin
  evidence_ids:
  - s26
  - s32
  - s33
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: R. capsulatus XDH expressed in E. coli is selected in its inactive desulfo
    form. Its retained cofactor is not interpreted as enabling normal XDH turnover.
  target_ids:
  - CofactorMech:mo-molybdopterin
  evidence_ids:
  - s26
  - s32
  - s33
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: A structural association edge is adequate because deposited scaffold identity
    corroborates the abstract. This differs from merely inferring an unknown ligand
    set from a destructive pterin assay.
  target_ids:
  - CofactorMech:mo-molybdopterin
  evidence_ids:
  - s26
  - s32
  - s33
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:mo-molybdopterin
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
    history in data/cofactors/mo-molybdopterin.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.
  selection: 'Explicit single-record selection from the twenty-three-record pigment,
    redox-form, prosthetic-group and chemical-model tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:mo-molybdopterin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and official remediated RCSB2W3R/DYI entries were inspected. Full
  original primary Results were unavailable. A failed unrelated PMC request in the
  retained response is not counted as full-text access.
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
