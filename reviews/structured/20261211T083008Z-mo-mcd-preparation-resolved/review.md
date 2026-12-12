# Independent resolution review of the Mo-MCD preparation correction at 2f9b2bd

- Review: 20261211T083008Z-mo-mcd-preparation-resolved
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T08:26:19Z
- Finished UTC: 2026-12-11T08:30:08Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected graph accurately identifies the isopropanol-containing 1VLB preparation and distinguishes the separate glycerol/ethylene-glycol Mo-site adducts. The one bounded author-attributed MCD association edge is supported with explicit redox/protonation/model limitations. Issue62 preparation-scope finding is resolved through an exact previous-occurrence link; no additional confirmed finding in this scope.

## Scope And Provenance

Scientific review of the complete corrected /causal_graphs and append-only history in data/cofactors/mo-mcd.yaml at immutable revision 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b; legacy cross-corpus assertions excluded.

Selection: Explicit single-record successor to the formal issue 62 preparation-scope finding.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:mo-mcd | data/cofactors/mo-mcd.yaml # /causal_graphs | maintained | mo-mcd causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:mo-mcd | Native corpus/source validation and lint passed; 300 tests passed and 3 skipped in578.42 seconds. Structural validation is not scientific evidence. |
| Closed LinkML schema | passed | True | CofactorMech:mo-mcd | Closed LinkML schemas validated. |
| Initial governed artifact fetch attempt | failed | False | CofactorMech:mo-mcd | Initial fetch of canonical check_vendored_sync.sh timed out. The retained failed attempt is superseded by the successful required retry, with no governed payload or code change. |
| Pinned governance payload successful retry | passed | True | CofactorMech:mo-mcd | Retry succeeded: all 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:mo-mcd | Build/check succeeded with 122 records and 123 pages; bound file hashes, local links and fragments valid. |
| Independent exact input, source and append-only history verification | passed | True | CofactorMech:mo-mcd | Native inspection hashes match the immutable pin. Corrected graph equals preflighted draft; earlier fields/history/sidecars, graph and edge IDs and original evidence are preserved. All 6 source originals, receipts and durable object hashes match. |

## Scientific And Domain Assessments

### Cytidine dinucleotide and author-assigned oxidized local Mo reference

identity: supported. Targets: CofactorMech:mo-mcd.

CHEBI:71353 is the MoVI dioxo-hydroxo MCD reference. Whole-MCD association is established crystallographically; the 2015 authors explicitly assign the local oxidized 1VLB reference to MoVI. Water/hydroxide and PCD dictionary-name disagreements remain explicit, so no unique measured bound microstate is inferred. The 2016 archaeal comparator is also MCD and supplies no evidence for the separate Mo-MGD record.

### Edge native-association

graph: supported. Targets: CofactorMech:mo-mcd.

The corrected BINDS edge explicitly refers to DgAOR in the isopropanol-containing 1VLB crystal. Whole-MCD association is directly structural, while AUTHOR_INTERPRETATION correctly marks the combined local MoVI-hydroxo reference assignment. No activity, binding constant or elementary catalytic step is claimed.

### 1VLB isopropanol preparation versus distinct polyalcohol adducts

scope: supported. Targets: CofactorMech:mo-mcd.

The exact corrected input discloses isopropanol in 1VLB, qualifies the 2015 native terminology and excludes only distinct glycerol/ethylene-glycol Mo-site adducts together with the stated reduced/modified preparations. Context, labels, edge statement and local2016 evidence agree. The confirmed preparation-scope finding is resolved.

### Bounded association endpoint and unresolved microstate limits

completeness: supported. Targets: CofactorMech:mo-mcd.

One bounded association edge remains sufficient. The correction supplies the missing preparation qualification and retains whole-MCD versus truncated quantum-model scope, water/hydroxide ambiguity, charge limits and the PCD dictionary disagreement. Additional catalytic edges are neither asserted nor required.

### Prior-field and append-only history preservation

provenance: supported. Targets: CofactorMech:mo-mcd.

