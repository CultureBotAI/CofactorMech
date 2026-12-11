# Independent review of 6-hydroxy-fad graph additions at 1894767

- Review: 20261211T065029Z-6-hydroxy-fad-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T06:27:34Z
- Finished UTC: 2026-12-11T06:50:29Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/6-hydroxy-fad.yaml at exact revision 18947670df7727e0d177784cca9e60157a88fd10.

Selection: Explicit single-record selection from the eight-record redox-cofactor and metal-ion tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 18947670df7727e0d177784cca9e60157a88fd10.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:6-hydroxy-fad | data/cofactors/6-hydroxy-fad.yaml # /causal_graphs | maintained | 6-hydroxy-fad causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:6-hydroxy-fad | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 1387.79 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:6-hydroxy-fad | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:6-hydroxy-fad | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:6-hydroxy-fad | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:6-hydroxy-fad | All eight input sets match the immutable pin. Eight graphs and nine edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:6-hydroxy-fad.

CHEBI:40260 denotes FAD hydroxylated at ring carbon 6. Live official structure inspection distinguishes this stable substitution from transient C4a-hydroxyflavin. The reference acid does not establish every assay protonation state.

### Edge supports-modified-enzyme-turnover

graph: supported. Targets: CofactorMech:6-hydroxy-fad.

DIRECT_EXPERIMENT and conditional ENABLES are supported by the measured activity after replacing native FAD with 6-hydroxy-FAD. The abstract reports 12-15% of native hydroxylation and less than one product per NADPH; the graph correctly retains activity without equating efficiency.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:6-hydroxy-fad.

The named P. fluorescens PHBH preparation requires enzyme, p-hydroxybenzoate, NADPH and oxygen. It is an experimental substitution, not evidence for endogenous 6-hydroxy-FAD use or biosynthesis. Proposed substrate geometry and oxygenated intermediates remain outside the graph.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:6-hydroxy-fad.

