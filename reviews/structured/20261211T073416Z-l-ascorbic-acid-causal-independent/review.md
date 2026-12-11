# Independent review of l-ascorbic-acid graph additions at 79fca4a

- Review: 20261211T073416Z-l-ascorbic-acid-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/l-ascorbic-acid.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.

Selection: Explicit single-record selection from the twenty-three-record pigment, redox-form, prosthetic-group and chemical-model tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79fca4a08d9098bab4081a0bff8abffb93772d52.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:l-ascorbic-acid | data/cofactors/l-ascorbic-acid.yaml # /causal_graphs | maintained | l-ascorbic-acid causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:l-ascorbic-acid | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 744.21 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:l-ascorbic-acid | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:l-ascorbic-acid | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:l-ascorbic-acid | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:l-ascorbic-acid | All twenty-three input sets match the immutable pin. Twenty-three graphs and twenty-four edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:l-ascorbic-acid.

The Materials explicitly name L-ascorbic acid, matching CHEBI:29073. At pH 5 the reagent is an acid/base pool; the graph does not claim neutral acid is the exclusive reacting state.

### Edge supports-reductant-peroxidase

graph: supported. Targets: CofactorMech:l-ascorbic-acid.

Primary Figure2/Table2 and Results report ascorbate-dependent saturation kinetics and corrected oxidation progress curves in peroxide-containing assays. This supports ascorbate as a consumed reductant in the off-pathway LPMO peroxidase reaction, not permanent binding or productive polysaccharide cleavage.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:l-ascorbic-acid.

The selected purified enzymes are NcAA9C from N. crassa, ScAA10C from S. coelicolor and SmAA10A from S. marcescens. Previous-study TrAA9A values are not represented as new experiments. H2O2, no polysaccharide substrate and possible inactivation are explicit.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:l-ascorbic-acid.

One conditional ENABLES edge adequately describes measured reductant turnover. A copper radical pathway or an exact final oxidation-product structure is not necessary and is not inferred.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:l-ascorbic-acid.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/l-ascorbic-acid.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/l-ascorbic-acid/2026-12-11T071924Z-codex-causal-curator-a912e7.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:29073; Official ChEBI identity and structure inspected during independent preflight; preserved pinned source projection compared | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json; results entry for l-ascorbic-acid | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s25 | https://pubmed.ncbi.nlm.nih.gov/37507015/; Primary-study metadata and abstract | supports | Primary-study metadata and abstract Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s31 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10458328/; Selected 2023 primary reductant-peroxidase kinetics, Fig2/Table2 and Methods. The additional 2017 paper is background only. | supports | Selected 2023 primary reductant-peroxidase kinetics, Fig2/Table2 and Methods. The additional 2017 paper is background only. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| s33 | https://www.ebi.ac.uk/chebi/CHEBI:71306; Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI; unresolved formal-charge precision retained. | supports | Official ascorbic-acid and dioxohydroxomolybdopterin identities plus ligandDYI; unresolved formal-charge precision retained. Original response access scope was independently checked; exact source hash and durable local receipt verified. Drive publication remains pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-16.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary metadata and retained rendered primary text were inspected, including the named Methods and Results; this is not a claim to have inspected the original PDF, raw spectra or all supplementary material. The additional 2017 source in the response is background only.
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
review_id: 20261211T073416Z-l-ascorbic-acid-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of l-ascorbic-acid graph additions at 79fca4a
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
  - path: data/cofactors/l-ascorbic-acid.yaml
    sha256: 6a4a46ef70c7620f9cec3122212f90c902d93e4a636fdb96cb1d58bb8a6f15ed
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
  - path: history/records/l-ascorbic-acid/2026-12-11T071924Z-codex-causal-curator-a912e7.yaml
    sha256: 40dbd5b4612f48b4939cacf11f908b29c9da6c0731d81e27690d99a7d99953a3
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:l-ascorbic-acid
  path: data/cofactors/l-ascorbic-acid.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/l-ascorbic-acid.yaml
    role: maintained scientific record
  selector: /causal_graphs
  label: l-ascorbic-acid causal-graph additions
  record_class: CofactorRecord