The corrected graph matches the preflighted draft. Fields outside causal_graphs and history are unchanged from 7e8779c; the new issue 62 EDIT event is appended and every earlier event/sidecar is preserved. Original graph/edge IDs and both earlier evidence items are unchanged.

## Findings

### preparation-scope: 1VLB preparation exclusion obscures its bound isopropanol

minor / resolved / confirmed; issue key: CofactorMech-mo-mcd-1vlb-preparation-scope.

The predecessor graph broadly excluded alcohol-inhibited structures while relying on isopropanol-containing 1VLB. At the corrected pin, context, nodes and edge statement disclose the actual preparation; the exclusion is limited to distinct glycerol/ethylene-glycol Mo-site adducts and other stated modified preparations, with edge-local primary 2016 preparation evidence. The original bounded chemical-state limitations are preserved.

Disposition: Independently inspected the complete corrected record at 2f9b2bd and matched it to the preflighted draft. The specific preparation wording now agrees with 2016 primary Figure 2C/active-site text, official IPA inventory and the 2015 comparative methods. Append-only history and all final required gates pass. This resolves the identified wording defect without resolving unrelated legacy or chemical-state uncertainty.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b/data/cofactors/mo-mcd.yaml; /causal_graphs and appended /curation_history event | supports | Complete corrected record read; context, node labels, edge statement and limitations disclose the isopropanol-containing 1VLB preparation. Unchanged non-graph claims are outside scientific reassessment. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b/history/records/mo-mcd/2026-12-11T081818Z-codex-causal-curator-ce4f49.yaml; Complete appended AI-agent event sidecar | supports | The new AI-agent EDIT event explicitly records issue 62 preparation correction; timestamp, actor, record and event agree, and all previous events/sidecars remain unchanged. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official live CHEBI:71353 definition, formula and structure independently inspected; reference is specifically Mo(VI) dioxo-hydroxo MCD, not generic MCD. | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-18/pin-and-history.json; Exact corrected input, source-hash and append-only history verification | supports | Pinned record matches the independently preflighted graph; unchanged non-graph fields, prior events and sidecars, graph/edge IDs and original citations are preserved. All six sources match original/receipt/durable object bytes. |
| s0 | https://pubmed.ncbi.nlm.nih.gov/11713686/; Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. | supports | Primary oxidized DgAOR crystal-study metadata and abstract, including water preference. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s1 | https://pubmed.ncbi.nlm.nih.gov/25344343/; Original primary-study metadata response. | supports | Original primary-study metadata response. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| s2 | https://www.rcsb.org/structure/1VLB; Official RCSB 1VLB ligand inventory, including two IPA isopropyl-alcohol ligands; retained 2013 primary preparation context in the same response | supports | Official 1VLB evidence includes IPA ligands and whole-MCD association. The corrected preparation is consistent with this evidence. Original artifact, receipt and durable local object hashes match; Drive publication pending. |
| s3 | https://doi.org/10.1007/s00775-014-1204-8; Computational methods p235, comparison of 1VLB reference with glycerol 3FAH and ethylene-glycol 3FC4; Fig3a p237 | supports | The authors call 1VLB native and assign MoVI, while distinguishing their glycerol/ethylene-glycol Mo-site adducts. This supports a source-specific reference label, not a ligand-free or all-alcohol-excluded preparation. The local metal assignment is separate from whole-MCD crystallographic association. Original artifact SHA256 unchanged; durable locally, Drive publication pending. |
| s4 | https://www.ebi.ac.uk/chebi/CHEBI:71353; Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. | supports | Official MoVI dioxohydroxo MCD reference identity; other pigmententry notused inthisbatch. Exact original hash, receipt and durable local object independently verified; Drive publication pending. |
| native-gate | .temp/causal-expansion-20261211/check-batch-18.log; Actual curator-run gate at 2f9b2bd, retained output independently inspected | context_only | Structural gate result is retained separately from primary-source scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-18-retry-1.log; Actual curator-run gate at 2f9b2bd, retained output independently inspected | context_only | Structural gate result is retained separately from primary-source scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-18.log; Actual curator-run gate at 2f9b2bd, retained output independently inspected | context_only | Structural gate result is retained separately from primary-source scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-18.log; Actual curator-run gate at 2f9b2bd, retained output independently inspected | context_only | Structural gate result is retained separately from primary-source scientific assessment. |
| wakagi2016 | https://doi.org/10.1371/journal.pone.0147333; Figure 2C caption; Results, Active site structure of GAOR2; DgAOR comparator 1VLB | supports | Primary Figure 2C and the active-site text explicitly identify isopropanol-bound DgAOR 1VLB and an isopropanol inhibitor in the active site. The corrected graph uses this as preparation evidence, without substituting archaeal GAOR2 for bacterial DgAOR. Original selected response, receipt and durable object hashes match; Drive publication pending. |
| prior-review | reviews/structured/20261211T075329Z-mo-mcd-causal-independent/review.yaml; scope assessment and limitations | context_only | The earlier retained qualified pass did not explicitly identify the isopropanol preparation discrepancy. This immutable follow-up corrects that assessment and retains a formal open finding; the historical bundle is preserved. |
| vendored-failed-attempt | .temp/causal-expansion-20261211/vendored-batch-18.log; Initial canonical source fetch timeout | context_only | First attempt exited1 because the network read timed out. A subsequent unchanged-payload attempt exited0 and all 22 artifacts matched. |
| finding-review | reviews/structured/20261211T082527Z-mo-mcd-preparation-finding/review.yaml; Finding preparation-scope and action qualify-1vlb-preparation | supports | The formal pre-fix review records one confirmed minor open preparation-scope finding at 7e8779c. This successor inspects the corrected record and explicitly resolves that same finding. |

