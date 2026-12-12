# Independent finding review of Mo-MCD preparation scope at 7e8779c

- Review: 20261211T082527Z-mo-mcd-preparation-finding
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T08:18:30Z
- Finished UTC: 2026-12-11T08:25:27Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor preparation-scope finding requires curation: the record excludes alcohol-inhibited structures broadly while relying on the isopropanol-containing 1VLB crystal. The one bounded, author-attributed MCD association edge remains supported; no change of cofactor identity or redox assignment is established by this finding. Legacy cross-corpus relations are excluded.

## Scope And Provenance

Historical scientific reassessment of /causal_graphs and preservation of prior fields/history in data/cofactors/mo-mcd.yaml at exact pre-fix revision 7e8779c082089d356c5764e13a10ac19e7d41e7f.

Selection: Explicit single-record follow-up to the newly confirmed 1VLB preparation-scope discrepancy, issue #62.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7e8779c082089d356c5764e13a10ac19e7d41e7f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mo-mcd | data/cofactors/mo-mcd.yaml # /causal_graphs | maintained | mo-mcd causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mo-mcd | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 778.38 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:mo-mcd | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mo-mcd | Previously generated catalogue passed at ff2f0b3: 122 records, 123 pages, bound file hashes, local links and fragments valid. This is retained prior-run evidence, not a new build at the current metadata checkpoint. |
| Closed LinkML schema | passed | True | CofactorMech:mo-mcd | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:mo-mcd | All inspected inputs match the historical pin and prior scientific pin. Prior non-graph fields, events and sidecars are preserved; only review/curation metadata changed since the retained full gates. |
| Native review input inspection | passed | True | CofactorMech:mo-mcd | Native inspection captured target/context hashes; each was then independently matched against git show at the historical pin. |

## Scientific And Domain Assessments

### Cytidine dinucleotide and author-assigned oxidized local Mo reference

identity: supported. Targets: CofactorMech:mo-mcd.

CHEBI:71353 is the MoVI dioxo-hydroxo MCD reference. Whole-MCD association is established crystallographically; the 2015 authors explicitly assign the local oxidized 1VLB reference to MoVI. Water/hydroxide and PCD dictionary-name disagreements remain explicit, so no unique measured bound microstate is inferred. The 2016 archaeal comparator is also MCD and supplies no evidence for the separate Mo-MGD record.

### Edge native-association

graph: supported. Targets: CofactorMech:mo-mcd.

The single BINDS edge remains a supported protein-associated MCD scaffold observation with AUTHOR_INTERPRETATION for the combined exact-state reference. The prep wording needs correction, but the new source does not establish a different cofactor or reduced Mo state. No activity, binding constant or catalytic elementary step is claimed.

### 1VLB isopropanol preparation versus distinct polyalcohol adducts

scope: concern. Targets: CofactorMech:mo-mcd.

Context and limitation4 broadly exclude alcohol-inhibited structures despite using 1VLB. Wakagi2016 identifies an isopropanol inhibitor in that structure, consistent with official IPA ligand inventory. The 2015 native label contrasts the 1VLB reference with distinct glycerol/ethylene-glycol Mo-site adducts and must not imply a ligand-free crystal. One minor actionable finding records this discrepancy.

### Bounded association endpoint and unresolved microstate limits

completeness: supported. Targets: CofactorMech:mo-mcd.

One association edge is adequate for the declared endpoint. Whole-MCD crystallography is separated from the truncated quantum model, and the water/hydroxide, total-charge and dictionary disagreements are retained. A preparation qualification is required; additional catalytic edges are not required to cure this finding.

### Prior-field and append-only history preservation

provenance: supported. Targets: CofactorMech:mo-mcd.

The graph-bearing record bytes are unchanged from ff2f0b3. Prior non-graph fields and all original history events/sidecars are preserved relative to the pre-addition base. No source record or history was changed by this reviewer.

## Findings

### preparation-scope: 1VLB preparation exclusion obscures its bound isopropanol

minor / open / confirmed; issue key: CofactorMech-mo-mcd-1vlb-preparation-scope.

The graph context and limitation4 exclude alcohol-inhibited structures broadly while selecting 1VLB as the oxidized structural reference. The primary 2016 comparison explicitly identifies isopropanol-bound 1VLB and an isopropanol inhibitor in its active site; official 1VLB evidence also contains IPA ligands. The 2015 authors use native for their 1VLB reference while separately modeling glycerol/ethylene-glycol Mo-site adducts. The record should disclose isopropanol and narrow the exclusion to those distinct preparations. The bounded MCD association and author-assigned local oxidized model remain supported.

