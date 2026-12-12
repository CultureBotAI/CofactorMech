# Independent review of lanthanum graph additions at 6a9a8e1

- Review: 20261211T042906Z-lanthanum-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:19:40Z
- Finished UTC: 2026-12-11T04:29:06Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/lanthanum.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.

Selection: Explicit single-record selection from the six-record quinoprotein assay tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:lanthanum | data/cofactors/lanthanum.yaml # /causal_graphs | maintained | lanthanum causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:lanthanum | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 554.02 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:lanthanum | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:lanthanum | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:lanthanum | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:lanthanum | All six input sets match the immutable pin. Six graphs and eight edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:lanthanum.

CHEBI:49701 identifies La3+, matching the trivalent ion supplied as LaCl3. Its official public API confirms [La+3]; the graph does not equate the ion with the complete chloride salt or measure free-ion activity.

### Edge lanthanide-supported-activity

graph: supported. Targets: CofactorMech:lanthanum.

The ethanol-dependent assay supports the conditional La3+ ENABLES edge for purified PedH. Its measured activity endpoint does not require an unmeasured downstream physiological electron acceptor.

### Article dose inconsistency and qualitative claim boundary

evidence: supported. Targets: CofactorMech:lanthanum.

The original article XML independently confirms the discrepancy seen in the text extraction. The graph truthfully records the uncertainty and asserts no fixed metal or PQQ dose, while the qualitative activity observation remains supported.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:lanthanum.

The graph correctly names Pseudomonas putida KT2440 PedH, its recombinant E. coli BL21(DE3) host and C-terminal His tag, and the PQQ/PMS/DCPIP assay. The dose discrepancy is a genuine inconsistency in the retrieved original article XML, and no dose is assigned by the graph. Homology models and separate growth experiments are not used to assert binding or cellular causation.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:lanthanum.

The represented relations suffice for the declared endpoint under the stated cofactor and preparation conditions. No material missing causal link was identified in this bounded scope; a complete catalytic pathway or universal physiological mechanism is not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:lanthanum.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/lanthanum.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/lanthanum/2026-12-11T041805Z-codex-causal-curator-6d61d9.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/backend/api/public/compound/49701/; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json; results entry for lanthanum | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pedh | https://pmc.ncbi.nlm.nih.gov/articles/PMC5487730/; PMID 28655819; biochemical-characterization Results, Figure 2, enzymatic-activity and metal-dependency Methods | supports | Purified recombinant PedH activity is measured with ethanol, PQQ and a dye-linked acceptor system in the presence of La3+ or Ce3+. |
| pedh-xml | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5487730/fullTextXML; Original JATS; Results, Figure 2 caption and Determination of metal dependency; Figure 3 and Enzymatic activity assays | supports | The original XML retains the conflicting metal doses: 1 µM in Results/Figure 2 and 1 mM in Methods. PQQ concentrations also differ between Figure 3 and Methods; neither dose is asserted by the graphs. |
| native-gate | .temp/causal-expansion-20261211/check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Relevant full-text methods, results and captions were inspected in the retained extraction and independently obtained original Europe PMC XML. Raw measurements and structural model coordinates were not reanalysed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably registered locally; Drive publication was pending in the inspected curator receipts. No full text is included in this review bundle.
- Metal and PQQ dose inconsistencies remain unresolved in the original article XML. This review supports only the qualitative, explicitly conditioned activity claim and does not choose one conflicting dose. The independent XML is durably registered as source:europepmc:PMC5487730-fullTextXML (record SHA256 95ab9b96453165f9d73675e0fbf4e9e5e713d9c1b7961907a8754d7623fba997); registration exit 2 means Drive publication remains pending.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T042906Z-lanthanum-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of lanthanum graph additions at 6a9a8e1
started_at: '2026-12-11T04:19:40Z'
finished_at: '2026-12-11T04:29:06Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author these records or graphs. Final pinned record
    bytes, cited primary evidence, chemical identities and append-only history were
    independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 6a9a8e18c931101d8050e7bd25f7cd0febb4c083
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-07.yaml
    sha256: b65c548211f35d487c66e934baaab06d338487987a15b28d61c4a061ee8a933d
    role: context
  - path: data/cofactors/lanthanum.yaml
    sha256: 03540022be88def67eb2ed389a1fcc85a765ac1147df4460563ff39b879bbfd8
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
  - path: history/records/lanthanum/2026-12-11T041805Z-codex-causal-curator-6d61d9.yaml
    sha256: c1f309e5d3b434472f2cc00bb1106dd0f36dce1c572c1f7d6b84857d6a6bcdbb
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:lanthanum
  path: data/cofactors/lanthanum.yaml
  label: lanthanum causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/lanthanum.yaml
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
  - CofactorMech:lanthanum
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 554.02 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:lanthanum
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
  - CofactorMech:lanthanum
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
  - CofactorMech:lanthanum
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-07/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:lanthanum
  summary: All six input sets match the immutable pin. Six graphs and eight edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/lanthanum.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 03540022be88def67eb2ed389a1fcc85a765ac1147df4460563ff39b879bbfd8
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/lanthanum/2026-12-11T041805Z-codex-causal-curator-6d61d9.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: c1f309e5d3b434472f2cc00bb1106dd0f36dce1c572c1f7d6b84857d6a6bcdbb
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/backend/api/public/compound/49701/
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json
  locator: results entry for lanthanum
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 219b77af81131f7987e6f4cdd45594f33547b9cf17860d3a56353f337c76fdf0
- evidence_id: pedh
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5487730/
  locator: PMID 28655819; biochemical-characterization Results, Figure 2, enzymatic-activity
    and metal-dependency Methods
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Purified recombinant PedH activity is measured with ethanol, PQQ and a
    dye-linked acceptor system in the presence of La3+ or Ce3+.
  snapshot_sha256: bcc7aa05e95acce2de940e84f568073feb1921f8bbc998b75496bf28578cdc80
