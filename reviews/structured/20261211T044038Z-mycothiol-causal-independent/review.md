# Independent review of mycothiol graph additions at 01b3741

- Review: 20261211T044038Z-mycothiol-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/mycothiol.yaml at exact revision 01b37411830657e1fb3aecbae460bbdbf677f3a4.

Selection: Explicit single-record selection from the three-record microbial thiol tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 01b37411830657e1fb3aecbae460bbdbf677f3a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mycothiol | data/cofactors/mycothiol.yaml # /causal_graphs | maintained | mycothiol causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mycothiol | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 403.24 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mycothiol | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mycothiol | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:mycothiol | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mycothiol | All three input sets match the immutable pin. Three graphs and five edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:mycothiol.

CHEBI:16768 identifies reduced mycothiol, preserving its inositol/glycoside/cysteinyl structure and free thiol. Fumarylpyruvate remains a named product without an unverified charge-specific identifier.

### Edge mycothiol-dependent-isomerization

graph: supported. Targets: CofactorMech:mycothiol.

The abstract directly supports the mycothiol requirement of purified recombinant NCgl2918; the graph retains the reported 2.5 µM mycothiol condition for substrate kinetics.

### Edge fumarylpyruvate-production

graph: supported. Targets: CofactorMech:mycothiol.

The stated reaction direction and fumarylpyruvate endpoint match the primary abstract. Neither a different substrate nor a complete pathway endpoint is substituted.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:mycothiol.

The graph distinguishes the Corynebacterium glutamicum enzyme from its E. coli expression host. It does not infer extracellular mycothiol rescue from the separate biosynthesis-mutant growth experiments.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:mycothiol.

The two edges cover the measured cofactor dependency and named reaction product. No material causal link is missing for this isolated enzyme endpoint; broader gentisate assimilation is outside the declared scope.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:mycothiol.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/data/cofactors/mycothiol.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/history/records/mycothiol/2026-12-11T043254Z-codex-causal-curator-a142c8.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:16768; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-08/pin-and-history.json; results entry for mycothiol | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| msh | https://pubmed.ncbi.nlm.nih.gov/16481315/; Primary-study abstract; mycothiol requirement, ncgl2918 expression/purification, maleylpyruvate-to-fumarylpyruvate reaction and kinetics | supports | The recombinant Corynebacterium enzyme requires mycothiol and converts maleylpyruvate to fumarylpyruvate; substrate kinetics were measured at 2.5 µM mycothiol. |
| native-gate | .temp/causal-expansion-20261211/check-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-08.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary-study abstract was inspected and independently matched to the live PubMed abstract. Full-text purification details, chemical intermediates and raw product measurements were not independently evaluated.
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
review_id: 20261211T044038Z-mycothiol-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of mycothiol graph additions at 01b3741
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
  - path: data/cofactors/mycothiol.yaml
    sha256: b32b4770fd5b8610d5c78123b9d903036ab8948e80661f9210df8341968b3479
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
  - path: history/records/mycothiol/2026-12-11T043254Z-codex-causal-curator-a142c8.yaml
    sha256: 230cfe7962d356258ddadaaf838d364d3c65409d2a4a7d6123bc2320743e0fda
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:mycothiol
  path: data/cofactors/mycothiol.yaml
  label: mycothiol causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mycothiol.yaml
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
  - CofactorMech:mycothiol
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
  - CofactorMech:mycothiol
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
  - CofactorMech:mycothiol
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
  - CofactorMech:mycothiol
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
  - CofactorMech:mycothiol
  summary: All three input sets match the immutable pin. Three graphs and five edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/data/cofactors/mycothiol.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: b32b4770fd5b8610d5c78123b9d903036ab8948e80661f9210df8341968b3479
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/01b37411830657e1fb3aecbae460bbdbf677f3a4/history/records/mycothiol/2026-12-11T043254Z-codex-causal-curator-a142c8.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 230cfe7962d356258ddadaaf838d364d3c65409d2a4a7d6123bc2320743e0fda
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:16768
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-08/pin-and-history.json
  locator: results entry for mycothiol
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 831dc6985dd1ecadf82392b8041403504b8308e113493d13d812a4f35f7f3201
- evidence_id: msh
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/16481315/
  locator: Primary-study abstract; mycothiol requirement, ncgl2918 expression/purification,
    maleylpyruvate-to-fumarylpyruvate reaction and kinetics
  accessed_at: '2026-12-11T04:40:38Z'
  support: supports
  summary: The recombinant Corynebacterium enzyme requires mycothiol and converts
    maleylpyruvate to fumarylpyruvate; substrate kinetics were measured at 2.5 µM
    mycothiol.
  snapshot_sha256: 983472f28ac75a148f3aeda358537c10ec6d7233d8ae552026058d9173ede9fd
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
  summary: CHEBI:16768 identifies reduced mycothiol, preserving its inositol/glycoside/cysteinyl
    structure and free thiol. Fumarylpyruvate remains a named product without an unverified
    charge-specific identifier.
  target_ids:
  - CofactorMech:mycothiol
  evidence_ids:
  - chemical
  - record
- assessment_id: mycothiol-dependent-isomerization
  area: graph
  topic: Edge mycothiol-dependent-isomerization
  outcome: supported
  summary: The abstract directly supports the mycothiol requirement of purified recombinant
    NCgl2918; the graph retains the reported 2.5 µM mycothiol condition for substrate
    kinetics.
  target_ids:
  - CofactorMech:mycothiol
  evidence_ids:
  - msh
  - record
- assessment_id: fumarylpyruvate-production
  area: graph
  topic: Edge fumarylpyruvate-production
  outcome: supported
  summary: The stated reaction direction and fumarylpyruvate endpoint match the primary
    abstract. Neither a different substrate nor a complete pathway endpoint is substituted.
  target_ids:
  - CofactorMech:mycothiol
  evidence_ids:
  - msh
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The graph distinguishes the Corynebacterium glutamicum enzyme from its
    E. coli expression host. It does not infer extracellular mycothiol rescue from
    the separate biosynthesis-mutant growth experiments.
  target_ids:
  - CofactorMech:mycothiol
  evidence_ids:
  - msh
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two edges cover the measured cofactor dependency and named reaction
    product. No material causal link is missing for this isolated enzyme endpoint;
    broader gentisate assimilation is outside the declared scope.
  target_ids:
  - CofactorMech:mycothiol
  evidence_ids:
  - msh
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:mycothiol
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
    history in data/cofactors/mycothiol.yaml at exact revision 01b37411830657e1fb3aecbae460bbdbf677f3a4.
  selection: 'Explicit single-record selection from the three-record microbial thiol
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:mycothiol
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary-study abstract was inspected and independently matched to the live PubMed
  abstract. Full-text purification details, chemical intermediates and raw product
  measurements were not independently evaluated.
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