## Limits And Additional Notes

- This review covers the corrected causal graph and history at 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b. Legacy cross-corpus assertions and their linked targets were not scientifically reassessed.
- The source-specific 2015 native label is not evidence of a ligand-free crystal. Exact water/hydroxide occupancy, phosphate protonation and total bound-cofactor charge remain unresolved; the graph follows an explicit author-assigned local model.
- Whole-MCD association comes from crystallography; the later quantum model omits the cytidine-dinucleotide tail. No independent diffraction re-refinement, EPR analysis or QM calculation was performed.
- Primary 11713686 abstract, 25344343 metadata and rendered full text, official 1VLB/ChEBI responses, and 2016 primary full rendered text were inspected. All 6 selected artifact original/receipt/durable-object hashes match; publication through Drive remains pending. No full text is committed in the review.
- Three native tests were skipped. The initial vendored fetch timed out; an unchanged-payload retry passed all 22 artifacts. These mechanical outcomes are distinct from scientific assessment.
- The prior positive review and formal open-finding observation remain immutable. This successor resolves only the exact linked preparation-scope finding; it does not close unrelated findings or prove global absence of alternative evidence.
- No scientific records, history, code, Git refs or GitHub objects were changed by this reviewer. The curator applied the correction through the native history transaction.
- All required final gates have actual successful exits at the reviewed pin. The cumulative retained-bundle check runs once after this review is saved and will be recorded separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T083008Z-mo-mcd-preparation-resolved
kind: record
repository: CultureBotAI/CofactorMech
title: Independent resolution review of the Mo-MCD preparation correction at 2f9b2bd
started_at: '2026-12-11T08:26:19Z'
finished_at: '2026-12-11T08:30:08Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Did not author or edit the scientific record or correction.
    Independently identified the preparation discrepancy, reviewed the curator-authored
    draft, inspected the corrected immutable input and all selected primary/database
    evidence, and verified append-only history. The reviewer writes only review artifacts.