- evidence_id: pedh-xml
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5487730/fullTextXML
  locator: Original JATS; Results, Figure 2 caption and Determination of metal dependency;
    Figure 3 and Enzymatic activity assays
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: 'The original XML retains the conflicting metal doses: 1 µM in Results/Figure
    2 and 1 mM in Methods. PQQ concentrations also differ between Figure 3 and Methods;
    neither dose is asserted by the graphs.'
  snapshot_sha256: 5fc01f95a2badfdafc46c095b412c6371ea7ea7cb28accd64d9c72b714e62248
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 52b18b56b5a9cc07e98a491f5daf11aa9c178aeb0b91003d9ebb541c61dc6c42
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-07.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:29:06Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:49701 identifies La3+, matching the trivalent ion supplied as LaCl3.
    Its official public API confirms [La+3]; the graph does not equate the ion with
    the complete chloride salt or measure free-ion activity.
  target_ids:
  - CofactorMech:lanthanum
  evidence_ids:
  - chemical
  - record
- assessment_id: lanthanide-supported-activity
  area: graph
  topic: Edge lanthanide-supported-activity
  outcome: supported
  summary: The ethanol-dependent assay supports the conditional La3+ ENABLES edge
    for purified PedH. Its measured activity endpoint does not require an unmeasured
    downstream physiological electron acceptor.
  target_ids:
  - CofactorMech:lanthanum
  evidence_ids:
  - pedh
  - record
- assessment_id: source-dose
  area: evidence
  topic: Article dose inconsistency and qualitative claim boundary
  outcome: supported
  summary: The original article XML independently confirms the discrepancy seen in
    the text extraction. The graph truthfully records the uncertainty and asserts
    no fixed metal or PQQ dose, while the qualitative activity observation remains
    supported.
  target_ids:
  - CofactorMech:lanthanum
  evidence_ids:
  - pedh
  - pedh-xml
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The graph correctly names Pseudomonas putida KT2440 PedH, its recombinant
    E. coli BL21(DE3) host and C-terminal His tag, and the PQQ/PMS/DCPIP assay. The
    dose discrepancy is a genuine inconsistency in the retrieved original article
    XML, and no dose is assigned by the graph. Homology models and separate growth
    experiments are not used to assert binding or cellular causation.
  target_ids:
  - CofactorMech:lanthanum
  evidence_ids:
  - pedh
  - pedh-xml
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The represented relations suffice for the declared endpoint under the stated
    cofactor and preparation conditions. No material missing causal link was identified
    in this bounded scope; a complete catalytic pathway or universal physiological
    mechanism is not claimed.
  target_ids:
  - CofactorMech:lanthanum
  evidence_ids:
  - pedh
  - pedh-xml
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:lanthanum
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
    history in data/cofactors/lanthanum.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
  selection: 'Explicit single-record selection from the six-record quinoprotein assay
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:lanthanum
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Relevant full-text methods, results and captions were inspected in the retained
  extraction and independently obtained original Europe PMC XML. Raw measurements
  and structural model coordinates were not reanalysed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably
  registered locally; Drive publication was pending in the inspected curator receipts.
  No full text is included in this review bundle.
- Metal and PQQ dose inconsistencies remain unresolved in the original article XML.
  This review supports only the qualitative, explicitly conditioned activity claim
  and does not choose one conflicting dose. The independent XML is durably registered
  as source:europepmc:PMC5487730-fullTextXML (record SHA256 95ab9b96453165f9d73675e0fbf4e9e5e713d9c1b7961907a8754d7623fba997);
  registration exit 2 means Drive publication remains pending.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
