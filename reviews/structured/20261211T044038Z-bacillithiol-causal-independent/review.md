# Independent review of bacillithiol graph additions at 01b3741

- Review: 20261211T044038Z-bacillithiol-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:34:02Z
- Finished UTC: 2026-12-11T04:40:38Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/bacillithiol.yaml at exact revision 01b37411830657e1fb3aecbae460bbdbf677f3a4.

Selection: Explicit single-record selection from the three-record microbial thiol tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 01b37411830657e1fb3aecbae460bbdbf677f3a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:bacillithiol | data/cofactors/bacillithiol.yaml # /causal_graphs | maintained | bacillithiol causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:bacillithiol | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 403.24 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:bacillithiol | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:bacillithiol | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:bacillithiol | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:bacillithiol | All three input sets match the immutable pin. Three graphs and five edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:bacillithiol.

CHEBI:61338 denotes reduced bacillithiol, distinct from its conjugates and oxidized forms. The reference-form anchor identifies the thiol without assigning the intracellular protonation state.

### Edge bsh-dependent-acidification

graph: supported. Targets: CofactorMech:bacillithiol.

DIRECT_EXPERIMENT is defensible for the stated genetic dependency: the cited pH measurements compare wild-type and bshC cells. It does not certify direct molecular gating or a supplementation effect.

### Edge acidification-supports-survival

graph: supported. Targets: CofactorMech:bacillithiol.

AUTHOR_INTERPRETATION correctly qualifies the acidification-to-survival inference from benzoate rescue. Separate assays and possible additional benzoate effects remain explicit.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:bacillithiol.

The tested strains are CU1065/W168 derivatives. The graph preserves the mutant comparison, KhtU requirement and separation of pH and survival assays; its statement does not generalize to every Bacillus strain.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:bacillithiol.

The functional dependency and qualified protective interpretation are sufficient for this declared graph. Omitting an unproven S-lactoyl-BSH gating step avoids asserting a molecular mechanism beyond the evidence.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:bacillithiol.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/data/cofactors/bacillithiol.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/history/records/bacillithiol/2026-12-11T043242Z-codex-causal-curator-2e5f48.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:61338; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-08/pin-and-history.json; results entry for bacillithiol | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| bsh | https://onlinelibrary.wiley.com/doi/10.1111/mmi.12489; Results and Figures 2–5 in retained selected-text artifact; Results/Figures 4–5 and Table 1/Experimental procedures independently checked on the live publisher page | supports | Genetic pH comparisons and a separate benzoate survival experiment support the two differently qualified graph relations. |
| native-gate | .temp/causal-expansion-20261211/check-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The registered artifact contains selected publisher Results and figure captions, not original HTML or the complete article. Relevant Results, Table 1 and pH/survival Methods were independently inspected on the live publisher page; raw fluorescence and colony counts were not reanalysed.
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
review_id: 20261211T044038Z-bacillithiol-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of bacillithiol graph additions at 01b3741
started_at: '2026-12-11T04:34:02Z'
finished_at: '2026-12-11T04:40:38Z'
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
  git_revision: 01b37411830657e1fb3aecbae460bbdbf677f3a4
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-08.yaml
    sha256: 10a7a22a07e8f54f888ce2007a142631fd38055dcd0bf4d34913ad1af8d53e63
    role: context
  - path: data/cofactors/bacillithiol.yaml
    sha256: d1bb5f86f149c4b628f17942d1157137921245926615c447f866d95226e22b15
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
  - path: history/records/bacillithiol/2026-12-11T043242Z-codex-causal-curator-2e5f48.yaml
    sha256: 02559ab7d0ffb63fdf62bedbc6c0ac2cf1e76a40fba7fa6c9bb858503ce098a3
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:bacillithiol
  path: data/cofactors/bacillithiol.yaml
  label: bacillithiol causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bacillithiol.yaml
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
  - CofactorMech:bacillithiol
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 403.24 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bacillithiol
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
  - CofactorMech:bacillithiol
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
  - CofactorMech:bacillithiol
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-08/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:bacillithiol
  summary: All three input sets match the immutable pin. Three graphs and five edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/data/cofactors/bacillithiol.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: d1bb5f86f149c4b628f17942d1157137921245926615c447f866d95226e22b15
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/history/records/bacillithiol/2026-12-11T043242Z-codex-causal-curator-2e5f48.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 02559ab7d0ffb63fdf62bedbc6c0ac2cf1e76a40fba7fa6c9bb858503ce098a3
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:61338
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-08/pin-and-history.json
  locator: results entry for bacillithiol
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 831dc6985dd1ecadf82392b8041403504b8308e113493d13d812a4f35f7f3201
- evidence_id: bsh
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1111/mmi.12489
  locator: Results and Figures 2–5 in retained selected-text artifact; Results/Figures
    4–5 and Table 1/Experimental procedures independently checked on the live publisher
    page
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Genetic pH comparisons and a separate benzoate survival experiment support
    the two differently qualified graph relations.
  snapshot_sha256: 3995145ed2d7a3c4c5875c67891980bf58bd6e5410413523f51089c8bc5ab384
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-08.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:40:38Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: cb2713fba18bcfacc6f885294244f863467adbca68a090f1e0dd98320cd8fcce
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-08.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:40:38Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-08.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:40:38Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-08.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T04:40:38Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:61338 denotes reduced bacillithiol, distinct from its conjugates
    and oxidized forms. The reference-form anchor identifies the thiol without assigning
    the intracellular protonation state.
  target_ids:
  - CofactorMech:bacillithiol
  evidence_ids:
  - chemical
  - record
- assessment_id: bsh-dependent-acidification
  area: graph
  topic: Edge bsh-dependent-acidification
  outcome: supported
  summary: 'DIRECT_EXPERIMENT is defensible for the stated genetic dependency: the
    cited pH measurements compare wild-type and bshC cells. It does not certify direct
    molecular gating or a supplementation effect.'
  target_ids:
  - CofactorMech:bacillithiol
  evidence_ids:
  - bsh
  - record
- assessment_id: acidification-supports-survival
  area: graph
  topic: Edge acidification-supports-survival
  outcome: supported
  summary: AUTHOR_INTERPRETATION correctly qualifies the acidification-to-survival
    inference from benzoate rescue. Separate assays and possible additional benzoate
    effects remain explicit.
  target_ids:
  - CofactorMech:bacillithiol
  evidence_ids:
  - bsh
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The tested strains are CU1065/W168 derivatives. The graph preserves the
    mutant comparison, KhtU requirement and separation of pH and survival assays;
    its statement does not generalize to every Bacillus strain.
  target_ids:
  - CofactorMech:bacillithiol
  evidence_ids:
  - bsh
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The functional dependency and qualified protective interpretation are sufficient
    for this declared graph. Omitting an unproven S-lactoyl-BSH gating step avoids
    asserting a molecular mechanism beyond the evidence.
  target_ids:
  - CofactorMech:bacillithiol
  evidence_ids:
  - bsh
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:bacillithiol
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
    history in data/cofactors/bacillithiol.yaml at exact revision 01b37411830657e1fb3aecbae460bbdbf677f3a4.
  selection: 'Explicit single-record selection from the three-record microbial thiol
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:bacillithiol
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The registered artifact contains selected publisher Results and figure captions,
  not original HTML or the complete article. Relevant Results, Table 1 and pH/survival
  Methods were independently inspected on the live publisher page; raw fluorescence
  and colony counts were not reanalysed.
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