skill: .claude/skills/review-yaml-record/SKILL.md; lbnl-mech-record-review content
  triage
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-18.yaml
    sha256: 047a782f6bbd659649dda76ea970f5921c218451ab0d0a6a876e74fd20062a14
    role: context
  - path: data/cofactors/mo-mcd.yaml
    sha256: 68fba353e53eb1852732ee2fefa0e8e348cdb11a0896181f3bdbc8d769e07751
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
  - path: history/records/mo-mcd/2026-12-11T081818Z-codex-causal-curator-ce4f49.yaml
    sha256: e5f04e81311942e334f01aee3956c4db3fd02859454790bb0e9e35a2c75197e6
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
  evidence_ids:
  - native-gate
  summary: Native corpus/source validation and lint passed; 300 tests passed and 3
    skipped in578.42 seconds. Structural validation is not scientific evidence.
  scope_note: Curator-run actual exit 0 confirmed at the scientific pin; retained
    output independently inspected. This structural check is separate from scientific
    review.
- check_id: schema
  name: Closed LinkML schema
  command: just validate-schema
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - schema-gate
  summary: Closed LinkML schemas validated.
  scope_note: Curator-run actual exit 0 confirmed and retained output independently
    inspected.
- check_id: vendored-first-attempt
  name: Initial governed artifact fetch attempt
  command: just check-vendored
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - vendored-failed-attempt
  summary: Initial fetch of canonical check_vendored_sync.sh timed out. The retained
    failed attempt is superseded by the successful required retry, with no governed
    payload or code change.
  scope_note: Procedural source-fetch failure, not a payload mismatch. Actual exit
    1 reported by curator and log independently inspected.
- check_id: vendored
  name: Pinned governance payload successful retry
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - vendored-gate
  summary: 'Retry succeeded: all 22 governed artifacts match the pinned claw revision.'
  scope_note: Curator-run actual exit 0 confirmed and retained retry output independently
    inspected.
- check_id: site
  name: Generated catalogue integrity
  command: just build-site && just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - site-gate
  summary: Build/check succeeded with 122 records and 123 pages; bound file hashes,
    local links and fragments valid.
  scope_note: Curator-run actual exit 0 confirmed at the scientific pin; retained
    output independently inspected.
- check_id: pin
  name: Independent exact input, source and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-18/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - pin
  summary: Native inspection hashes match the immutable pin. Corrected graph equals
    preflighted draft; earlier fields/history/sidecars, graph and edge IDs and original
    evidence are preserved. All 6 source originals, receipts and durable object hashes
    match.
  scope_note: Independent provenance check; this is not itself scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b/data/cofactors/mo-mcd.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: Complete corrected record read; context, node labels, edge statement and
    limitations disclose the isopropanol-containing 1VLB preparation. Unchanged non-graph
    claims are outside scientific reassessment.
  snapshot_sha256: 68fba353e53eb1852732ee2fefa0e8e348cdb11a0896181f3bdbc8d769e07751
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b/history/records/mo-mcd/2026-12-11T081818Z-codex-causal-curator-ce4f49.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: The new AI-agent EDIT event explicitly records issue 62 preparation correction;
    timestamp, actor, record and event agree, and all previous events/sidecars remain
    unchanged.
  snapshot_sha256: e5f04e81311942e334f01aee3956c4db3fd02859454790bb0e9e35a2c75197e6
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
  reference: .temp/causal-expansion-20261211/review-batch-18/pin-and-history.json
  locator: Exact corrected input, source-hash and append-only history verification
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: Pinned record matches the independently preflighted graph; unchanged non-graph
    fields, prior events and sidecars, graph/edge IDs and original citations are preserved.
    All six sources match original/receipt/durable object bytes.
  snapshot_sha256: ae6e8f2cc36e8c4e9eaf036b82c13ad8978aa7773eb2d00313b9018cdbd4e281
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
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: Official 1VLB evidence includes IPA ligands and whole-MCD association.
    The corrected preparation is consistent with this evidence. Original artifact,
    receipt and durable local object hashes match; Drive publication pending.
  snapshot_sha256: 25f092e7cf9e044d34b489223d34cf5b013607fe649b7691e15edb85f45c886a
