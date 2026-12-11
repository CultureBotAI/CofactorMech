# Independent review of mo-mcd graph additions at ff2f0b3

- Review: 20261211T075329Z-mo-mcd-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:39:47Z
- Finished UTC: 2026-12-11T07:53:29Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/mo-mcd.yaml at exact revision ff2f0b388743834ad1b065ac90c3d4970831ab0c.

Selection: Explicit single-record selection from the single-record Mo-MCD native AOR tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ff2f0b388743834ad1b065ac90c3d4970831ab0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mo-mcd | data/cofactors/mo-mcd.yaml # /causal_graphs | maintained | mo-mcd causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mo-mcd | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 778.38 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mo-mcd | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mo-mcd | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:mo-mcd | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mo-mcd | The single input set matches the immutable pin. One graph and one edge were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:mo-mcd.

CHEBI:71353 specifically represents a cytidine-dinucleotide dithiolene scaffold with Mo(VI), two oxo ligands and hydroxo. PMID11713686 establishes native oxidized DgAOR with tetrahydropterin MCD, while the 2015 primary Computational Methods explicitly assign native 1VLB to Mo(VI) with two oxo and hydroxo/OHx ligands. This is affirmative source-attributed identity support, rather than a ligand-set inference from generic MCD degradation products. The older water preference and the CCD PCD Mo(V) dioxo-aqua name are disclosed rather than silently equated with a unique measured microstate.

### Edge native-association

graph: supported. Targets: CofactorMech:mo-mcd.

The 1.28 A native D. gigas structure directly establishes protein-associated MCD. The 2015 primary text p235 and Fig3a caption p237 distinguish the native Mo(VI) reference from reduced Mo(V) EPR species and explicitly use the dioxo-hydroxo local assignment. AUTHOR_INTERPRETATION is appropriate for the combined exact-state association. The graph does not claim that the dictionary name or a reduced EPR signal directly measures the native reference state.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:mo-mcd.

Native oxidized D. gigas AOR is the selected preparation. Dithionite-reduced, polyalcohol-inhibited, peroxide-soaked, activated and pyranopterin-oxidized preparations are excluded from exact-state support. Whole-MCD identity comes from crystallography: the later QM/MM model removes the cytidine-dinucleotide tail and supplies a local metal reference assignment. The graph explicitly states that separation.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:mo-mcd.