## Recommended Actions And Acceptance Checks

### qualify-1vlb-preparation

Through the native history transaction, identify the isopropanol-containing 1VLB crystal, qualify the source-specific native label and narrow alcohol exclusions to the distinct glycerol/ethylene-glycol Mo-site adducts. Add the edge-local 2016 preparation citation and preserve the existing chemical-state limitations.

- Context, node labels and edge statement do not imply an alcohol-free 1VLB preparation; isopropanol is disclosed with primary Figure2C/active-site evidence.
- Exclusions specify the distinct glycerol/ethylene-glycol Mo-site adducts and reduced/modified preparations without excluding the selected isopropanol-containing crystal.
- Author-attributed MoVI assignment, water/hydroxide uncertainty, PCD dictionary disagreement, and whole-MCD versus truncated quantum-model boundary remain explicit.
- All fields outside the graph and appended history remain unchanged, original history/sidecars are preserved, and native history/schema/full checks pass.
- Save a fresh pinned scientific successor review carrying the same issue_key and an exact previous_occurrences reference to this finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/7e8779c082089d356c5764e13a10ac19e7d41e7f/data/cofactors/mo-mcd.yaml; /causal_graphs and appended /curation_history event | partial | Complete record read at the pinned revision; the graph retains a broad alcohol-inhibited exclusion inconsistent with the preparation used. Other native fields/history remain unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/7e8779c082089d356c5764e13a10ac19e7d41e7f/history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official live CHEBI:71353 definition, formula and structure independently inspected; reference is specifically Mo(VI) dioxo-hydroxo MCD, not generic MCD. | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-mo-mcd-preparation-finding/pre-fix-verification.json; Exact historical input, history preservation and prior-gate byte-continuity verification | supports | Scientific record and inspected context are identical to the prior gated science pin; original non-graph fields, history events and sidecars remain preserved. |
| s0 | https://pubmed.ncbi.nlm.nih.gov/11713686/; Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. | supports | Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s1 | https://pubmed.ncbi.nlm.nih.gov/25344343/; Original primary-study metadata response. | supports | Original primary-study metadata response. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s2 | https://www.rcsb.org/structure/1VLB; Official RCSB 1VLB ligand inventory, including two IPA isopropyl-alcohol ligands; retained 2013 primary preparation context in the same response | partial | The official deposited 1VLB evidence includes isopropyl alcohol. The preparation cannot be described by an exclusion encompassing all alcohol-inhibited structures. Original artifact SHA256 and previously verified durable-local receipt remain unchanged; Drive publication pending. |
| s3 | https://doi.org/10.1007/s00775-014-1204-8; Computational methods p235, comparison of 1VLB reference with glycerol 3FAH and ethylene-glycol 3FC4; Fig3a p237 | supports | The authors call 1VLB native and assign MoVI, while distinguishing their glycerol/ethylene-glycol Mo-site adducts. This supports a source-specific reference label, not a ligand-free or all-alcohol-excluded preparation. The local metal assignment is separate from whole-MCD crystallographic association. Original artifact SHA256 unchanged; durable locally, Drive publication pending. |
| s4 | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. | supports | Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-17.log; Retained prior ff2f0b3 curator-run gate output, independently re-inspected with byte-continuity verification | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-17.log; Retained prior ff2f0b3 curator-run gate output, independently re-inspected with byte-continuity verification | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-17.log; Retained prior ff2f0b3 curator-run gate output, independently re-inspected with byte-continuity verification | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-17.log; Retained prior ff2f0b3 curator-run gate output, independently re-inspected with byte-continuity verification | context_only | Structural result is recorded separately from the scientific assessment. |
| wakagi2016 | https://doi.org/10.1371/journal.pone.0147333; Figure 2C caption; Results, Active site structure of GAOR2; DgAOR comparator 1VLB | refutes | The primary full text explicitly describes 1VLB as isopropanol-bound and places an isopropanol inhibitor in its active site. This refutes the broad preparation exclusion, not the crystallographic association of MCD or the separate 2015 author-assigned local MoVI model. Selected original rendered artifact inspected at .temp/causal-expansion-20261211/followup-gaor2016-primary.json; original, receipt object and durable local object hashes independently match. Record SHA256 45f4f78149a9e38cd57891d1be642e2eac280bba0d85a7c44fe7542fb25a1237. Drive publication pending; not claimed shared. |
| prior-review | reviews/structured/20261211T075329Z-mo-mcd-causal-independent/review.yaml; scope assessment and limitations | context_only | The earlier retained qualified pass did not explicitly identify the isopropanol preparation discrepancy. This immutable follow-up corrects that assessment and retains a formal open finding; the historical bundle is preserved. |

