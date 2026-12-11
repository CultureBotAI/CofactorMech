# Independent review of mo-se-mcd graph additions at f0b46c7

- Review: 20261211T071431Z-mo-se-mcd-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:00:00Z
- Finished UTC: 2026-12-11T07:14:31Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/mo-se-mcd.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.

Selection: Explicit single-record selection from the ten-record molybdenum, tungsten, heme and nickel-iron cluster tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0b46c77693bbe9f642ece2329e4f070e54c6119.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mo-se-mcd | data/cofactors/mo-se-mcd.yaml # /causal_graphs | maintained | mo-se-mcd causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mo-se-mcd | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 822.99 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mo-se-mcd | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mo-se-mcd | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:mo-se-mcd | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mo-se-mcd | All ten input sets match the immutable pin. Ten graphs and twelve edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:mo-se-mcd.

Official CHEBI:73094 identifies the Mo-Se MCD reference scaffold. Terminal selenium is distinct from selenocysteine and sulfido Moco; protein-bound oxo/hydroxo/Se ligation is supported without assigning every proton or the exact reference charge to the enzyme site.

### Edge ndh-selenido-cofactor-binding

graph: supported. Targets: CofactorMech:mo-se-mcd.

Primary Results/Figures 1-2 use anomalous scattering at the Se edge to identify terminal Se directly coordinated to Mo at an MCD-containing site, with approximately 80% Se occupancy. The structural association is direct evidence; the graph does not claim every site is chemically homogeneous.

### Edge ndh-nicotinate-dependent-activity

graph: supported. Targets: CofactorMech:mo-se-mcd.

Primary Methods measure anoxic nicotinate-dependent NADP+ reduction at 340 nm and retain active 11-20 U/mg enzyme preparations for crystallization. This supports the separate catalytic endpoint without treating crystal geometry as turnover measurement.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:mo-se-mcd.

E. barkeri purified NDH is the named system. The computational selenium advantage and proposed hydride-transfer path remain interpretations outside the graph, distinct from structural and solution measurements.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:mo-se-mcd.

Two edges separate bound cofactor identity from the measured protein-dependent endpoint. No material mechanistic link is missing for this scope; an elementary transfer sequence is not asserted.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:mo-se-mcd.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/mo-se-mcd.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/mo-se-mcd/2026-12-11T065605Z-codex-causal-curator-bc70e2.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:73094; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json; results entry for mo-se-mcd | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-19549881 | https://pubmed.ncbi.nlm.nih.gov/19549881/; Primary metadata and complete abstract inspected; full article access not implied | supports | Primary abstract reports a terminal selenium ligand directly coordinated to molybdenum in E. barkeri nicotinate dehydrogenase; full rendered primary text supplies structural and assay detail. |
| mose-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC2708692/; Rendered primary Results, Figures 1-2, Activity Measurement and Crystallographic Methods | supports | Anomalous scattering identifies terminal Se at the Mo-MCD site; anoxic nicotinate/NADP+ assays monitor NADPH and active crystallization preparations. The computed hydride-transfer advantage is separate from measured activity. |
| native-gate | .temp/causal-expansion-20261211/check-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and relevant complete rendered primary Results, Figures 1-2 and Methods inspected, together with official ChEBI identity. No original diffraction or raw kinetics reanalysis is claimed.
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
review_id: 20261211T071431Z-mo-se-mcd-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of mo-se-mcd graph additions at f0b46c7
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
  - path: data/cofactors/mo-se-mcd.yaml
    sha256: e405ae48dd0a35e6ba01a725044537101d5aa376a9c44e5de1cbbda2040d9546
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
  - path: history/records/mo-se-mcd/2026-12-11T065605Z-codex-causal-curator-bc70e2.yaml
    sha256: f1241601b1eaf8d4e3a0736756c57ac33756a6873812af9f604ac65b7af1065c
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:mo-se-mcd
  path: data/cofactors/mo-se-mcd.yaml
  label: mo-se-mcd causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-se-mcd.yaml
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
  - CofactorMech:mo-se-mcd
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
  - CofactorMech:mo-se-mcd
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
  - CofactorMech:mo-se-mcd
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
  - CofactorMech:mo-se-mcd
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
  - CofactorMech:mo-se-mcd
  summary: All ten input sets match the immutable pin. Ten graphs and twelve edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/mo-se-mcd.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: e405ae48dd0a35e6ba01a725044537101d5aa376a9c44e5de1cbbda2040d9546
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/mo-se-mcd/2026-12-11T065605Z-codex-causal-curator-bc70e2.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: f1241601b1eaf8d4e3a0736756c57ac33756a6873812af9f604ac65b7af1065c
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:73094
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json
  locator: results entry for mo-se-mcd
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: e5ce7f34703a8cff36187b94259b3b6ae45759b639701d92640bdbe70fb01709
- evidence_id: pmid-19549881
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19549881/
  locator: Primary metadata and complete abstract inspected; full article access not
    implied
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Primary abstract reports a terminal selenium ligand directly coordinated
    to molybdenum in E. barkeri nicotinate dehydrogenase; full rendered primary text
    supplies structural and assay detail.
  snapshot_sha256: de0f56f6ac77215f70b09af7fb9d227db15e674d2c603b86c923eeccdc514823
