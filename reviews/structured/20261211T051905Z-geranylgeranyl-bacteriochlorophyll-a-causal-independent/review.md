# Independent review of geranylgeranyl-bacteriochlorophyll-a graph additions at 72fc7c8

- Review: 20261211T051905Z-geranylgeranyl-bacteriochlorophyll-a-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:10:18Z
- Finished UTC: 2026-12-11T05:19:05Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml at exact revision 72fc7c8b0856b48787e6d912556c1cce2bb7b817.

Selection: Explicit single-record selection from the thirteen-record pigment tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 72fc7c8b0856b48787e6d912556c1cce2bb7b817.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:geranylgeranyl-bacteriochlorophyll-a | data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml # /causal_graphs | maintained | geranylgeranyl-bacteriochlorophyll-a causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:geranylgeranyl-bacteriochlorophyll-a | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 498.95 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:geranylgeranyl-bacteriochlorophyll-a | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:geranylgeranyl-bacteriochlorophyll-a | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:geranylgeranyl-bacteriochlorophyll-a | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:geranylgeranyl-bacteriochlorophyll-a | All thirteen input sets match the immutable pin. Thirteen graphs and twenty edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

CHEBI:91131 is explicitly the geranylgeraniol ester of bacteriochlorophyllide a, also named geranylgeranyl BChl a. Its formula and structure differ from the phytylated CHEBI:30033 species; the ontology label is not evidence of a free precursor.

### Edge beta-binding

graph: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

The primary cryo-EM abstract explicitly describes BChl aG coordinated by LH1 beta polypeptides and their tail-up geometry. The graph restricts that conformation to those pigments.

### Edge alpha-binding

graph: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

The same abstract explicitly identifies nearby alpha-associated BChl aG macrocycles. This supports the separately scoped alpha association without assigning the beta tail conformation to them.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

Rhodospirillum rubrum native LH1-RC at 2.76 angstroms, with 16 LH1 alpha-beta pairs, matches the source. No growth requirement, comparative superiority or excitation-transfer rate is inferred from structure.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

The two edges suffice for alpha and beta pigment association. Their structural endpoint does not require an invented downstream reaction or an account of the entire photosynthetic cycle.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T050911Z-codex-causal-curator-864c33.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:91131; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-10/pin-and-history.json; results entry for geranylgeranyl-bacteriochlorophyll-a | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| 34323477 | https://pubmed.ncbi.nlm.nih.gov/34323477/; Primary abstract: LH1 beta coordination and alpha-associated pigments | supports | The Rhodospirillum LH1 structure distinguishes geranylgeranyl pigments and the beta-associated tail conformation. |
| native-gate | .temp/causal-expansion-20261211/check-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-10.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract was inspected; the original cryo-EM density, coordinates and fit quality were not independently reanalysed.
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
review_id: 20261211T051905Z-geranylgeranyl-bacteriochlorophyll-a-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of geranylgeranyl-bacteriochlorophyll-a graph additions
  at 72fc7c8
started_at: '2026-12-11T05:10:18Z'
finished_at: '2026-12-11T05:19:05Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Before commitment,
    provided independent scope preflight and recommended adding the later R155L citation
    to the hydroxyechinenone edge; the curator made that edit. Final pinned bytes,
    primary evidence, identities and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 72fc7c8b0856b48787e6d912556c1cce2bb7b817
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-10.yaml
    sha256: 3e0680f94a4026ba71b1f3be594517fc6c1b14a02952a2e55696aaebb155cf13
    role: context
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    sha256: 42e5c8d8aafbe00c9092470c01636a9b3715ff1ce29fa999b62d85b3812a7a69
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
  - path: history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T050911Z-codex-causal-curator-864c33.yaml
    sha256: af6144f793fa1a0490da4678409a160b1d6ac4106a806858874047b4008b2190
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
  label: geranylgeranyl-bacteriochlorophyll-a causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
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
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 498.95 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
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
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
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
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-10/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  summary: All thirteen input sets match the immutable pin. Thirteen graphs and twenty
    edges were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 42e5c8d8aafbe00c9092470c01636a9b3715ff1ce29fa999b62d85b3812a7a69
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/72fc7c8b0856b48787e6d912556c1cce2bb7b817/history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T050911Z-codex-causal-curator-864c33.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: af6144f793fa1a0490da4678409a160b1d6ac4106a806858874047b4008b2190
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:91131
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-10/pin-and-history.json
  locator: results entry for geranylgeranyl-bacteriochlorophyll-a
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 5cc81b99a4ace740dbecabbe9c642e11fc676b52b07ca596fed79b0c364bf616
- evidence_id: '34323477'
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/34323477/
  locator: 'Primary abstract: LH1 beta coordination and alpha-associated pigments'
  accessed_at: '2026-12-11T05:19:05Z'
  support: supports
  summary: The Rhodospirillum LH1 structure distinguishes geranylgeranyl pigments
    and the beta-associated tail conformation.
  snapshot_sha256: bbb4e98f412c76e13e843544c7e43e718aaf6bff124bb5983283dbc635bb7d15
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b2ab77c44d4d845d24e6d49e1d45a2b4741a75c19c1fe99d37110950a7e62ea3
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-10.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:19:05Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:91131 is explicitly the geranylgeraniol ester of bacteriochlorophyllide
    a, also named geranylgeranyl BChl a. Its formula and structure differ from the
    phytylated CHEBI:30033 species; the ontology label is not evidence of a free precursor.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - chemical
  - record
- assessment_id: beta-binding
  area: graph
  topic: Edge beta-binding
  outcome: supported
  summary: The primary cryo-EM abstract explicitly describes BChl aG coordinated by
    LH1 beta polypeptides and their tail-up geometry. The graph restricts that conformation
    to those pigments.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - '34323477'
  - record
- assessment_id: alpha-binding
  area: graph
  topic: Edge alpha-binding
  outcome: supported
  summary: The same abstract explicitly identifies nearby alpha-associated BChl aG
    macrocycles. This supports the separately scoped alpha association without assigning
    the beta tail conformation to them.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - '34323477'
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: Rhodospirillum rubrum native LH1-RC at 2.76 angstroms, with 16 LH1 alpha-beta
    pairs, matches the source. No growth requirement, comparative superiority or excitation-transfer
    rate is inferred from structure.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - '34323477'
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two edges suffice for alpha and beta pigment association. Their structural
    endpoint does not require an invented downstream reaction or an account of the
    entire photosynthetic cycle.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - '34323477'
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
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
    history in data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml at exact revision
    72fc7c8b0856b48787e6d912556c1cce2bb7b817.
  selection: 'Explicit single-record selection from the thirteen-record pigment tranche
    in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract was inspected; the original cryo-EM density, coordinates and
  fit quality were not independently reanalysed.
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
