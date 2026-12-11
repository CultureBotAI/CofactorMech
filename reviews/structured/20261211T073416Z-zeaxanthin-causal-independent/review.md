# Independent review of zeaxanthin graph additions at 79fca4a

- Review: 20261211T073416Z-zeaxanthin-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/zeaxanthin.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.

Selection: Explicit single-record selection from the twenty-three-record pigment, redox-form, prosthetic-group and chemical-model tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79fca4a08d9098bab4081a0bff8abffb93772d52.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:zeaxanthin | data/cofactors/zeaxanthin.yaml # /causal_graphs | maintained | zeaxanthin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:zeaxanthin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 744.21 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:zeaxanthin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:zeaxanthin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:zeaxanthin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:zeaxanthin | All twenty-three input sets match the immutable pin. Twenty-three graphs and twenty-four edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:zeaxanthin.

CHEBI:27547 is the zeaxanthin reference, distinct from keto-carotenoids echinenone and hydroxyechinenone. The assay identification does not resolve every stereochemical feature.

### Edge ocp-zeaxanthin-association

graph: supported. Targets: CofactorMech:zeaxanthin.

The primary indexed Methods/Results identify Synechocystis PCC6803 altered-carotenoid OCP containing mostly zeaxanthin, with minor carotenoids and a tentative echinenone trace. Chromatographic identification supports association; separate light-response measurements show that this preparation lacks normal photoactivation, so association is not equated with quenching activity.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:zeaxanthin.

The source is a carotenoid-altered strain, not the normal keto-carotenoid OCP population. Enrichment and mixed-carotenoid limits are material and explicitly retained.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:zeaxanthin.

Association is supported. An activation or photoprotection edge would contradict this selected preparation and is correctly absent.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:zeaxanthin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/zeaxanthin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/zeaxanthin/2026-12-11T071811Z-codex-causal-curator-a69dbd.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:27547; Official ChEBI identity and structure inspected during independent preflight; preserved pinned source projection compared | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json; results entry for zeaxanthin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s2 | https://pubmed.ncbi.nlm.nih.gov/19366615/; Primary-study metadata and abstract | supports | Primary-study metadata and abstract Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s12 | https://www.sciencedirect.com/science/article/pii/S0005272809000206; Indexed primary publisher Methods/Results, OCP carotenoid mixture and organism; not original HTML. | supports | Indexed primary publisher Methods/Results, OCP carotenoid mixture and organism; not original HTML. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s13 | https://www.ebi.ac.uk/chebi/CHEBI:36144; Official heme/pigment reference identities independently inspected; exact provider response. | supports | Official heme/pigment reference identities independently inspected; exact provider response. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and primary publisher indexed Methods2.1/2.5, Results3.4 and Figure7 context were inspected. Successful indexed text is distinguished from failed direct full-page access; no original full HTML/PDF is claimed.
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
review_id: 20261211T073416Z-zeaxanthin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of zeaxanthin graph additions at 79fca4a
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
  - path: data/cofactors/zeaxanthin.yaml
    sha256: 095a7561d3603539d4334bc4646354fa04f46840a134d2f2f90bba2709073331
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
  - path: history/records/zeaxanthin/2026-12-11T071811Z-codex-causal-curator-a69dbd.yaml
    sha256: 9759b5b76025d71bc13b2a094ffa5610401c910017f1ffc1b0547ea83ddd5979
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:zeaxanthin
  path: data/cofactors/zeaxanthin.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/zeaxanthin.yaml
    role: maintained scientific record
  selector: /causal_graphs
  label: zeaxanthin causal-graph additions
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:zeaxanthin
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
  - CofactorMech:zeaxanthin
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
  - CofactorMech:zeaxanthin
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
  - CofactorMech:zeaxanthin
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
  - CofactorMech:zeaxanthin
  summary: All twenty-three input sets match the immutable pin. Twenty-three graphs
    and twenty-four edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/zeaxanthin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 095a7561d3603539d4334bc4646354fa04f46840a134d2f2f90bba2709073331
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/zeaxanthin/2026-12-11T071811Z-codex-causal-curator-a69dbd.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 9759b5b76025d71bc13b2a094ffa5610401c910017f1ffc1b0547ea83ddd5979
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:27547
  locator: Official ChEBI identity and structure inspected during independent preflight;
    preserved pinned source projection compared
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json
  locator: results entry for zeaxanthin
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5f5d858fb7e20127949239e2b216e5e230414a68264b9d5ce6f2fad24eccd72e
- evidence_id: s2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19366615/
  locator: Primary-study metadata and abstract
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary-study metadata and abstract Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: 259cec8fe42efa1837236a920096dc7d5a03176e06a49325cbcb63054e05396d
- evidence_id: s12
  kind: primary_source
  reference: https://www.sciencedirect.com/science/article/pii/S0005272809000206
  locator: Indexed primary publisher Methods/Results, OCP carotenoid mixture and organism;
    not original HTML.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Indexed primary publisher Methods/Results, OCP carotenoid mixture and organism;
    not original HTML. Original response access scope was independently checked; exact
    source hash and durable local receipt verified. Drive publication remains pending.
  snapshot_sha256: 193591d5d937c7baad46dee6d548a38a136d5bb2ccaa84b5bb55ec5264a57240
- evidence_id: s13
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:36144
  locator: Official heme/pigment reference identities independently inspected; exact
    provider response.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Official heme/pigment reference identities independently inspected; exact
    provider response. Original response access scope was independently checked; exact
    source hash and durable local receipt verified. Drive publication remains pending.
  snapshot_sha256: 6725656272831443a025819e8d60f66a161396b1cbafb85ea4961408b66d83a9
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
  summary: CHEBI:27547 is the zeaxanthin reference, distinct from keto-carotenoids
    echinenone and hydroxyechinenone. The assay identification does not resolve every
    stereochemical feature.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - chemical
  - record
  - s13
- assessment_id: ocp-zeaxanthin-association
  area: graph
  topic: Edge ocp-zeaxanthin-association
  outcome: supported
  summary: The primary indexed Methods/Results identify Synechocystis PCC6803 altered-carotenoid
    OCP containing mostly zeaxanthin, with minor carotenoids and a tentative echinenone
    trace. Chromatographic identification supports association; separate light-response
    measurements show that this preparation lacks normal photoactivation, so association
    is not equated with quenching activity.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - s2
  - s12
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The source is a carotenoid-altered strain, not the normal keto-carotenoid
    OCP population. Enrichment and mixed-carotenoid limits are material and explicitly
    retained.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - s2
  - s12
  - s13
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Association is supported. An activation or photoprotection edge would contradict
    this selected preparation and is correctly absent.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - s2
  - s12
  - s13
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:zeaxanthin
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
    history in data/cofactors/zeaxanthin.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.
  selection: 'Explicit single-record selection from the twenty-three-record pigment,
    redox-form, prosthetic-group and chemical-model tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:zeaxanthin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and primary publisher indexed Methods2.1/2.5, Results3.4 and Figure7
  context were inspected. Successful indexed text is distinguished from failed direct
  full-page access; no original full HTML/PDF is claimed.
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
