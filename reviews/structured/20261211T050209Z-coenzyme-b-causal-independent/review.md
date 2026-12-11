# Independent review of coenzyme-b graph additions at afb52b8

- Review: 20261211T050209Z-coenzyme-b-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T04:47:36Z
- Finished UTC: 2026-12-11T05:02:09Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 3 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/coenzyme-b.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.

Selection: Explicit single-record selection from the three-record CoB/F420/PMP tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base afb52b8b07260b943ad00f310068515974343845.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:coenzyme-b | data/cofactors/coenzyme-b.yaml # /causal_graphs | maintained | coenzyme-b causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:coenzyme-b | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 850.74 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:coenzyme-b | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:coenzyme-b | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:coenzyme-b | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:coenzyme-b | All three input sets match the immutable pin. Three graphs and six edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:coenzyme-b.

CHEBI:28890 identifies the reduced CoB7SH reference form, distinct from homodisulfide and mixed CoB–CoM disulfide products. The phosphate/carboxyl protonation state is left unresolved.

### Edge productive-cob-binding

graph: supported. Targets: CofactorMech:coenzyme-b.

The reported binding-order experiments support association of CoB with methyl-SCoM-loaded active MCR. The edge does not claim that CoB cannot bind free enzyme.

### Edge mcr-native-substrate-catalysis

graph: supported. Targets: CofactorMech:coenzyme-b.

Catalysis is explicitly conditional on CoB joining the preloaded enzyme. This matches the productive native-substrate experiment without assigning microscopic nickel intermediates.

### Edge methane-product

graph: supported. Targets: CofactorMech:coenzyme-b.

The reported methane endpoint is supported by the radiolabel assay and the described gas-chromatographic product measurement.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:coenzyme-b.

The organism, anaerobic preparation and temperature match the selected study. The PROTEIN node identifies a ligand-conditioned state of MCR, with its methyl-SCoM loading explicit in both the label and edge statements.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:coenzyme-b.

The three edges suffice for productive association, conditional catalysis and methane formation. The graph does not claim a complete redox cycle, atomically observed ternary structure or cellular methanogenesis mechanism.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:coenzyme-b.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/coenzyme-b.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/coenzyme-b/2026-12-11T044607Z-codex-causal-curator-7672d0.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:28890; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json; results entry for coenzyme-b | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| mcr | https://pmc.ncbi.nlm.nih.gov/articles/PMC4392240/; Retained selected article text: Organism and Materials; Cell Growth and Purification; Dissociation Constants; Steady-State, Rapid Reaction and Rapid Quench-flow Experiments; beginning of Results | supports | The inspected preparation and assay descriptions distinguish active MCR, substrate-loading order, binding measurements and methane detection. |
| mcr-abstract | https://pubmed.ncbi.nlm.nih.gov/25691570/; Primary abstract; productive versus inhibitory binary complexes and native-substrate reaction | supports | The study reports productive CoB binding after methyl-SCoM and subsequent methane formation; the reverse order is inhibitory. |
| native-gate | .temp/causal-expansion-20261211/check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-09.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- The primary abstract and retained selected full-text passages were inspected; the artifact is not a complete article or original HTML. Live PMC and alternative publisher retrievals were unavailable. Raw kinetic traces, fit models, spectra and chromatograms were not independently reanalysed.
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
review_id: 20261211T050209Z-coenzyme-b-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of coenzyme-b graph additions at afb52b8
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
  - path: data/cofactors/coenzyme-b.yaml
    sha256: 08f8ce0078473ad9d4b974afc7b20e77582a754a80a08096638f323771ef6fc1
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
  - path: history/records/coenzyme-b/2026-12-11T044607Z-codex-causal-curator-7672d0.yaml
    sha256: 86201eadecd4986355d7d62e6067f4d03df55eb3f16b15c3fa391925a6f48f08
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:coenzyme-b
  path: data/cofactors/coenzyme-b.yaml
  label: coenzyme-b causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/coenzyme-b.yaml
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
  - CofactorMech:coenzyme-b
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
  - CofactorMech:coenzyme-b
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
  - CofactorMech:coenzyme-b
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
  - CofactorMech:coenzyme-b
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
  - CofactorMech:coenzyme-b
  summary: All three input sets match the immutable pin. Three graphs and six edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/data/cofactors/coenzyme-b.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 08f8ce0078473ad9d4b974afc7b20e77582a754a80a08096638f323771ef6fc1
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/afb52b8b07260b943ad00f310068515974343845/history/records/coenzyme-b/2026-12-11T044607Z-codex-causal-curator-7672d0.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 86201eadecd4986355d7d62e6067f4d03df55eb3f16b15c3fa391925a6f48f08
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:28890
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-09/pin-and-history.json
  locator: results entry for coenzyme-b
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 093f92955949069db70b27d01766913c7025640d36a64fbecc7d3aff53090140
- evidence_id: mcr
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4392240/
  locator: 'Retained selected article text: Organism and Materials; Cell Growth and
    Purification; Dissociation Constants; Steady-State, Rapid Reaction and Rapid Quench-flow
    Experiments; beginning of Results'
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: The inspected preparation and assay descriptions distinguish active MCR,
    substrate-loading order, binding measurements and methane detection.
  snapshot_sha256: 2a97a965f1a021653767e795ac3ddbaf9b9c80739ac9148ddc5ba5499b3b4a6c