One reconstitution-to-activity edge is sufficient for this measured endpoint. An unmeasured elementary oxygen-transfer path would add unsupported detail; no material link is missing within the declared scope.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:6-hydroxy-fad.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/data/cofactors/6-hydroxy-fad.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/history/records/6-hydroxy-fad/2026-12-11T062426Z-codex-causal-curator-f34bcc.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:40260; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-14/pin-and-history.json; results entry for 6-hydroxy-fad | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-3571246 | https://pubmed.ncbi.nlm.nih.gov/3571246/; Primary-study metadata and complete abstract inspected; full article not implied | supports | Primary abstract reports P. fluorescens PHBH reconstituted with 6-hydroxy-FAD, retained hydroxylation and increased nonproductive NADPH oxidation. |
| native-gate | .temp/causal-expansion-20261211/check-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-14.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Scientific source access is limited to the inspected primary abstract and chemical-identity resources. No full-article, raw diffraction or raw spectroscopic reanalysis is claimed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 10 selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Eight metadata abstracts and two rendered primary-text responses are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T065029Z-6-hydroxy-fad-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of 6-hydroxy-fad graph additions at 1894767
started_at: '2026-12-11T06:27:34Z'
finished_at: '2026-12-11T06:50:29Z'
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
  git_revision: 18947670df7727e0d177784cca9e60157a88fd10
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-14.yaml
    sha256: dd1a258ab24e858afe2c6ff8aa25a08304e35b86b0172de825ce4681f1053276
    role: context
  - path: data/cofactors/6-hydroxy-fad.yaml
    sha256: 683c695a1d366d5ed0f89228787b32aab26a20909af14b47f99366a13151eea3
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
  - path: history/records/6-hydroxy-fad/2026-12-11T062426Z-codex-causal-curator-f34bcc.yaml
    sha256: 16bdf52b4036ee2e4b63c7a8715c9859cde2281edf25042af2f5ad5c7336258e
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:6-hydroxy-fad
  path: data/cofactors/6-hydroxy-fad.yaml
  label: 6-hydroxy-fad causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/6-hydroxy-fad.yaml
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
  - CofactorMech:6-hydroxy-fad
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 1387.79 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:6-hydroxy-fad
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
  - CofactorMech:6-hydroxy-fad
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
  - CofactorMech:6-hydroxy-fad
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-14/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:6-hydroxy-fad
  summary: All eight input sets match the immutable pin. Eight graphs and nine edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/data/cofactors/6-hydroxy-fad.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 683c695a1d366d5ed0f89228787b32aab26a20909af14b47f99366a13151eea3
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/18947670df7727e0d177784cca9e60157a88fd10/history/records/6-hydroxy-fad/2026-12-11T062426Z-codex-causal-curator-f34bcc.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 16bdf52b4036ee2e4b63c7a8715c9859cde2281edf25042af2f5ad5c7336258e
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:40260
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-14/pin-and-history.json
  locator: results entry for 6-hydroxy-fad
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: d4efd975b8e431d531ec0b7e93de4867989e759f0e0cf7aabc4c48f6e7e51807
- evidence_id: pmid-3571246
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/3571246/
  locator: Primary-study metadata and complete abstract inspected; full article not
    implied
  accessed_at: '2026-12-11T06:50:29Z'
  support: supports
  summary: Primary abstract reports P. fluorescens PHBH reconstituted with 6-hydroxy-FAD,
    retained hydroxylation and increased nonproductive NADPH oxidation.
  snapshot_sha256: 27af233255933219839434b91dfe9ce62ac109df4d8aa545de06b684a68584e6
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: e2bfa1afd4877c77f627c27593ac5b5548e386593d50b28cb2deb19e2c38be4c
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-14.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:50:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:40260 denotes FAD hydroxylated at ring carbon 6. Live official structure
    inspection distinguishes this stable substitution from transient C4a-hydroxyflavin.
    The reference acid does not establish every assay protonation state.
  target_ids:
  - CofactorMech:6-hydroxy-fad
  evidence_ids:
  - chemical
  - record
- assessment_id: supports-modified-enzyme-turnover
  area: graph
  topic: Edge supports-modified-enzyme-turnover
  outcome: supported
  summary: DIRECT_EXPERIMENT and conditional ENABLES are supported by the measured
    activity after replacing native FAD with 6-hydroxy-FAD. The abstract reports 12-15%
    of native hydroxylation and less than one product per NADPH; the graph correctly
    retains activity without equating efficiency.
  target_ids:
  - CofactorMech:6-hydroxy-fad
  evidence_ids:
  - pmid-3571246
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The named P. fluorescens PHBH preparation requires enzyme, p-hydroxybenzoate,
    NADPH and oxygen. It is an experimental substitution, not evidence for endogenous
    6-hydroxy-FAD use or biosynthesis. Proposed substrate geometry and oxygenated
    intermediates remain outside the graph.
  target_ids:
  - CofactorMech:6-hydroxy-fad
  evidence_ids:
  - pmid-3571246
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One reconstitution-to-activity edge is sufficient for this measured endpoint.
    An unmeasured elementary oxygen-transfer path would add unsupported detail; no
    material link is missing within the declared scope.
  target_ids:
  - CofactorMech:6-hydroxy-fad
  evidence_ids:
  - pmid-3571246
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:6-hydroxy-fad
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
    history in data/cofactors/6-hydroxy-fad.yaml at exact revision 18947670df7727e0d177784cca9e60157a88fd10.
  selection: 'Explicit single-record selection from the eight-record redox-cofactor
    and metal-ion tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:6-hydroxy-fad
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Scientific source access is limited to the inspected primary abstract and chemical-identity
  resources. No full-article, raw diffraction or raw spectroscopic reanalysis is claimed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 10 selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Eight metadata
  abstracts and two rendered primary-text responses are distinguished by access scope.
  No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
