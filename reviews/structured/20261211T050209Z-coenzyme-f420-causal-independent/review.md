# Independent review of coenzyme-f420 graph additions at afb52b8

- Review: 20261211T050209Z-coenzyme-f420-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:47:36Z
- Finished UTC: 2026-12-11T05:02:09Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/coenzyme-f420.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.

Selection: Explicit single-record selection from the three-record CoB/F420/PMP tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base afb52b8b07260b943ad00f310068515974343845.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:coenzyme-f420 | data/cofactors/coenzyme-f420.yaml # /causal_graphs | maintained | coenzyme-f420 causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:coenzyme-f420 | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 850.74 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:coenzyme-f420 | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:coenzyme-f420 | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:coenzyme-f420 | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:coenzyme-f420 | All three input sets match the immutable pin. Three graphs and six edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:coenzyme-f420.

CHEBI:133980 denotes the oxidized polyglutamylated F420 polyanion family. It is not F420H2 or Fo. The graph explicitly leaves the tested chain length and solution protonation unresolved; the identifier does not supply those experimental details.

### Edge f420-electron-acceptor

graph: supported. Targets: CofactorMech:coenzyme-f420.

The abstract directly identifies F420 as the electron acceptor for the purified enzyme. The conditional ENABLES edge therefore preserves the measured redox direction and glucose-6-phosphate requirement.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:coenzyme-f420.

The statement is restricted to native Mycobacterium smegmatis FGD. It does not generalize its NAD/NADP selectivity to homologues or transfer unrelated photolyase/Fo annotations into this graph.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:coenzyme-f420.

The one-edge graph adequately represents its declared electron-acceptor dependency. Exact tail composition, reduced-product speciation and complete reaction stoichiometry are not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:coenzyme-f420.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/coenzyme-f420.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/coenzyme-f420/2026-12-11T044554Z-codex-causal-curator-2045d3.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:133980; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json; results entry for coenzyme-f420 | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| fgd | https://pubmed.ncbi.nlm.nih.gov/8631674/; Primary abstract; purified native enzyme, F420 electron-acceptor specificity and substrate kinetics | supports | Purified Mycobacterium smegmatis FGD uses F420 as electron acceptor with glucose-6-phosphate; NAD and NADP were not used by that preparation. |
| native-gate | .temp/causal-expansion-20261211/check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract was inspected; full-text assay composition and cofactor-chain analysis were not independently assessed. The graph makes no claim that these uninspected details were resolved.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably registered locally; Drive publication was pending in the inspected curator receipts. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050209Z-coenzyme-f420-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of coenzyme-f420 graph additions at afb52b8
started_at: '2026-12-11T04:47:36Z'
finished_at: '2026-12-11T05:02:09Z'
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
  git_revision: afb52b8b07260b943ad00f310068515974343845
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-09.yaml
    sha256: 93af3ceaa98f1576a1c0ccbb8629641ae68a742f8845b85d58e3ba382c68a85e
    role: context
  - path: data/cofactors/coenzyme-f420.yaml
    sha256: 8d0c88ca891adc3fb9ba593795a08aac7bfabcf777a279e15e3b278a96aba98f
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
  - path: history/records/coenzyme-f420/2026-12-11T044554Z-codex-causal-curator-2045d3.yaml
    sha256: a44b5b831887cb4e79d29614f6a7905ed4f150b6ab261b436fdc55b2406efbc3
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:coenzyme-f420
  path: data/cofactors/coenzyme-f420.yaml
  label: coenzyme-f420 causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/coenzyme-f420.yaml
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
  - CofactorMech:coenzyme-f420
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 850.74 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:coenzyme-f420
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
  - CofactorMech:coenzyme-f420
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
  - CofactorMech:coenzyme-f420
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-09/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:coenzyme-f420
  summary: All three input sets match the immutable pin. Three graphs and six edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/coenzyme-f420.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 8d0c88ca891adc3fb9ba593795a08aac7bfabcf777a279e15e3b278a96aba98f
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/coenzyme-f420/2026-12-11T044554Z-codex-causal-curator-2045d3.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: a44b5b831887cb4e79d29614f6a7905ed4f150b6ab261b436fdc55b2406efbc3
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:133980
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json
  locator: results entry for coenzyme-f420
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 093f92955949069db70b27d01766913c7025640d36a64fbecc7d3aff53090140
- evidence_id: fgd
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8631674/
  locator: Primary abstract; purified native enzyme, F420 electron-acceptor specificity
    and substrate kinetics
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Purified Mycobacterium smegmatis FGD uses F420 as electron acceptor with
    glucose-6-phosphate; NAD and NADP were not used by that preparation.
  snapshot_sha256: 17bf2e1f78f66d08bf803af114178cecd6d6184445f9c2c6108d5fdce1ebaeaf
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 919ee017371d4d07d679f02bca05f7aebc4559a90ad4a78d8e2b80b725e00ee4
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-09.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:02:09Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:133980 denotes the oxidized polyglutamylated F420 polyanion family.
    It is not F420H2 or Fo. The graph explicitly leaves the tested chain length and
    solution protonation unresolved; the identifier does not supply those experimental
    details.
  target_ids:
  - CofactorMech:coenzyme-f420
  evidence_ids:
  - chemical
  - record
- assessment_id: f420-electron-acceptor
  area: graph
  topic: Edge f420-electron-acceptor
  outcome: supported
  summary: The abstract directly identifies F420 as the electron acceptor for the
    purified enzyme. The conditional ENABLES edge therefore preserves the measured
    redox direction and glucose-6-phosphate requirement.
  target_ids:
  - CofactorMech:coenzyme-f420
  evidence_ids:
  - fgd
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The statement is restricted to native Mycobacterium smegmatis FGD. It does
    not generalize its NAD/NADP selectivity to homologues or transfer unrelated photolyase/Fo
    annotations into this graph.
  target_ids:
  - CofactorMech:coenzyme-f420
  evidence_ids:
  - fgd
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The one-edge graph adequately represents its declared electron-acceptor
    dependency. Exact tail composition, reduced-product speciation and complete reaction
    stoichiometry are not claimed.
  target_ids:
  - CofactorMech:coenzyme-f420
  evidence_ids:
  - fgd
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:coenzyme-f420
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
    history in data/cofactors/coenzyme-f420.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.
  selection: 'Explicit single-record selection from the three-record CoB/F420/PMP
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:coenzyme-f420
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract was inspected; full-text assay composition and cofactor-chain
  analysis were not independently assessed. The graph makes no claim that these uninspected
  details were resolved.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- Original batch source artifacts match the pinned manifest hashes and are durably
  registered locally; Drive publication was pending in the inspected curator receipts.
  No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