## Limits And Additional Notes

- This is a deliberately historical review of 7e8779c082089d356c5764e13a10ac19e7d41e7f. A later corrected working tree does not change this open observation.
- Legacy cross-corpus claims and their linked targets were not scientifically reassessed. The complete record was read for context and preservation only outside /causal_graphs.
- Primary 2016 full rendered text, 2015 author-repository rendered text and official 1VLB evidence were inspected. No independent diffraction re-refinement or QM calculation is claimed. Exact solution speciation and bound protonation remain unresolved.
- All six selected source originals are retained and registered durably locally. For the newly selected 2016 response, original, receipt and durable-object SHA256 were independently verified; Drive publication remains pending. No full text is included in this review bundle.
- Full native/schema/vendored/site gates are retained actual successes from ff2f0b3, independently re-inspected with exact scientific-byte continuity to this pin. They were not rerun for this wording finding; three native tests were skipped.
- The earlier qualified positive review is preserved. This explicit new finding corrects its preparation-scope assessment; passing mechanical checks did not establish scientific sufficiency.
- No data, code, history, Git refs or GitHub objects were changed by this reviewer. Root created issue62 and owns the correction.
- A proposed fixed private draft was independently preflighted, but it is not the input to this historical open-finding review. Formal resolution requires a separate pinned successor.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T082527Z-mo-mcd-preparation-finding
kind: record
repository: CultureBotAI/CofactorMech
title: Independent finding review of Mo-MCD preparation scope at 7e8779c
started_at: '2026-12-11T08:18:30Z'
finished_at: '2026-12-11T08:25:27Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit the scientific record. Independently
    inspected the pinned complete record, new primary 2016 comparator text, retained
    2015 primary text and official 1VLB evidence. Previously reviewed this graph;
    the new observation corrects the earlier preparation-scope assessment without
    rewriting it. The curator owns the proposed correction and issue.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 7e8779c082089d356c5764e13a10ac19e7d41e7f
  state: git_commit
  inputs:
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
  scope_note: Previously executed by the curator at ff2f0b388743834ad1b065ac90c3d4970831ab0c
    with actual exit 0 confirmed. Retained log independently re-inspected for this
    review. The current historical pin has identical scientific records, code, schema
    and history; only review/curation metadata differs. No fresh full gate is claimed.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: All 22 governed artifacts match the pinned claw revision.
  scope_note: Previously executed by the curator at ff2f0b388743834ad1b065ac90c3d4970831ab0c
    with actual exit 0 confirmed. Retained log independently re-inspected for this
    review. The current historical pin has identical scientific records, code, schema
    and history; only review/curation metadata differs. No fresh full gate is claimed.
- check_id: site
  name: Generated catalogue integrity
  command: just build-site && just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: 'Previously generated catalogue passed at ff2f0b3: 122 records, 123 pages,
    bound file hashes, local links and fragments valid. This is retained prior-run
    evidence, not a new build at the current metadata checkpoint.'
  scope_note: Previously executed by the curator at ff2f0b388743834ad1b065ac90c3d4970831ab0c
    with actual exit 0 confirmed. Retained log independently re-inspected for this
    review. The current historical pin has identical scientific records, code, schema
    and history; only review/curation metadata differs. No fresh full gate is claimed.
- check_id: schema
  name: Closed LinkML schema
  command: just validate-schema
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: Closed LinkML schemas validated.
  scope_note: Previously executed by the curator at ff2f0b388743834ad1b065ac90c3d4970831ab0c
    with actual exit 0 confirmed. Retained log independently re-inspected for this
    review. The current historical pin has identical scientific records, code, schema
    and history; only review/curation metadata differs. No fresh full gate is claimed.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-mo-mcd-preparation-finding/verify_pre_fix.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: All inspected inputs match the historical pin and prior scientific pin.
    Prior non-graph fields, events and sidecars are preserved; only review/curation
    metadata changed since the retained full gates.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
