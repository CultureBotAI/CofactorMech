# Independent review of pyrroloquinoline-quinone graph additions at 6a9a8e1

- Review: 20261211T042906Z-pyrroloquinoline-quinone-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/pyrroloquinoline-quinone.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.

Selection: Explicit single-record selection from the six-record quinoprotein assay tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:pyrroloquinoline-quinone | data/cofactors/pyrroloquinoline-quinone.yaml # /causal_graphs | maintained | pyrroloquinoline-quinone causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:pyrroloquinoline-quinone | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 554.02 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:pyrroloquinoline-quinone | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:pyrroloquinoline-quinone | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:pyrroloquinoline-quinone | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:pyrroloquinoline-quinone | All six input sets match the immutable pin. Six graphs and eight edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:pyrroloquinoline-quinone.

CHEBI:18315 is the oxidized PQQ reference form, with formal net charge zero and a distinct conjugate-base entry. The graph explicitly leaves assay/bound protonation unresolved and does not equate PQQ with PQQH2.

### Edge pqq-dependent-recovery

graph: supported. Targets: CofactorMech:pyrroloquinoline-quinone.

The PQQ titration with Ca2+ directly supports activity recovery and the one-PQQ-per-subunit endpoint. The claim remains conditional on Ca2+; binding to the chelated dimer is not equated with restored activity.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:pyrroloquinoline-quinone.

The graph retains the recombinant soluble Acinetobacter calcoaceticus enzyme context. A PQQH2-like spectrum is not promoted to definitive reduced-product identity, and no complete catalytic cycle or growth requirement is inferred.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:pyrroloquinoline-quinone.

The represented relations suffice for the declared endpoint under the stated cofactor and preparation conditions. No material missing causal link was identified in this bounded scope; a complete catalytic pathway or universal physiological mechanism is not claimed.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:pyrroloquinoline-quinone.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/pyrroloquinoline-quinone.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/pyrroloquinoline-quinone/2026-12-11T041822Z-codex-causal-curator-23848d.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:18315; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json; results entry for pyrroloquinoline-quinone | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| sgdh-pqq | https://pubmed.ncbi.nlm.nih.gov/8951033/; Primary abstract; recombinant soluble apoenzyme PQQ titration, Ca2+ dependence and spectral observations | supports | With Ca2+ present, PQQ restores activity with a one-to-one subunit/cofactor ratio; PQQ binding in chelating conditions does not by itself restore normal activity. |
| native-gate | .temp/causal-expansion-20261211/check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-07.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary-study abstract was inspected; no full-text spectra or raw titration data were reanalysed. The spectral description is treated as a reported resemblance rather than product identification.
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
review_id: 20261211T042906Z-pyrroloquinoline-quinone-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of pyrroloquinoline-quinone graph additions at 6a9a8e1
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
  - path: data/cofactors/pyrroloquinoline-quinone.yaml
    sha256: f5affc872c4fc14dca9a598ebad6ef335c333a197c3652f93a3261efe8d29705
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
  - path: history/records/pyrroloquinoline-quinone/2026-12-11T041822Z-codex-causal-curator-23848d.yaml
    sha256: 4681a2052191fd60f2f2d2a6059280f8395061fb7fbf4e8a218dbd9f52ab1e3e
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:pyrroloquinoline-quinone
  path: data/cofactors/pyrroloquinoline-quinone.yaml
  label: pyrroloquinoline-quinone causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyrroloquinoline-quinone.yaml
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
  - CofactorMech:pyrroloquinoline-quinone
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
  - CofactorMech:pyrroloquinoline-quinone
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
  - CofactorMech:pyrroloquinoline-quinone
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
  - CofactorMech:pyrroloquinoline-quinone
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
  - CofactorMech:pyrroloquinoline-quinone
  summary: All six input sets match the immutable pin. Six graphs and eight edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/data/cofactors/pyrroloquinoline-quinone.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: f5affc872c4fc14dca9a598ebad6ef335c333a197c3652f93a3261efe8d29705
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/6a9a8e18c931101d8050e7bd25f7cd0febb4c083/history/records/pyrroloquinoline-quinone/2026-12-11T041822Z-codex-causal-curator-23848d.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 4681a2052191fd60f2f2d2a6059280f8395061fb7fbf4e8a218dbd9f52ab1e3e
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:18315
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-07/pin-and-history.json
  locator: results entry for pyrroloquinoline-quinone
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 219b77af81131f7987e6f4cdd45594f33547b9cf17860d3a56353f337c76fdf0
- evidence_id: sgdh-pqq
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8951033/
  locator: Primary abstract; recombinant soluble apoenzyme PQQ titration, Ca2+ dependence
    and spectral observations
  accessed_at: '2026-12-11T04:29:06Z'
  support: supports
  summary: With Ca2+ present, PQQ restores activity with a one-to-one subunit/cofactor
    ratio; PQQ binding in chelating conditions does not by itself restore normal activity.
  snapshot_sha256: 0fc4e2b14742e4a0009846a66ab715612a83e990d8624921713ee62654c69bf4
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
  summary: CHEBI:18315 is the oxidized PQQ reference form, with formal net charge
    zero and a distinct conjugate-base entry. The graph explicitly leaves assay/bound
    protonation unresolved and does not equate PQQ with PQQH2.
  target_ids:
  - CofactorMech:pyrroloquinoline-quinone
  evidence_ids:
  - chemical
  - record
- assessment_id: pqq-dependent-recovery
  area: graph
  topic: Edge pqq-dependent-recovery
  outcome: supported
  summary: The PQQ titration with Ca2+ directly supports activity recovery and the
    one-PQQ-per-subunit endpoint. The claim remains conditional on Ca2+; binding to
    the chelated dimer is not equated with restored activity.
  target_ids:
  - CofactorMech:pyrroloquinoline-quinone
  evidence_ids:
  - sgdh-pqq
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The graph retains the recombinant soluble Acinetobacter calcoaceticus enzyme
    context. A PQQH2-like spectrum is not promoted to definitive reduced-product identity,
    and no complete catalytic cycle or growth requirement is inferred.
  target_ids:
  - CofactorMech:pyrroloquinoline-quinone
  evidence_ids:
  - sgdh-pqq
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
  - CofactorMech:pyrroloquinoline-quinone
  evidence_ids:
  - sgdh-pqq
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:pyrroloquinoline-quinone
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
    history in data/cofactors/pyrroloquinoline-quinone.yaml at exact revision 6a9a8e18c931101d8050e7bd25f7cd0febb4c083.
  selection: 'Explicit single-record selection from the six-record quinoprotein assay
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:pyrroloquinoline-quinone
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary-study abstract was inspected; no full-text spectra or raw titration
  data were reanalysed. The spectral description is treated as a reported resemblance
  rather than product identification.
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