- evidence_id: s3
  kind: primary_source
  reference: https://doi.org/10.1007/s00775-014-1204-8
  locator: Computational methods p235, comparison of 1VLB reference with glycerol
    3FAH and ethylene-glycol 3FC4; Fig3a p237
  accessed_at: '2026-12-11T08:30:08Z'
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
  reference: .temp/causal-expansion-20261211/check-batch-18.log
  locator: Actual curator-run gate at 2f9b2bd, retained output independently inspected
  accessed_at: '2026-12-11T08:30:08Z'
  support: context_only
  summary: Structural gate result is retained separately from primary-source scientific
    assessment.
  snapshot_sha256: 866bfa0ebc25c6c8d088289cb4c53161e206fed3d47243dfbeaf13bfb5a3ecd7
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-18-retry-1.log
  locator: Actual curator-run gate at 2f9b2bd, retained output independently inspected
  accessed_at: '2026-12-11T08:30:08Z'
  support: context_only
  summary: Structural gate result is retained separately from primary-source scientific
    assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-18.log
  locator: Actual curator-run gate at 2f9b2bd, retained output independently inspected
  accessed_at: '2026-12-11T08:30:08Z'
  support: context_only
  summary: Structural gate result is retained separately from primary-source scientific
    assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-18.log
  locator: Actual curator-run gate at 2f9b2bd, retained output independently inspected
  accessed_at: '2026-12-11T08:30:08Z'
  support: context_only
  summary: Structural gate result is retained separately from primary-source scientific
    assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
- evidence_id: wakagi2016
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0147333
  locator: Figure 2C caption; Results, Active site structure of GAOR2; DgAOR comparator
    1VLB
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: Primary Figure 2C and the active-site text explicitly identify isopropanol-bound
    DgAOR 1VLB and an isopropanol inhibitor in the active site. The corrected graph
    uses this as preparation evidence, without substituting archaeal GAOR2 for bacterial
    DgAOR. Original selected response, receipt and durable object hashes match; Drive
    publication pending.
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
- evidence_id: vendored-failed-attempt
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-18.log
  locator: Initial canonical source fetch timeout
  accessed_at: '2026-12-11T08:30:08Z'
  support: context_only
  summary: First attempt exited1 because the network read timed out. A subsequent
    unchanged-payload attempt exited0 and all 22 artifacts matched.
  snapshot_sha256: 2b17269f3b7ab4c1b4e75704f59690fdf6571fafec0cffeca9434ddef96bb199
- evidence_id: finding-review
  kind: prior_review
  reference: reviews/structured/20261211T082527Z-mo-mcd-preparation-finding/review.yaml
  locator: Finding preparation-scope and action qualify-1vlb-preparation
  accessed_at: '2026-12-11T08:30:08Z'
  support: supports
  summary: The formal pre-fix review records one confirmed minor open preparation-scope
    finding at 7e8779c. This successor inspects the corrected record and explicitly
    resolves that same finding.
  snapshot_sha256: e28a276ababef99f91e488b349277c7cfb36757bfd1e232156eeb71926e3da19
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
  summary: The corrected BINDS edge explicitly refers to DgAOR in the isopropanol-containing
    1VLB crystal. Whole-MCD association is directly structural, while AUTHOR_INTERPRETATION
    correctly marks the combined local MoVI-hydroxo reference assignment. No activity,
    binding constant or elementary catalytic step is claimed.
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
  outcome: supported
  summary: The exact corrected input discloses isopropanol in 1VLB, qualifies the
    2015 native terminology and excludes only distinct glycerol/ethylene-glycol Mo-site
    adducts together with the stated reduced/modified preparations. Context, labels,
    edge statement and local2016 evidence agree. The confirmed preparation-scope finding
    is resolved.
  target_ids:
  - CofactorMech:mo-mcd
  evidence_ids:
  - record
  - s2
  - s3
  - wakagi2016
  - finding-review
