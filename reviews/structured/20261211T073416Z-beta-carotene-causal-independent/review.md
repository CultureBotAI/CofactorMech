# Independent review of beta-carotene graph additions at 79fca4a

- Review: 20261211T073416Z-beta-carotene-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/beta-carotene.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.

Selection: Explicit single-record selection from the twenty-three-record pigment, redox-form, prosthetic-group and chemical-model tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79fca4a08d9098bab4081a0bff8abffb93772d52.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:beta-carotene | data/cofactors/beta-carotene.yaml # /causal_graphs | maintained | beta-carotene causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:beta-carotene | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 744.21 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:beta-carotene | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:beta-carotene | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:beta-carotene | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:beta-carotene | All twenty-three input sets match the immutable pin. Twenty-three graphs and twenty-four edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:beta-carotene.

The neutral beta-carotene reference is distinct from oxygenated carotenoids. The assigned pigment is scoped to a protein-associated reference scaffold; the paper does not independently resolve every local geometric isomer.

### Edge psii-beta-carotene-association

graph: supported. Targets: CofactorMech:beta-carotene.

The monomeric T. elongatus PSII crystal model assigns eleven beta-carotene positions. The authors describe discontinuous density, ionone-ring anchors, comparison with dimeric PSII and best-resolved Car D2. Crystal absorption corroborates carotenoid content. This supports bounded complex association without pretending every site is atomically complete.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:beta-carotene.

Purified monomeric T. elongatus PSII at 3.6 A is the selected preparation, and redissolved-crystal spectra are complementary to crystallography.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:beta-carotene.

Association is the declared endpoint. Energy transfer or photoprotection would require additional evidence and is correctly excluded.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:beta-carotene.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/beta-carotene.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/beta-carotene/2026-12-11T071747Z-codex-causal-curator-afc1a5.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:17579; Official ChEBI identity and structure inspected during independent preflight; preserved pinned source projection compared | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json; results entry for beta-carotene | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s1 | https://pubmed.ncbi.nlm.nih.gov/20558739/; Primary-study metadata and abstract | supports | Primary-study metadata and abstract Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s11 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2924040/; Primary PSII Results/Methods including beta-carotene density and spectroscopic limitations. | supports | Primary PSII Results/Methods including beta-carotene density and spectroscopic limitations. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s13 | https://www.ebi.ac.uk/chebi/CHEBI:36144; Official heme/pigment reference identities independently inspected; exact provider response. | supports | Official heme/pigment reference identities independently inspected; exact provider response. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary metadata and retained rendered primary text were inspected, including the named Methods and Results; this is not a claim to have inspected the original PDF, raw spectra or all supplementary material.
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
review_id: 20261211T073416Z-beta-carotene-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of beta-carotene graph additions at 79fca4a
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
  - path: data/cofactors/beta-carotene.yaml
    sha256: c8eba861fd7ba407b3e03746069b2732121c44cf41cc5f0da00dbd81b17e1e7f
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
  - path: history/records/beta-carotene/2026-12-11T071747Z-codex-causal-curator-afc1a5.yaml
    sha256: 0ed679bbe84939e5e94b9df738377ba7faf1e6713106f883a17db33fc754b602
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:beta-carotene
  path: data/cofactors/beta-carotene.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/beta-carotene.yaml
    role: maintained scientific record
  selector: /causal_graphs
  label: beta-carotene causal-graph additions
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:beta-carotene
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
  - CofactorMech:beta-carotene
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
  - CofactorMech:beta-carotene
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
  - CofactorMech:beta-carotene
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
  - CofactorMech:beta-carotene
  summary: All twenty-three input sets match the immutable pin. Twenty-three graphs
    and twenty-four edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/beta-carotene.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: c8eba861fd7ba407b3e03746069b2732121c44cf41cc5f0da00dbd81b17e1e7f
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/beta-carotene/2026-12-11T071747Z-codex-causal-curator-afc1a5.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 0ed679bbe84939e5e94b9df738377ba7faf1e6713106f883a17db33fc754b602
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:17579
  locator: Official ChEBI identity and structure inspected during independent preflight;
    preserved pinned source projection compared
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json
  locator: results entry for beta-carotene
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5f5d858fb7e20127949239e2b216e5e230414a68264b9d5ce6f2fad24eccd72e
- evidence_id: s1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20558739/
  locator: Primary-study metadata and abstract
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary-study metadata and abstract Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: aa8689681b85556d83d20ce003ef4be07c28f06b8c45c6ac6945fef051f6bc35
- evidence_id: s11
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2924040/
  locator: Primary PSII Results/Methods including beta-carotene density and spectroscopic
    limitations.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary PSII Results/Methods including beta-carotene density and spectroscopic
    limitations. Original response access scope was independently checked; exact source
    hash and durable local receipt verified. Drive publication remains pending.
  snapshot_sha256: 834e6fcc7c083928e1a633802718d01320446b68d1a6f9b298229652d0edb92c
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
  summary: The neutral beta-carotene reference is distinct from oxygenated carotenoids.
    The assigned pigment is scoped to a protein-associated reference scaffold; the
    paper does not independently resolve every local geometric isomer.
  target_ids:
  - CofactorMech:beta-carotene
  evidence_ids:
  - chemical
  - record
  - s13
- assessment_id: psii-beta-carotene-association
  area: graph
  topic: Edge psii-beta-carotene-association
  outcome: supported
  summary: The monomeric T. elongatus PSII crystal model assigns eleven beta-carotene
    positions. The authors describe discontinuous density, ionone-ring anchors, comparison
    with dimeric PSII and best-resolved Car D2. Crystal absorption corroborates carotenoid
    content. This supports bounded complex association without pretending every site
    is atomically complete.
  target_ids:
  - CofactorMech:beta-carotene
  evidence_ids:
  - s1
  - s11
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: Purified monomeric T. elongatus PSII at 3.6 A is the selected preparation,
    and redissolved-crystal spectra are complementary to crystallography.
  target_ids:
  - CofactorMech:beta-carotene
  evidence_ids:
  - s1
  - s11
  - s13
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Association is the declared endpoint. Energy transfer or photoprotection
    would require additional evidence and is correctly excluded.
  target_ids:
  - CofactorMech:beta-carotene
  evidence_ids:
  - s1
  - s11
  - s13
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:beta-carotene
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
    history in data/cofactors/beta-carotene.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.
  selection: 'Explicit single-record selection from the twenty-three-record pigment,
    redox-form, prosthetic-group and chemical-model tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:beta-carotene
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary metadata and retained rendered primary text were inspected, including the
  named Methods and Results; this is not a claim to have inspected the original PDF,
  raw spectra or all supplementary material.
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