One source-attributed scaffold-association edge is sufficient for the declared endpoint. Exact water/hydroxide occupancy, phosphate protonation and total cofactor charge remain unresolved, and the source disagreement is visible. Binding constants, intraprotein electron-transfer rates and elementary aldehyde-hydroxylation chemistry are neither implied nor needed. This review does not rehabilitate the rejected generic MocA-product argument or extend the verdict to sulfurated XO-family cofactors.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:mo-mcd.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ff2f0b388743834ad1b065ac90c3d4970831ab0c/data/cofactors/mo-mcd.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/ff2f0b388743834ad1b065ac90c3d4970831ab0c/history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official live CHEBI:71353 definition, formula and structure independently inspected; reference is specifically Mo(VI) dioxo-hydroxo MCD, not generic MCD. | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-17/pin-and-history.json; results entry for mo-mcd | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| s0 | https://pubmed.ncbi.nlm.nih.gov/11713686/; Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. | supports | Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s1 | https://pubmed.ncbi.nlm.nih.gov/25344343/; Original primary-study metadata response. | supports | Original primary-study metadata response. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s2 | https://www.rcsb.org/structure/1VLB; Official native structure1VLB and primary2013 context; modified2013 preparations excluded from exact-state edge. | supports | Official native structure1VLB and primary2013 context; modified2013 preparations excluded from exact-state edge. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s3 | https://doi.org/10.1007/s00775-014-1204-8; Primary author-repository full text; Methods p235 and Figure3a p237 distinguish nativeMoVI from reducedMoV and specify twooxo+OHx. | supports | Primary author-repository full text; Methods p235 and Figure3a p237 distinguish nativeMoVI from reducedMoV and specify twooxo+OHx. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s4 | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. | supports | Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-17.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-17.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-17.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-17.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary PMID11713686 abstract, primary PMID25344343 metadata and the complete author-repository article rendered through the extraction provider were inspected, including Computational Methods p235, Results and Fig3a caption p237. Official 1VLB version1.4 (2026-08-12) and ChEBI were read. Primary 2013 rendered text was inspected for context and preparation exclusions; it is not used to substitute modified states. Direct opening of the 2015 PDF failed, so original page images, raw EPR spectra, diffraction and independent QM calculations are not claimed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All five selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Metadata abstracts, rendered primary text and official database response artifacts are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T075329Z-mo-mcd-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of mo-mcd graph additions at ff2f0b3
started_at: '2026-12-11T07:39:47Z'
finished_at: '2026-12-11T07:53:29Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit these records or graphs. Provided an
    independent scientific preflight of the private drafts before the curator applied
    them. The reviewer made no record edits. Final immutable record bytes, primary
    evidence, identities, graph scope and history were independently inspected.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: ff2f0b388743834ad1b065ac90c3d4970831ab0c
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-17.yaml
    sha256: 21d2ffde17155ef27596372af592a8ad4895404fbff8d002db321bb6b57acada
    role: context
  - path: data/cofactors/mo-mcd.yaml
    sha256: 8aed628b507d9fa4ec2c4609b7b1db71ba835662aefe6e1ee7309fd428463aa8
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
  - path: history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml
    sha256: 285a859d385ab26e254bb40c5c4cdbccb19e45be48b329d1a8ea9356ff7a921b
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:mo-mcd
  path: data/cofactors/mo-mcd.yaml
  kind: maintained
  label: mo-mcd causal-graph additions
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-mcd.yaml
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
  - CofactorMech:mo-mcd
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 778.38 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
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
  - CofactorMech:mo-mcd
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
  - CofactorMech:mo-mcd
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-17/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: The single input set matches the immutable pin. One graph and one edge
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ff2f0b388743834ad1b065ac90c3d4970831ab0c/data/cofactors/mo-mcd.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 8aed628b507d9fa4ec2c4609b7b1db71ba835662aefe6e1ee7309fd428463aa8
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ff2f0b388743834ad1b065ac90c3d4970831ab0c/history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 285a859d385ab26e254bb40c5c4cdbccb19e45be48b329d1a8ea9356ff7a921b
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71353
  locator: Official live CHEBI:71353 definition, formula and structure independently
    inspected; reference is specifically Mo(VI) dioxo-hydroxo MCD, not generic MCD.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-17/pin-and-history.json
  locator: results entry for mo-mcd
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 9785ce2eed1ef24bf320fc53963599146dd566fa5b05a4064590eeb25637eceb
- evidence_id: s0
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11713686/
  locator: Primary oxidized DgAOR crystal-study metadata and abstract, including water
    preference.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Primary oxidized DgAOR crystal-study metadata and abstract, including water
    preference. Exact original hash, receipt and durable local object independently
    verified; Drive publication pending.
  snapshot_sha256: 81f801662ccbbde78667b0bfc3ae376ec3a34934b19b9a6b7b7f908971af502c
- evidence_id: s1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/25344343/
  locator: Original primary-study metadata response.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Original primary-study metadata response. Exact original hash, receipt
    and durable local object independently verified; Drive publication pending.
  snapshot_sha256: a0ada8b91b9d8a4a1e93c7fb9f2ee5622ccbf11531e7ea3447a5d864a383d228
- evidence_id: s2
  kind: database
  reference: https://www.rcsb.org/structure/1VLB
  locator: Official native structure1VLB and primary2013 context; modified2013 preparations
    excluded from exact-state edge.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Official native structure1VLB and primary2013 context; modified2013 preparations
    excluded from exact-state edge. Exact original hash, receipt and durable local
    object independently verified; Drive publication pending.
  snapshot_sha256: 25f092e7cf9e044d34b489223d34cf5b013607fe649b7691e15edb85f45c886a
