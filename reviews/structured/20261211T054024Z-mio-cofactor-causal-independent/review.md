# Independent review of mio-cofactor graph additions at dff0393

- Review: 20261211T054024Z-mio-cofactor-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/mio-cofactor.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dff0393aaaabb9258407bce928514b6b09d04e0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mio-cofactor | data/cofactors/mio-cofactor.yaml # /causal_graphs | maintained | mio-cofactor causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mio-cofactor | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 459.85 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mio-cofactor | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mio-cofactor | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:mio-cofactor | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mio-cofactor | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:mio-cofactor.

CHEBI:155971 names the L-alanyl-MIO-glycyl residue in the pinned issuing-database projection. This matches the Ala-Ser-Gly-derived covalent active-site group, rather than free imidazolone or a general vitamin.

### Edge polypeptide-linkage

graph: supported. Targets: CofactorMech:mio-cofactor.

The 2.1 angstrom P. putida structure directly establishes the cyclized/dehydrated modification at residues 142-144. Structural incorporation is distinct from observing its autocatalytic formation in real time.

### Edge electrophilic-contribution

graph: supported. Targets: CofactorMech:mio-cofactor.

The primary authors assign an electrophilic catalytic role from the modified active center and mutagenesis, while substrate geometry and a mechanism are proposed. AUTHOR_INTERPRETATION accurately marks this mechanistic contribution rather than asserting observed elementary bond breaking.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:mio-cofactor.

The bacterial preparation is not mislabeled as necessarily unmodified wild type and the result is not extended to human HAL or plant PAL. The native reference is the specified Ala-Ser-Gly motif.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:mio-cofactor.

Incorporation plus an explicitly interpreted electrophilic contribution is sufficient for this bounded active-site graph. A complete deamination pathway or experimentally resolved substrate pose is not established and is not silently supplied.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:mio-cofactor.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/mio-cofactor.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/mio-cofactor/2026-12-11T052834Z-codex-causal-curator-fdb04f.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:155971; Pinned issuing ChEBI source projection in data/provenance/seed_sources.json; live official page and legacy URL were unavailable during this review | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json; results entry for mio-cofactor | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid10220322 | https://pubmed.ncbi.nlm.nih.gov/10220322/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Pseudomonas putida histidase at 2.1 angstrom contains the cyclized/dehydrated Ala142-Ser143-Gly144 MIO modification. Mutagenesis supports active-site assignment, but substrate placement and the reaction mechanism are modeled/proposed. |
| native-gate | .temp/causal-expansion-20261211/check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-11.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract and pinned ChEBI projection were inspected. Live ChEBI access failed; full mutational tables and atomic coordinates were not reanalyzed.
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
review_id: 20261211T054024Z-mio-cofactor-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of mio-cofactor graph additions at dff0393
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
  - path: data/cofactors/mio-cofactor.yaml
    sha256: 6f3905f9d73c07e17d438340fbdb163105ca1c3e67928cca4bb03317089efc8d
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
  - path: history/records/mio-cofactor/2026-12-11T052834Z-codex-causal-curator-fdb04f.yaml
    sha256: 65f88530006ed27bd80eed60e3652acb62eacf73b358e54e4c7a18a63aa31436
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:mio-cofactor
  path: data/cofactors/mio-cofactor.yaml
  label: mio-cofactor causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mio-cofactor.yaml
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
  - CofactorMech:mio-cofactor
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
  - CofactorMech:mio-cofactor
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
  - CofactorMech:mio-cofactor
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
  - CofactorMech:mio-cofactor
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
  - CofactorMech:mio-cofactor
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/data/cofactors/mio-cofactor.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 6f3905f9d73c07e17d438340fbdb163105ca1c3e67928cca4bb03317089efc8d
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/dff0393aaaabb9258407bce928514b6b09d04e0b/history/records/mio-cofactor/2026-12-11T052834Z-codex-causal-curator-fdb04f.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 65f88530006ed27bd80eed60e3652acb62eacf73b358e54e4c7a18a63aa31436
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:155971
  locator: Pinned issuing ChEBI source projection in data/provenance/seed_sources.json;
    live official page and legacy URL were unavailable during this review
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-11/pin-and-history.json
  locator: results entry for mio-cofactor
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1dfef63900887e2eec4983f451806c9f3a836e90694503b2fa950b9c6795d5ba
- evidence_id: pmid10220322
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10220322/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:40:24Z'
  support: supports
  summary: Pseudomonas putida histidase at 2.1 angstrom contains the cyclized/dehydrated
    Ala142-Ser143-Gly144 MIO modification. Mutagenesis supports active-site assignment,
    but substrate placement and the reaction mechanism are modeled/proposed.
  snapshot_sha256: 2c8d592624b90e72700c2f25e8c312d89160622a53c9b06a73045fefdb05b990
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
  summary: CHEBI:155971 names the L-alanyl-MIO-glycyl residue in the pinned issuing-database
    projection. This matches the Ala-Ser-Gly-derived covalent active-site group, rather
    than free imidazolone or a general vitamin.
  target_ids:
  - CofactorMech:mio-cofactor
  evidence_ids:
  - chemical
  - record
- assessment_id: polypeptide-linkage
  area: graph
  topic: Edge polypeptide-linkage
  outcome: supported
  summary: The 2.1 angstrom P. putida structure directly establishes the cyclized/dehydrated
    modification at residues 142-144. Structural incorporation is distinct from observing
    its autocatalytic formation in real time.
  target_ids:
  - CofactorMech:mio-cofactor
  evidence_ids:
  - pmid10220322
  - record
- assessment_id: electrophilic-contribution
  area: graph
  topic: Edge electrophilic-contribution
  outcome: supported
  summary: The primary authors assign an electrophilic catalytic role from the modified
    active center and mutagenesis, while substrate geometry and a mechanism are proposed.
    AUTHOR_INTERPRETATION accurately marks this mechanistic contribution rather than
    asserting observed elementary bond breaking.
  target_ids:
  - CofactorMech:mio-cofactor
  evidence_ids:
  - pmid10220322
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The bacterial preparation is not mislabeled as necessarily unmodified wild
    type and the result is not extended to human HAL or plant PAL. The native reference
    is the specified Ala-Ser-Gly motif.
  target_ids:
  - CofactorMech:mio-cofactor
  evidence_ids:
  - pmid10220322
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Incorporation plus an explicitly interpreted electrophilic contribution
    is sufficient for this bounded active-site graph. A complete deamination pathway
    or experimentally resolved substrate pose is not established and is not silently
    supplied.
  target_ids:
  - CofactorMech:mio-cofactor
  evidence_ids:
  - pmid10220322
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:mio-cofactor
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
    history in data/cofactors/mio-cofactor.yaml at exact revision dff0393aaaabb9258407bce928514b6b09d04e0b.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:mio-cofactor
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract and pinned ChEBI projection were inspected. Live ChEBI access
  failed; full mutational tables and atomic coordinates were not reanalyzed.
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