- check_id: inspect
  name: Native review input inspection
  command: uv run python scripts/record_review.py inspect --targets .temp/causal-expansion-20261211/review-batch-17/mo-mcd-targets.json
    --input src/cofactormech/schema/cofactormech.yaml --input docs/causal-graphs.md
    --input docs/record-review-profile.md --input data/provenance/seed_sources.json
    --input history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  summary: Native inspection captured target/context hashes; each was then independently
    matched against git show at the historical pin.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7e8779c082089d356c5764e13a10ac19e7d41e7f/data/cofactors/mo-mcd.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T08:25:10Z'
  support: partial
  summary: Complete record read at the pinned revision; the graph retains a broad
    alcohol-inhibited exclusion inconsistent with the preparation used. Other native
    fields/history remain unchanged.
  snapshot_sha256: 8aed628b507d9fa4ec2c4609b7b1db71ba835662aefe6e1ee7309fd428463aa8
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/7e8779c082089d356c5764e13a10ac19e7d41e7f/history/records/mo-mcd/2026-12-11T073837Z-codex-causal-curator-1f4f99.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T08:25:10Z'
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
  reference: .temp/causal-expansion-20261211/review-mo-mcd-preparation-finding/pre-fix-verification.json
  locator: Exact historical input, history preservation and prior-gate byte-continuity
    verification
  accessed_at: '2026-12-11T08:25:10Z'
  support: supports
  summary: Scientific record and inspected context are identical to the prior gated
    science pin; original non-graph fields, history events and sidecars remain preserved.
  snapshot_sha256: 4b2f0c97aecfbc8dc3fcb83789b4624a340d3795fc6d371dd39bc58a99440efe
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
  locator: Official RCSB 1VLB ligand inventory, including two IPA isopropyl-alcohol
    ligands; retained 2013 primary preparation context in the same response
  accessed_at: '2026-12-11T08:25:10Z'
  support: partial
  summary: The official deposited 1VLB evidence includes isopropyl alcohol. The preparation
    cannot be described by an exclusion encompassing all alcohol-inhibited structures.
    Original artifact SHA256 and previously verified durable-local receipt remain
    unchanged; Drive publication pending.
  snapshot_sha256: 25f092e7cf9e044d34b489223d34cf5b013607fe649b7691e15edb85f45c886a
- evidence_id: s3
  kind: primary_source
  reference: https://doi.org/10.1007/s00775-014-1204-8
  locator: Computational methods p235, comparison of 1VLB reference with glycerol
    3FAH and ethylene-glycol 3FC4; Fig3a p237
  accessed_at: '2026-12-11T08:25:10Z'
  support: supports
  summary: The authors call 1VLB native and assign MoVI, while distinguishing their
    glycerol/ethylene-glycol Mo-site adducts. This supports a source-specific reference
    label, not a ligand-free or all-alcohol-excluded preparation. The local metal
    assignment is separate from whole-MCD crystallographic association. Original artifact
    SHA256 unchanged; durable locally, Drive publication pending.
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
  locator: Retained prior ff2f0b3 curator-run gate output, independently re-inspected
    with byte-continuity verification
  accessed_at: '2026-12-11T08:25:10Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 5d3dbc61741edf147064fd5933a0b329833f77ca61162dde8668ced0dd831265
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-17.log
  locator: Retained prior ff2f0b3 curator-run gate output, independently re-inspected
    with byte-continuity verification
  accessed_at: '2026-12-11T08:25:10Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-17.log
  locator: Retained prior ff2f0b3 curator-run gate output, independently re-inspected
    with byte-continuity verification
  accessed_at: '2026-12-11T08:25:10Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-17.log
  locator: Retained prior ff2f0b3 curator-run gate output, independently re-inspected
    with byte-continuity verification
  accessed_at: '2026-12-11T08:25:10Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
- evidence_id: wakagi2016
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0147333
  locator: Figure 2C caption; Results, Active site structure of GAOR2; DgAOR comparator
    1VLB
  accessed_at: '2026-12-11T08:25:10Z'
  support: refutes
  summary: The primary full text explicitly describes 1VLB as isopropanol-bound and
    places an isopropanol inhibitor in its active site. This refutes the broad preparation
    exclusion, not the crystallographic association of MCD or the separate 2015 author-assigned
    local MoVI model. Selected original rendered artifact inspected at .temp/causal-expansion-20261211/followup-gaor2016-primary.json;
    original, receipt object and durable local object hashes independently match.
    Record SHA256 45f4f78149a9e38cd57891d1be642e2eac280bba0d85a7c44fe7542fb25a1237.
    Drive publication pending; not claimed shared.
  snapshot_sha256: 3a7fa7aba967a0d5bce3133b5aab3ab2300e3c7173756fefe43ce7088e6b250f
