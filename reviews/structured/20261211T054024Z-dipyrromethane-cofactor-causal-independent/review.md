# Independent review of dipyrromethane-cofactor graph additions at dff0393

- Review: 20261211T054024Z-dipyrromethane-cofactor-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:34:18Z
- Finished UTC: 2026-12-11T05:40:24Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/dipyrromethane-cofactor.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dff0393aaaabb9258407bce928514b6b09d04e0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:dipyrromethane-cofactor | data/cofactors/dipyrromethane-cofactor.yaml # /causal_graphs | maintained | dipyrromethane-cofactor causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:dipyrromethane-cofactor | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 459.85 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:dipyrromethane-cofactor | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:dipyrromethane-cofactor | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:dipyrromethane-cofactor | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:dipyrromethane-cofactor | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:dipyrromethane-cofactor.

CHEBI:42121 is the neutral reference bipyrrole fragment, with no sulfur or complete protein in its formula. The node is explicitly a reference moiety; the measured cysteine-linked conjugate is named separately in the protein context. BINDS denotes static covalent association, not free-fragment add-back kinetics or chemical identity of the entire conjugate.

### Edge cysteine-linkage

graph: supported. Targets: CofactorMech:dipyrromethane-cofactor.

Carbon-13 labeling/NMR supports the bipyrrole and cysteine association. The edge is limited to cysteine linkage, preserving the paper's lower certainty for the suggested Cys242 position.

### Edge substrate-primer

graph: supported. Targets: CofactorMech:dipyrromethane-cofactor.

Regiospecific labeling, stable intermediates and the alpha-bromo substrate analogue support enzyme-catalyzed covalent substrate addition through the cofactor. The protein is the CATALYZES subject and its enzyme-linked primer is neither consumed substrate nor the released tetrapyrrole.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:dipyrromethane-cofactor.

Both studies concern E. coli porphobilinogen deaminase. Precursor-dependent cofactor assembly and wider proposed mechanism do not become free-cofactor supply or fully observed elementary chemistry.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:dipyrromethane-cofactor.

The two edges connect experimentally supported covalent incorporation with substrate-intermediate formation. They are sufficient for the primer endpoint without an unsupported direct claim about complete tetrapyrrole release.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:dipyrromethane-cofactor.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/dipyrromethane-cofactor.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/dipyrromethane-cofactor/2026-12-11T052823Z-codex-causal-curator-ffd48a.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:42121; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json; results entry for dipyrromethane-cofactor | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid3042456 | https://pubmed.ncbi.nlm.nih.gov/3042456/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Carbon-13 labeling and NMR establish two porphobilinogen-derived pyrroles and support cysteine attachment. Specific Cys242 assignment is described as suggested by protein chemistry. |
| pmid3069132 | https://pubmed.ncbi.nlm.nih.gov/3069132/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Labeled stable enzyme-intermediate complexes and alpha-bromoporphobilinogen experiments support covalent substrate addition to the enzyme-associated primer. Carbon-14 labeling shows the cofactor itself is not consumed during turnover. |
| native-gate | .temp/causal-expansion-20261211/check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstracts were inspected; original NMR spectra and full protein-chemistry experiments were not independently reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 17 selected source artifacts match the pinned manifest and durable local registration receipts. Drive publication is pending, not successful sharing. The PMC4988493 receipt completed after the scientific commit and confirms the same object/record hashes; its pinned manifest correctly records publication in progress at commitment. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T054024Z-dipyrromethane-cofactor-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of dipyrromethane-cofactor graph additions at dff0393
started_at: '2026-12-11T05:34:18Z'
finished_at: '2026-12-11T05:40:24Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them. Final immutable record bytes, primary evidence, identities, graph scope
    and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: dff0393aaaabb9258407bce928514b6b09d04e0b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-11.yaml
    sha256: a901f97512a5d44bdc45607b545ce2e8817988189fdc354395e37625a0c53e37
    role: context
  - path: data/cofactors/dipyrromethane-cofactor.yaml
    sha256: 31733b40a8fa0f508159b2dc61771ff989a91f4ccf9ae49c3c132aad78165a92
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
  - path: history/records/dipyrromethane-cofactor/2026-12-11T052823Z-codex-causal-curator-ffd48a.yaml
    sha256: 5be6bd6d4c3e196046ad822ece26a0037665da4a51356dce0fa276049db1feee
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:dipyrromethane-cofactor
  path: data/cofactors/dipyrromethane-cofactor.yaml
  label: dipyrromethane-cofactor causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/dipyrromethane-cofactor.yaml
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
  - CofactorMech:dipyrromethane-cofactor
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 459.85 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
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
  - CofactorMech:dipyrromethane-cofactor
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
  - CofactorMech:dipyrromethane-cofactor
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-11/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/dipyrromethane-cofactor.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 31733b40a8fa0f508159b2dc61771ff989a91f4ccf9ae49c3c132aad78165a92
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/dipyrromethane-cofactor/2026-12-11T052823Z-codex-causal-curator-ffd48a.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 5be6bd6d4c3e196046ad822ece26a0037665da4a51356dce0fa276049db1feee
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:42121
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json
  locator: results entry for dipyrromethane-cofactor
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1dfef63900887e2eec4983f451806c9f3a836e90694503b2fa950b9c6795d5ba
- evidence_id: pmid3042456
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/3042456/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Carbon-13 labeling and NMR establish two porphobilinogen-derived pyrroles
    and support cysteine attachment. Specific Cys242 assignment is described as suggested
    by protein chemistry.
  snapshot_sha256: 674945f6b534308cc0713b357fe8aa5706e09b0c93d9b2c0efa3d124b4a08c64