- evidence_id: mcr-abstract
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/25691570/
  locator: Primary abstract; productive versus inhibitory binary complexes and native-substrate
    reaction
  accessed_at: '2026-12-11T05:02:09Z'
  support: supports
  summary: The study reports productive CoB binding after methyl-SCoM and subsequent
    methane formation; the reverse order is inhibitory.
  snapshot_sha256: f908e85c09fa0bba9719fa8412b04cba3c78ee39681779ac025cf300e3aab09b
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
  summary: CHEBI:28890 identifies the reduced CoB7SH reference form, distinct from
    homodisulfide and mixed CoB–CoM disulfide products. The phosphate/carboxyl protonation
    state is left unresolved.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - chemical
  - record
- assessment_id: productive-cob-binding
  area: graph
  topic: Edge productive-cob-binding
  outcome: supported
  summary: The reported binding-order experiments support association of CoB with
    methyl-SCoM-loaded active MCR. The edge does not claim that CoB cannot bind free
    enzyme.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - mcr
  - mcr-abstract
  - record
- assessment_id: mcr-native-substrate-catalysis
  area: graph
  topic: Edge mcr-native-substrate-catalysis
  outcome: supported
  summary: Catalysis is explicitly conditional on CoB joining the preloaded enzyme.
    This matches the productive native-substrate experiment without assigning microscopic
    nickel intermediates.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - mcr
  - mcr-abstract
  - record
- assessment_id: methane-product
  area: graph
  topic: Edge methane-product
  outcome: supported
  summary: The reported methane endpoint is supported by the radiolabel assay and
    the described gas-chromatographic product measurement.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - mcr
  - mcr-abstract
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The organism, anaerobic preparation and temperature match the selected
    study. The PROTEIN node identifies a ligand-conditioned state of MCR, with its
    methyl-SCoM loading explicit in both the label and edge statements.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - mcr
  - mcr-abstract
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The three edges suffice for productive association, conditional catalysis
    and methane formation. The graph does not claim a complete redox cycle, atomically
    observed ternary structure or cellular methanogenesis mechanism.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - mcr
  - mcr-abstract
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:coenzyme-b
  evidence_ids:
  - record
  - history
  - pin
findings: []
actions: []
summary: The 1 graph and 3 directed edge(s) are supported within their declared scope.
  No confirmed actionable finding in the additions or appended history. Legacy relations
  were not reassessed.
scope:
  description: Scientific review of the complete /causal_graphs addition and appended
    history in data/cofactors/coenzyme-b.yaml at exact revision afb52b8b07260b943ad00f310068515974343845.
  selection: 'Explicit single-record selection from the three-record CoB/F420/PMP
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:coenzyme-b
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- The primary abstract and retained selected full-text passages were inspected; the
  artifact is not a complete article or original HTML. Live PMC and alternative publisher
  retrievals were unavailable. Raw kinetic traces, fit models, spectra and chromatograms
  were not independently reanalysed.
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