- evidence_id: prior-review
  kind: prior_review
  reference: reviews/structured/20261211T075329Z-mo-mcd-causal-independent/review.yaml
  locator: scope assessment and limitations
  accessed_at: '2026-12-11T08:25:10Z'
  support: context_only
  summary: The earlier retained qualified pass did not explicitly identify the isopropanol
    preparation discrepancy. This immutable follow-up corrects that assessment and
    retains a formal open finding; the historical bundle is preserved.
  snapshot_sha256: e7fa8857be4c664a0bf8140f589bc406cef225c415f4fddc31131490c0d30ee0
assessments:
- assessment_id: identity
  area: identity
  topic: Cytidine dinucleotide and author-assigned oxidized local Mo reference
  outcome: supported
  summary: CHEBI:71353 is the MoVI dioxo-hydroxo MCD reference. Whole-MCD association
    is established crystallographically; the 2015 authors explicitly assign the local
    oxidized 1VLB reference to MoVI. Water/hydroxide and PCD dictionary-name disagreements
    remain explicit, so no unique measured bound microstate is inferred. The 2016
    archaeal comparator is also MCD and supplies no evidence for the separate Mo-MGD
    record.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - s0
  - s2
  - s3
  - s4
  - wakagi2016
- assessment_id: association
  area: graph
  topic: Edge native-association
  outcome: supported
  summary: The single BINDS edge remains a supported protein-associated MCD scaffold
    observation with AUTHOR_INTERPRETATION for the combined exact-state reference.
    The prep wording needs correction, but the new source does not establish a different
    cofactor or reduced Mo state. No activity, binding constant or catalytic elementary
    step is claimed.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - s0
  - s2
  - s3
  - wakagi2016
- assessment_id: preparation
  area: scope
  topic: 1VLB isopropanol preparation versus distinct polyalcohol adducts
  outcome: concern
  summary: Context and limitation4 broadly exclude alcohol-inhibited structures despite
    using 1VLB. Wakagi2016 identifies an isopropanol inhibitor in that structure,
    consistent with official IPA ligand inventory. The 2015 native label contrasts
    the 1VLB reference with distinct glycerol/ethylene-glycol Mo-site adducts and
    must not imply a ligand-free crystal. One minor actionable finding records this
    discrepancy.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - s2
  - s3
  - wakagi2016
- assessment_id: sufficiency
  area: completeness
  topic: Bounded association endpoint and unresolved microstate limits
  outcome: supported
  summary: One association edge is adequate for the declared endpoint. Whole-MCD crystallography
    is separated from the truncated quantum model, and the water/hydroxide, total-charge
    and dictionary disagreements are retained. A preparation qualification is required;
    additional catalytic edges are not required to cure this finding.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - s0
  - s2
  - s3
- assessment_id: history
  area: provenance
  topic: Prior-field and append-only history preservation
  outcome: supported
  summary: The graph-bearing record bytes are unchanged from ff2f0b3. Prior non-graph
    fields and all original history events/sidecars are preserved relative to the
    pre-addition base. No source record or history was changed by this reviewer.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - history
  - pin