- evidence_id: pmid3069132
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/3069132/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Labeled stable enzyme-intermediate complexes and alpha-bromoporphobilinogen
    experiments support covalent substrate addition to the enzyme-associated primer.
    Carbon-14 labeling shows the cofactor itself is not consumed during turnover.
  snapshot_sha256: 913ef6cfb2879d3d0153dcd1409fde36eb8fd75ca337e6a29a951cb4238b2b6a
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 9559d3237203cd5a1196e0fde2d27cad90706ffbc4d13e9d8288b6aca4397ecd
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-11.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:40:24Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:42121 is the neutral reference bipyrrole fragment, with no sulfur
    or complete protein in its formula. The node is explicitly a reference moiety;
    the measured cysteine-linked conjugate is named separately in the protein context.
    BINDS denotes static covalent association, not free-fragment add-back kinetics
    or chemical identity of the entire conjugate.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - chemical
  - record
- assessment_id: cysteine-linkage
  area: graph
  topic: Edge cysteine-linkage
  outcome: supported
  summary: Carbon-13 labeling/NMR supports the bipyrrole and cysteine association.
    The edge is limited to cysteine linkage, preserving the paper's lower certainty
    for the suggested Cys242 position.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - pmid3042456
  - record
- assessment_id: substrate-primer
  area: graph
  topic: Edge substrate-primer
  outcome: supported
  summary: Regiospecific labeling, stable intermediates and the alpha-bromo substrate
    analogue support enzyme-catalyzed covalent substrate addition through the cofactor.
    The protein is the CATALYZES subject and its enzyme-linked primer is neither consumed
    substrate nor the released tetrapyrrole.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - pmid3069132
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: Both studies concern E. coli porphobilinogen deaminase. Precursor-dependent
    cofactor assembly and wider proposed mechanism do not become free-cofactor supply
    or fully observed elementary chemistry.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - pmid3042456
  - pmid3069132
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two edges connect experimentally supported covalent incorporation with
    substrate-intermediate formation. They are sufficient for the primer endpoint
    without an unsupported direct claim about complete tetrapyrrole release.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - pmid3042456
  - pmid3069132
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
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
    history in data/cofactors/dipyrromethane-cofactor.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:dipyrromethane-cofactor
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstracts were inspected; original NMR spectra and full protein-chemistry
  experiments were not independently reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 17 selected source artifacts match the pinned manifest and durable local registration
  receipts. Drive publication is pending, not successful sharing. The PMC4988493 receipt
  completed after the scientific commit and confirms the same object/record hashes;
  its pinned manifest correctly records publication in progress at commitment. No
  full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
