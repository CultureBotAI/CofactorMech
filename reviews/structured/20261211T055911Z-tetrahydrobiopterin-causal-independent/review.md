# Independent review of tetrahydrobiopterin graph additions at 758eadb

- Review: 20261211T055911Z-tetrahydrobiopterin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:50:05Z
- Finished UTC: 2026-12-11T05:59:11Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/tetrahydrobiopterin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 758eadb77c40cb92d45affc0a38975ecdfade3a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:tetrahydrobiopterin | data/cofactors/tetrahydrobiopterin.yaml # /causal_graphs | maintained | tetrahydrobiopterin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:tetrahydrobiopterin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 548.29 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:tetrahydrobiopterin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:tetrahydrobiopterin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:tetrahydrobiopterin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:tetrahydrobiopterin | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:tetrahydrobiopterin.

Live CHEBI:59560 is sapropterin, specifically the 6R L-erythro tetrahydrobiopterin reference with the corresponding side-chain stereochemistry. It is not generic ring-stereounspecified BH4, a delivery salt or D-threo DH4.

### Edge pterin-binding

graph: supported. Targets: CofactorMech:tetrahydrobiopterin.

The primary abstract directly reports binding of 6R-BH4 and L-arginine to recombinant dimeric B. subtilis NOS. BINDS does not imply that bacterial BH4 biosynthesis or an exclusive physiological pterin was demonstrated.

### Edge no-forming-reaction

graph: supported. Targets: CofactorMech:tetrahydrobiopterin.

Single-turnover experiments follow N-hydroxy-L-arginine conversion through a ferrous oxygenated species to a ferric NO complex and NO dissociation in the pterin-supported preparation. CATALYZES captures that product endpoint without asserting BH4 alone suffices.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:tetrahydrobiopterin.

The bacterial NOS experiment is distinct from multiple-turnover assays supplied with a mammalian reductase domain. The graph does not infer a native bacterial mammalian-like reductase partner, natural BH4 availability or universally exclusive cofactor usage.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:tetrahydrobiopterin.