findings:
- finding_id: preparation-scope
  issue_key: CofactorMech-mo-mcd-1vlb-preparation-scope
  category: scope
  severity: minor
  status: open
  certainty: confirmed
  title: 1VLB preparation exclusion obscures its bound isopropanol
  description: The graph context and limitation4 exclude alcohol-inhibited structures
    broadly while selecting 1VLB as the oxidized structural reference. The primary
    2016 comparison explicitly identifies isopropanol-bound 1VLB and an isopropanol
    inhibitor in its active site; official 1VLB evidence also contains IPA ligands.
    The 2015 authors use native for their 1VLB reference while separately modeling
    glycerol/ethylene-glycol Mo-site adducts. The record should disclose isopropanol
    and narrow the exclusion to those distinct preparations. The bounded MCD association
    and author-assigned local oxidized model remain supported.
  target_ids:
  - CofactorMech:mo-mcd
  field_paths:
  - /causal_graphs/0/context
  - /causal_graphs/0/limitations/4
  - /causal_graphs/0/nodes/0/label
  - /causal_graphs/0/nodes/1/label
  - /causal_graphs/0/edges/0/statement
  evidence_ids:
  - record
  - s2
  - s3
  - wakagi2016
  rule_id: docs/record-review-profile.md:chemical-identity-and-context; docs/causal-graphs.md:bounded-evidence
  native_severity: minor preparation-scope wording
  normalization_reason: A bounded non-blocking wording discrepancy about the selected
    preparation. The evidence still supports MCD association and does not demonstrate
    wrong cofactor identity or reverse the source-attributed MoVI model; therefore
    this is not a blocker or major identity finding.
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-mcd.yaml
    role: maintained scientific record
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/62
actions:
- action_id: qualify-1vlb-preparation
  description: Through the native history transaction, identify the isopropanol-containing
    1VLB crystal, qualify the source-specific native label and narrow alcohol exclusions
    to the distinct glycerol/ethylene-glycol Mo-site adducts. Add the edge-local 2016
    preparation citation and preserve the existing chemical-state limitations.
  finding_ids:
  - preparation-scope
  target_ids:
  - CofactorMech:mo-mcd
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-mcd.yaml
    role: maintained scientific record
  acceptance_checks:
  - Context, node labels and edge statement do not imply an alcohol-free 1VLB preparation;
    isopropanol is disclosed with primary Figure2C/active-site evidence.
  - Exclusions specify the distinct glycerol/ethylene-glycol Mo-site adducts and reduced/modified
    preparations without excluding the selected isopropanol-containing crystal.
  - Author-attributed MoVI assignment, water/hydroxide uncertainty, PCD dictionary
    disagreement, and whole-MCD versus truncated quantum-model boundary remain explicit.
  - All fields outside the graph and appended history remain unchanged, original history/sidecars
    are preserved, and native history/schema/full checks pass.
  - Save a fresh pinned scientific successor review carrying the same issue_key and
    an exact previous_occurrences reference to this finding.
summary: 'One confirmed minor preparation-scope finding requires curation: the record
  excludes alcohol-inhibited structures broadly while relying on the isopropanol-containing
  1VLB crystal. The one bounded, author-attributed MCD association edge remains supported;
  no change of cofactor identity or redox assignment is established by this finding.
  Legacy cross-corpus relations are excluded.'
scope:
  description: Historical scientific reassessment of /causal_graphs and preservation
    of prior fields/history in data/cofactors/mo-mcd.yaml at exact pre-fix revision
    7e8779c082089d356c5764e13a10ac19e7d41e7f.
  selection: 'Explicit single-record follow-up to the newly confirmed 1VLB preparation-scope
    discrepancy, issue #62.'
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
- This is a deliberately historical review of 7e8779c082089d356c5764e13a10ac19e7d41e7f.
  A later corrected working tree does not change this open observation.
- Legacy cross-corpus claims and their linked targets were not scientifically reassessed.
  The complete record was read for context and preservation only outside /causal_graphs.
- Primary 2016 full rendered text, 2015 author-repository rendered text and official
  1VLB evidence were inspected. No independent diffraction re-refinement or QM calculation
  is claimed. Exact solution speciation and bound protonation remain unresolved.
- All six selected source originals are retained and registered durably locally. For
  the newly selected 2016 response, original, receipt and durable-object SHA256 were
  independently verified; Drive publication remains pending. No full text is included
  in this review bundle.
- Full native/schema/vendored/site gates are retained actual successes from ff2f0b3,
  independently re-inspected with exact scientific-byte continuity to this pin. They
  were not rerun for this wording finding; three native tests were skipped.
- The earlier qualified positive review is preserved. This explicit new finding corrects
  its preparation-scope assessment; passing mechanical checks did not establish scientific
  sufficiency.
notes:
- No data, code, history, Git refs or GitHub objects were changed by this reviewer.
  Root created issue62 and owns the correction.
- A proposed fixed private draft was independently preflighted, but it is not the
  input to this historical open-finding review. Formal resolution requires a separate
  pinned successor.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
- https://github.com/CultureBotAI/CofactorMech/issues/62
native_verdict: minor_preparation_scope_correction_required
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T075329Z-mo-mcd-causal-independent
  relationship: Newly identified preparation-scope finding corrects the earlier positive
    scope assessment; earlier immutable review preserved.
```
