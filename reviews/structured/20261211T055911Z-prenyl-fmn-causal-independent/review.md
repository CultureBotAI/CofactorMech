# Independent review of prenyl-fmn graph additions at 758eadb

- Review: 20261211T055911Z-prenyl-fmn-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:50:05Z
- Finished UTC: 2026-12-11T05:59:11Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/prenyl-fmn.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 758eadb77c40cb92d45affc0a38975ecdfade3a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:prenyl-fmn | data/cofactors/prenyl-fmn.yaml # /causal_graphs | maintained | prenyl-fmn causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:prenyl-fmn | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 548.29 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:prenyl-fmn | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:prenyl-fmn | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:prenyl-fmn | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:prenyl-fmn | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:prenyl-fmn.

Live CHEBI:87749 identifies the oxidized N5-iminium prenyl-FMN reference scaffold. The primary yeast deposition 4ZAC explicitly assigns iminium cofactor; ligand 4LU differs by a proton from the ChEBI reference. The graph's scaffold-level identity and explicit unresolved phosphate protonation avoid equating these complete charge states or confusing reduced prFMNH2 with active iminium.

### Edge bound-iminium-cofactor

graph: supported. Targets: CofactorMech:prenyl-fmn.

Yeast cofactor electron density in Extended Data Figure 3/Table 1 and the primary 4ZAC deposition support iminium-prFMN association with S. cerevisiae Fdc1. The A. niger ketimine/iminium comparisons are not substituted as direct evidence for the yeast site.

### Edge cinnamate-decarboxylation

graph: supported. Targets: CofactorMech:prenyl-fmn.

Extended Data Figure 2 directly reports steady-state cinnamate decarboxylation by yeast Fdc1 coexpressed with E. coli UbiX. This supports the conditional CATALYZES edge while keeping solution activity separate from crystal binding and excluding the proposed cycloaddition sequence as an observed intermediate chain.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:prenyl-fmn.

The graph refers to recombinant S. cerevisiae Fdc1 and E. coli UbiX coexpression. Weak FMN-associated activity without UbiX, fungal species comparisons and alternate oxidized-cofactor forms remain qualified.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:prenyl-fmn.

The structure and separate activity experiment support two bounded endpoints. Binding alone is not sufficient for catalysis, and no elementary 1,3-dipolar cycloaddition edge is needed or justified by the present direct claims.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:prenyl-fmn.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/prenyl-fmn.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/prenyl-fmn/2026-12-11T054807Z-codex-causal-curator-85126d.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:87749; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json; results entry for prenyl-fmn | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid26083754 | https://pubmed.ncbi.nlm.nih.gov/26083754/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | UbiD/Fdc1 contains a prenylated flavin scaffold, with oxidized iminium/ketimine forms distinguished from reduced cofactor. A proposed cycloaddition mechanism is not a fully observed elementary reaction sequence. |
| prfmn-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC4988494/; Rendered abstract, Methods and Extended Data Figures 2-3 / Table 1; main Results narrative absent | supports | S. cerevisiae Fdc1 coexpressed with E. coli UbiX has cinnamate decarboxylation kinetics. Extended data separately document yeast cofactor electron density and structure 4ZAC. A. niger structures and kinetics are not substituted for yeast measurements. |
| pdb4zac | https://www.rcsb.org/structure/4ZAC; Primary deposition title, source organism, expression system, mutation status, resolution and ligand 4LU; DOI 10.2210/pdb4ZAC/pdb | supports | The primary deposition explicitly identifies S. cerevisiae Fdc1 with prenylated flavin in the iminium form, at 1.65 angstrom with no mutations. Its ligand formula differs by a proton from the ChEBI reference, reinforcing the graph's scaffold-level protonation qualification. |
| native-gate | .temp/causal-expansion-20261211/check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract, rendered Methods/extended-data captions/tables and the primary 4ZAC deposition were inspected. Main Results narrative is absent from the saved extraction. PDB metadata were read live without a newly downloaded coordinate artifact; diffraction and mechanistic intermediates were not reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending local receipts matched at the scientific pin; the subsequently completed PMID 21871890 receipt verifies the original object hash and durable local registration. The pinned manifest correctly reports its workflow as in progress and contains no invented registration hash. All 14 now have verified durable local receipts with Drive publication pending, not successful sharing. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T055911Z-prenyl-fmn-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of prenyl-fmn graph additions at 758eadb
started_at: '2026-12-11T05:50:05Z'
finished_at: '2026-12-11T05:59:11Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them, including a recommendation to name the separate FMN-threonine peptide-residue
    identifier; the curator made that clarification. The reviewer made no record edits.
    Final immutable record bytes, primary evidence, identities, graph scope and history
    were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 758eadb77c40cb92d45affc0a38975ecdfade3a1
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-12.yaml
    sha256: e5c710f96e3e7a60ccedee3e771194ab6d4e1033c1d2de126ce077dd81968fb9
    role: context
  - path: data/cofactors/prenyl-fmn.yaml
    sha256: 4e19b492d8065529d12990a63999902ec6dc3830ec695b26336a50ef904e277d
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
  - path: history/records/prenyl-fmn/2026-12-11T054807Z-codex-causal-curator-85126d.yaml
    sha256: 11e698b8561bf7498fd9133b29339e70cc04f7ef0f0b9227895adf70bc345fd4
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:prenyl-fmn
  path: data/cofactors/prenyl-fmn.yaml
  label: prenyl-fmn causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/prenyl-fmn.yaml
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
  - CofactorMech:prenyl-fmn
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 548.29 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:prenyl-fmn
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
  - CofactorMech:prenyl-fmn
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
  - CofactorMech:prenyl-fmn
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-12/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:prenyl-fmn
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/prenyl-fmn.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 4e19b492d8065529d12990a63999902ec6dc3830ec695b26336a50ef904e277d
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/prenyl-fmn/2026-12-11T054807Z-codex-causal-curator-85126d.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 11e698b8561bf7498fd9133b29339e70cc04f7ef0f0b9227895adf70bc345fd4
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:87749
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json
  locator: results entry for prenyl-fmn
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: a0e4846c00ce0e14c590957c1aa811432a88ad85e6c9b583cc8aaad0796befa5
- evidence_id: pmid26083754
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26083754/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: UbiD/Fdc1 contains a prenylated flavin scaffold, with oxidized iminium/ketimine
    forms distinguished from reduced cofactor. A proposed cycloaddition mechanism
    is not a fully observed elementary reaction sequence.
  snapshot_sha256: 0ccf8a3210cd2600b4ccbba844f99e2f18936cb73d58b0733573c39980ada546