- assessment_id: sufficiency
  area: completeness
  topic: Bounded association endpoint and unresolved microstate limits
  outcome: supported
  summary: One bounded association edge remains sufficient. The correction supplies
    the missing preparation qualification and retains whole-MCD versus truncated quantum-model
    scope, water/hydroxide ambiguity, charge limits and the PCD dictionary disagreement.
    Additional catalytic edges are neither asserted nor required.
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
  summary: The corrected graph matches the preflighted draft. Fields outside causal_graphs
    and history are unchanged from 7e8779c; the new issue 62 EDIT event is appended
    and every earlier event/sidecar is preserved. Original graph/edge IDs and both
    earlier evidence items are unchanged.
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
  status: resolved
  certainty: confirmed
  title: 1VLB preparation exclusion obscures its bound isopropanol
  description: The predecessor graph broadly excluded alcohol-inhibited structures
    while relying on isopropanol-containing 1VLB. At the corrected pin, context, nodes
    and edge statement disclose the actual preparation; the exclusion is limited to
    distinct glycerol/ethylene-glycol Mo-site adducts and other stated modified preparations,
    with edge-local primary 2016 preparation evidence. The original bounded chemical-state
    limitations are preserved.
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
  - finding-review
  - history
  - pin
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
  disposition_reason: Independently inspected the complete corrected record at 2f9b2bd
    and matched it to the preflighted draft. The specific preparation wording now
    agrees with 2016 primary Figure 2C/active-site text, official IPA inventory and
    the 2015 comparative methods. Append-only history and all final required gates
    pass. This resolves the identified wording defect without resolving unrelated
    legacy or chemical-state uncertainty.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T082527Z-mo-mcd-preparation-finding
    finding_id: preparation-scope
actions: []
summary: The corrected graph accurately identifies the isopropanol-containing 1VLB
  preparation and distinguishes the separate glycerol/ethylene-glycol Mo-site adducts.
  The one bounded author-attributed MCD association edge is supported with explicit
  redox/protonation/model limitations. Issue62 preparation-scope finding is resolved
  through an exact previous-occurrence link; no additional confirmed finding in this
  scope.
scope:
  description: Scientific review of the complete corrected /causal_graphs and append-only
    history in data/cofactors/mo-mcd.yaml at immutable revision 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b;
    legacy cross-corpus assertions excluded.
  selection: Explicit single-record successor to the formal issue 62 preparation-scope
    finding.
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
- This review covers the corrected causal graph and history at 2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b.
  Legacy cross-corpus assertions and their linked targets were not scientifically
  reassessed.
- The source-specific 2015 native label is not evidence of a ligand-free crystal.
  Exact water/hydroxide occupancy, phosphate protonation and total bound-cofactor
  charge remain unresolved; the graph follows an explicit author-assigned local model.
- Whole-MCD association comes from crystallography; the later quantum model omits
  the cytidine-dinucleotide tail. No independent diffraction re-refinement, EPR analysis
  or QM calculation was performed.
- Primary 11713686 abstract, 25344343 metadata and rendered full text, official 1VLB/ChEBI
  responses, and 2016 primary full rendered text were inspected. All 6 selected artifact
  original/receipt/durable-object hashes match; publication through Drive remains
  pending. No full text is committed in the review.
- Three native tests were skipped. The initial vendored fetch timed out; an unchanged-payload
  retry passed all 22 artifacts. These mechanical outcomes are distinct from scientific
  assessment.
- The prior positive review and formal open-finding observation remain immutable.
  This successor resolves only the exact linked preparation-scope finding; it does
  not close unrelated findings or prove global absence of alternative evidence.
notes:
- No scientific records, history, code, Git refs or GitHub objects were changed by
  this reviewer. The curator applied the correction through the native history transaction.
- All required final gates have actual successful exits at the reviewed pin. The cumulative
  retained-bundle check runs once after this review is saved and will be recorded
  separately.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
- https://github.com/CultureBotAI/CofactorMech/issues/62
native_verdict: preparation_scope_finding_resolved_with_exact_state_limits_retained
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T075329Z-mo-mcd-causal-independent
  relationship: Newly identified preparation-scope finding corrects the earlier positive
    scope assessment; earlier immutable review preserved.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T082527Z-mo-mcd-preparation-finding
  relationship: Exact formal predecessor finding resolved by this pinned successor.
```