- evidence_id: mose-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2708692/
  locator: Rendered primary Results, Figures 1-2, Activity Measurement and Crystallographic
    Methods
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Anomalous scattering identifies terminal Se at the Mo-MCD site; anoxic
    nicotinate/NADP+ assays monitor NADPH and active crystallization preparations.
    The computed hydride-transfer advantage is separate from measured activity.
  snapshot_sha256: aede5a2e2d2e252a17405fb679295be9fa66fe547116345d22696736f654a4a2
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
  summary: Official CHEBI:73094 identifies the Mo-Se MCD reference scaffold. Terminal
    selenium is distinct from selenocysteine and sulfido Moco; protein-bound oxo/hydroxo/Se
    ligation is supported without assigning every proton or the exact reference charge
    to the enzyme site.
  target_ids:
  - CofactorMech:mo-se-mcd
  evidence_ids:
  - chemical
  - record
- assessment_id: ndh-selenido-cofactor-binding
  area: graph
  topic: Edge ndh-selenido-cofactor-binding
  outcome: supported
  summary: Primary Results/Figures 1-2 use anomalous scattering at the Se edge to
    identify terminal Se directly coordinated to Mo at an MCD-containing site, with
    approximately 80% Se occupancy. The structural association is direct evidence;
    the graph does not claim every site is chemically homogeneous.
  target_ids:
  - CofactorMech:mo-se-mcd
  evidence_ids:
  - pmid-19549881
  - mose-text
  - record
- assessment_id: ndh-nicotinate-dependent-activity
  area: graph
  topic: Edge ndh-nicotinate-dependent-activity
  outcome: supported
  summary: Primary Methods measure anoxic nicotinate-dependent NADP+ reduction at
    340 nm and retain active 11-20 U/mg enzyme preparations for crystallization. This
    supports the separate catalytic endpoint without treating crystal geometry as
    turnover measurement.
  target_ids:
  - CofactorMech:mo-se-mcd
  evidence_ids:
  - mose-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: E. barkeri purified NDH is the named system. The computational selenium
    advantage and proposed hydride-transfer path remain interpretations outside the
    graph, distinct from structural and solution measurements.
  target_ids:
  - CofactorMech:mo-se-mcd
  evidence_ids:
  - pmid-19549881
  - mose-text
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Two edges separate bound cofactor identity from the measured protein-dependent
    endpoint. No material mechanistic link is missing for this scope; an elementary
    transfer sequence is not asserted.
  target_ids:
  - CofactorMech:mo-se-mcd
  evidence_ids:
  - pmid-19549881
  - mose-text
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:mo-se-mcd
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
    history in data/cofactors/mo-se-mcd.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.
  selection: 'Explicit single-record selection from the ten-record molybdenum, tungsten,
    heme and nickel-iron cluster tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:mo-se-mcd
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and relevant complete rendered primary Results, Figures 1-2 and
  Methods inspected, together with official ChEBI identity. No original diffraction
  or raw kinetics reanalysis is claimed.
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