checks:
- check_id: native
  name: Native lint, schema, corpus, history, source and tests
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:l-ascorbic-acid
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
  - CofactorMech:l-ascorbic-acid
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
  - CofactorMech:l-ascorbic-acid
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
  - CofactorMech:l-ascorbic-acid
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
  - CofactorMech:l-ascorbic-acid
  summary: All twenty-three input sets match the immutable pin. Twenty-three graphs
    and twenty-four edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/data/cofactors/l-ascorbic-acid.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 6a4a46ef70c7620f9cec3122212f90c902d93e4a636fdb96cb1d58bb8a6f15ed
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/79fca4a08d9098bab4081a0bff8abffb93772d52/history/records/l-ascorbic-acid/2026-12-11T071924Z-codex-causal-curator-a912e7.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 40dbd5b4612f48b4939cacf11f908b29c9da6c0731d81e27690d99a7d99953a3
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:29073
  locator: Official ChEBI identity and structure inspected during independent preflight;
    preserved pinned source projection compared
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-16/pin-and-history.json
  locator: results entry for l-ascorbic-acid
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5f5d858fb7e20127949239e2b216e5e230414a68264b9d5ce6f2fad24eccd72e
- evidence_id: s25
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/37507015/
  locator: Primary-study metadata and abstract
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Primary-study metadata and abstract Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: a347b83cbb05bfb494b0441190f59cfaca479717402550793ee2fbb7efa6da5b
- evidence_id: s31
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10458328/
  locator: Selected 2023 primary reductant-peroxidase kinetics, Fig2/Table2 and Methods.
    The additional 2017 paper is background only.
  accessed_at: '2026-12-11T07:34:16Z'
  support: supports
  summary: Selected 2023 primary reductant-peroxidase kinetics, Fig2/Table2 and Methods.
    The additional 2017 paper is background only. Original response access scope was
    independently checked; exact source hash and durable local receipt verified. Drive
    publication remains pending.
  snapshot_sha256: 8accc313c346f6173f61a6cef6f9d0e83e9c19ea35d6c638e9fa59eca98f9993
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
  summary: The Materials explicitly name L-ascorbic acid, matching CHEBI:29073. At
    pH 5 the reagent is an acid/base pool; the graph does not claim neutral acid is
    the exclusive reacting state.
  target_ids:
  - CofactorMech:l-ascorbic-acid
  evidence_ids:
  - chemical
  - record
  - s33
- assessment_id: supports-reductant-peroxidase
  area: graph
  topic: Edge supports-reductant-peroxidase
  outcome: supported
  summary: Primary Figure2/Table2 and Results report ascorbate-dependent saturation
    kinetics and corrected oxidation progress curves in peroxide-containing assays.
    This supports ascorbate as a consumed reductant in the off-pathway LPMO peroxidase
    reaction, not permanent binding or productive polysaccharide cleavage.
  target_ids:
  - CofactorMech:l-ascorbic-acid
  evidence_ids:
  - s25
  - s31
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The selected purified enzymes are NcAA9C from N. crassa, ScAA10C from S.
    coelicolor and SmAA10A from S. marcescens. Previous-study TrAA9A values are not
    represented as new experiments. H2O2, no polysaccharide substrate and possible
    inactivation are explicit.
  target_ids:
  - CofactorMech:l-ascorbic-acid
  evidence_ids:
  - s25
  - s31
  - s33
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One conditional ENABLES edge adequately describes measured reductant turnover.
    A copper radical pathway or an exact final oxidation-product structure is not
    necessary and is not inferred.
  target_ids:
  - CofactorMech:l-ascorbic-acid
  evidence_ids:
  - s25
  - s31
  - s33
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:l-ascorbic-acid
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
    history in data/cofactors/l-ascorbic-acid.yaml at exact revision 79fca4a08d9098bab4081a0bff8abffb93772d52.
  selection: 'Explicit single-record selection from the twenty-three-record pigment,
    redox-form, prosthetic-group and chemical-model tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:l-ascorbic-acid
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
  raw spectra or all supplementary material. The additional 2017 source in the response
  is background only.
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