- evidence_id: s3
  kind: primary_source
  reference: https://doi.org/10.1007/s00775-014-1204-8
  locator: Primary author-repository full text; Methods p235 and Figure3a p237 distinguish
    nativeMoVI from reducedMoV and specify twooxo+OHx.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Primary author-repository full text; Methods p235 and Figure3a p237 distinguish
    nativeMoVI from reducedMoV and specify twooxo+OHx. Exact original hash, receipt
    and durable local object independently verified; Drive publication pending.
  snapshot_sha256: 47f84d29bb04e82202b729bea8c0147d10ffabb8c7e60e6c7c4bd7e93cac5664
- evidence_id: s4
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71353
  locator: Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused
    inthisbatch.
  accessed_at: '2026-12-11T07:53:29Z'
  support: supports
  summary: Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused
    inthisbatch. Exact original hash, receipt and durable local object independently
    verified; Drive publication pending.
  snapshot_sha256: 76273d5715d1132627a0f808ff46c4c4485fe91533c1e86919a9a172806a2826
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-17.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:53:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 5d3dbc61741edf147064fd5933a0b329833f77ca61162dde8668ced0dd831265
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-17.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:53:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-17.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:53:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-17.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:53:29Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:71353 specifically represents a cytidine-dinucleotide dithiolene
    scaffold with Mo(VI), two oxo ligands and hydroxo. PMID11713686 establishes native
    oxidized DgAOR with tetrahydropterin MCD, while the 2015 primary Computational
    Methods explicitly assign native 1VLB to Mo(VI) with two oxo and hydroxo/OHx ligands.
    This is affirmative source-attributed identity support, rather than a ligand-set
    inference from generic MCD degradation products. The older water preference and
    the CCD PCD Mo(V) dioxo-aqua name are disclosed rather than silently equated with
    a unique measured microstate.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - chemical
  - record
  - s2
  - s4
- assessment_id: native-association
  area: graph
  topic: Edge native-association
  outcome: supported
  summary: The 1.28 A native D. gigas structure directly establishes protein-associated
    MCD. The 2015 primary text p235 and Fig3a caption p237 distinguish the native
    Mo(VI) reference from reduced Mo(V) EPR species and explicitly use the dioxo-hydroxo
    local assignment. AUTHOR_INTERPRETATION is appropriate for the combined exact-state
    association. The graph does not claim that the dictionary name or a reduced EPR
    signal directly measures the native reference state.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - s0
  - s2
  - s3
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: 'Native oxidized D. gigas AOR is the selected preparation. Dithionite-reduced,
    polyalcohol-inhibited, peroxide-soaked, activated and pyranopterin-oxidized preparations
    are excluded from exact-state support. Whole-MCD identity comes from crystallography:
    the later QM/MM model removes the cytidine-dinucleotide tail and supplies a local
    metal reference assignment. The graph explicitly states that separation.'
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - s0
  - s1
  - s2
  - s3
  - s4
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One source-attributed scaffold-association edge is sufficient for the declared
    endpoint. Exact water/hydroxide occupancy, phosphate protonation and total cofactor
    charge remain unresolved, and the source disagreement is visible. Binding constants,
    intraprotein electron-transfer rates and elementary aldehyde-hydroxylation chemistry
    are neither implied nor needed. This review does not rehabilitate the rejected
    generic MocA-product argument or extend the verdict to sulfurated XO-family cofactors.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - s0
  - s1
  - s2
  - s3
  - s4
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:mo-mcd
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
    history in data/cofactors/mo-mcd.yaml at exact revision ff2f0b388743834ad1b065ac90c3d4970831ab0c.
  selection: 'Explicit single-record selection from the single-record Mo-MCD native
    AOR tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:mo-mcd
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary PMID11713686 abstract, primary PMID25344343 metadata and the complete author-repository
  article rendered through the extraction provider were inspected, including Computational
  Methods p235, Results and Fig3a caption p237. Official 1VLB version1.4 (2026-08-12)
  and ChEBI were read. Primary 2013 rendered text was inspected for context and preparation
  exclusions; it is not used to substitute modified states. Direct opening of the
  2015 PDF failed, so original page images, raw EPR spectra, diffraction and independent
  QM calculations are not claimed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All five selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Metadata abstracts,
  rendered primary text and official database response artifacts are distinguished
  by access scope. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