The two binding/function edges provide the supported conditional endpoint. The kinetic electron-donation interpretation is not promoted into an extra directly observed electron-transfer edge.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:tetrahydrobiopterin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/tetrahydrobiopterin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/tetrahydrobiopterin/2026-12-11T054821Z-codex-causal-curator-92cd8f.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:59560; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json; results entry for tetrahydrobiopterin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid11856757 | https://pubmed.ncbi.nlm.nih.gov/11856757/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Purified recombinant Bacillus subtilis NOS binds L-arginine and 6R-BH4. Single-turnover N-hydroxy-L-arginine conversion yields NO; multiple-turnover assays with an added mammalian reductase are a distinct experiment. |
| native-gate | .temp/causal-expansion-20261211/check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and live ChEBI stereochemical identity were inspected. Full transient traces, mammalian-partner dependence and physiological pterin availability were not independently reassessed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending local receipts matched at the scientific pin; the subsequently completed PMID 21871890 receipt verifies the original object hash and durable local registration. The pinned manifest correctly reports its workflow as in progress and contains no invented registration hash. All 14 now have verified durable local receipts with Drive publication pending, not successful sharing. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T055911Z-tetrahydrobiopterin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of tetrahydrobiopterin graph additions at 758eadb
started_at: '2026-12-11T05:50:05Z'
finished_at: '2026-12-11T05:59:11Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them, including a recommendation to name the separate FMN-threonine peptide-residue
    identifier; the curator made that clarification. The reviewer made no record edits.
    Final immutable record bytes, primary evidence, identities, graph scope and history
    were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 758eadb77c40cb92d45affc0a38975ecdfade3a1
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-12.yaml
    sha256: e5c710f96e3e7a60ccedee3e771194ab6d4e1033c1d2de126ce077dd81968fb9
    role: context
  - path: data/cofactors/tetrahydrobiopterin.yaml
    sha256: 145ef564e72c96d3f1c9c4aed18ab45cbbc8de4797383a508306f233a1a4ec91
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
  - path: history/records/tetrahydrobiopterin/2026-12-11T054821Z-codex-causal-curator-92cd8f.yaml
    sha256: f30780259f95cce1530f5dc39a7166d7183b7a03f8d64d97219198f6717e1e20
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:tetrahydrobiopterin
  path: data/cofactors/tetrahydrobiopterin.yaml
  label: tetrahydrobiopterin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydrobiopterin.yaml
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
  - CofactorMech:tetrahydrobiopterin
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 548.29 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:tetrahydrobiopterin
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
  - CofactorMech:tetrahydrobiopterin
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
  - CofactorMech:tetrahydrobiopterin
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-12/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/tetrahydrobiopterin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 145ef564e72c96d3f1c9c4aed18ab45cbbc8de4797383a508306f233a1a4ec91
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/tetrahydrobiopterin/2026-12-11T054821Z-codex-causal-curator-92cd8f.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: f30780259f95cce1530f5dc39a7166d7183b7a03f8d64d97219198f6717e1e20
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:59560
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json
  locator: results entry for tetrahydrobiopterin
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: a0e4846c00ce0e14c590957c1aa811432a88ad85e6c9b583cc8aaad0796befa5
- evidence_id: pmid11856757
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11856757/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Purified recombinant Bacillus subtilis NOS binds L-arginine and 6R-BH4.
    Single-turnover N-hydroxy-L-arginine conversion yields NO; multiple-turnover assays
    with an added mammalian reductase are a distinct experiment.
  snapshot_sha256: b6c7e4991915cc908ba6b9990343f30803fdda9596c38a3b6824eada417e65c0
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 5ee141be86ae42e86494a3a51b5b3047861a620e25d1b444b02786232a586ae8
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: Live CHEBI:59560 is sapropterin, specifically the 6R L-erythro tetrahydrobiopterin
    reference with the corresponding side-chain stereochemistry. It is not generic
    ring-stereounspecified BH4, a delivery salt or D-threo DH4.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - chemical
  - record
- assessment_id: pterin-binding
  area: graph
  topic: Edge pterin-binding
  outcome: supported
  summary: The primary abstract directly reports binding of 6R-BH4 and L-arginine
    to recombinant dimeric B. subtilis NOS. BINDS does not imply that bacterial BH4
    biosynthesis or an exclusive physiological pterin was demonstrated.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - pmid11856757
  - record
- assessment_id: no-forming-reaction
  area: graph
  topic: Edge no-forming-reaction
  outcome: supported
  summary: Single-turnover experiments follow N-hydroxy-L-arginine conversion through
    a ferrous oxygenated species to a ferric NO complex and NO dissociation in the
    pterin-supported preparation. CATALYZES captures that product endpoint without
    asserting BH4 alone suffices.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - pmid11856757
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The bacterial NOS experiment is distinct from multiple-turnover assays
    supplied with a mammalian reductase domain. The graph does not infer a native
    bacterial mammalian-like reductase partner, natural BH4 availability or universally
    exclusive cofactor usage.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - pmid11856757
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two binding/function edges provide the supported conditional endpoint.
    The kinetic electron-donation interpretation is not promoted into an extra directly
    observed electron-transfer edge.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - pmid11856757
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:tetrahydrobiopterin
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
    history in data/cofactors/tetrahydrobiopterin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:tetrahydrobiopterin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and live ChEBI stereochemical identity were inspected. Full transient
  traces, mammalian-partner dependence and physiological pterin availability were
  not independently reassessed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending
  local receipts matched at the scientific pin; the subsequently completed PMID 21871890
  receipt verifies the original object hash and durable local registration. The pinned
  manifest correctly reports its workflow as in progress and contains no invented
  registration hash. All 14 now have verified durable local receipts with Drive publication
  pending, not successful sharing. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