- evidence_id: prfmn-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4988494/
  locator: Rendered abstract, Methods and Extended Data Figures 2-3 / Table 1; main
    Results narrative absent
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: S. cerevisiae Fdc1 coexpressed with E. coli UbiX has cinnamate decarboxylation
    kinetics. Extended data separately document yeast cofactor electron density and
    structure 4ZAC. A. niger structures and kinetics are not substituted for yeast
    measurements.
  snapshot_sha256: 27c866b9a9657e1db890f72b0aa39bfd74c945db95fe92676ddf7e9266ae2a66
- evidence_id: pdb4zac
  kind: primary_source
  reference: https://www.rcsb.org/structure/4ZAC
  locator: Primary deposition title, source organism, expression system, mutation
    status, resolution and ligand 4LU; DOI 10.2210/pdb4ZAC/pdb
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: The primary deposition explicitly identifies S. cerevisiae Fdc1 with prenylated
    flavin in the iminium form, at 1.65 angstrom with no mutations. Its ligand formula
    differs by a proton from the ChEBI reference, reinforcing the graph's scaffold-level
    protonation qualification.
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 5ee141be86ae42e86494a3a51b5b3047861a620e25d1b444b02786232a586ae8
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-12.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T05:59:11Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: Live CHEBI:87749 identifies the oxidized N5-iminium prenyl-FMN reference
    scaffold. The primary yeast deposition 4ZAC explicitly assigns iminium cofactor;
    ligand 4LU differs by a proton from the ChEBI reference. The graph's scaffold-level
    identity and explicit unresolved phosphate protonation avoid equating these complete
    charge states or confusing reduced prFMNH2 with active iminium.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - chemical
  - record
  - pdb4zac
- assessment_id: bound-iminium-cofactor
  area: graph
  topic: Edge bound-iminium-cofactor
  outcome: supported
  summary: Yeast cofactor electron density in Extended Data Figure 3/Table 1 and the
    primary 4ZAC deposition support iminium-prFMN association with S. cerevisiae Fdc1.
    The A. niger ketimine/iminium comparisons are not substituted as direct evidence
    for the yeast site.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - pmid26083754
  - prfmn-text
  - pdb4zac
  - record
- assessment_id: cinnamate-decarboxylation
  area: graph
  topic: Edge cinnamate-decarboxylation
  outcome: supported
  summary: Extended Data Figure 2 directly reports steady-state cinnamate decarboxylation
    by yeast Fdc1 coexpressed with E. coli UbiX. This supports the conditional CATALYZES
    edge while keeping solution activity separate from crystal binding and excluding
    the proposed cycloaddition sequence as an observed intermediate chain.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - prfmn-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The graph refers to recombinant S. cerevisiae Fdc1 and E. coli UbiX coexpression.
    Weak FMN-associated activity without UbiX, fungal species comparisons and alternate
    oxidized-cofactor forms remain qualified.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - pmid26083754
  - prfmn-text
  - pdb4zac
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The structure and separate activity experiment support two bounded endpoints.
    Binding alone is not sufficient for catalysis, and no elementary 1,3-dipolar cycloaddition
    edge is needed or justified by the present direct claims.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - pmid26083754
  - prfmn-text
  - pdb4zac
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:prenyl-fmn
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
    history in data/cofactors/prenyl-fmn.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:prenyl-fmn
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract, rendered Methods/extended-data captions/tables and the primary
  4ZAC deposition were inspected. Main Results narrative is absent from the saved
  extraction. PDB metadata were read live without a newly downloaded coordinate artifact;
  diffraction and mechanistic intermediates were not reanalyzed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 14 selected source artifact hashes match the pinned manifest. Thirteen pending
  local receipts matched at the scientific pin; the subsequently completed PMID 21871890
  receipt verifies the original object hash and durable local registration. The pinned
  manifest correctly reports its workflow as in progress and contains no invented
  registration hash. All 14 now have verified durable local receipts with Drive publication
  pending, not successful sharing. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
