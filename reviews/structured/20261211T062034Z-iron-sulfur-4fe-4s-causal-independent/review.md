# Independent review of iron-sulfur-4fe-4s graph additions at 64c8d4a

- Review: 20261211T062034Z-iron-sulfur-4fe-4s-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T06:07:14Z
- Finished UTC: 2026-12-11T06:20:34Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/iron-sulfur-4fe-4s.yaml at exact revision 64c8d4af8eac9a9690be10231c7c7188eb06ba78.

Selection: Explicit single-record selection from the eight-record cluster and organic-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 64c8d4af8eac9a9690be10231c7c7188eb06ba78.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:iron-sulfur-4fe-4s | data/cofactors/iron-sulfur-4fe-4s.yaml # /causal_graphs | maintained | iron-sulfur-4fe-4s causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:iron-sulfur-4fe-4s | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 735.37 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:iron-sulfur-4fe-4s | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:iron-sulfur-4fe-4s | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:iron-sulfur-4fe-4s | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:iron-sulfur-4fe-4s | All eight input sets match the immutable pin. Eight graphs and nine edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

CHEBI:49883 is the generic cubane class; its pinned projection contains explicit 0/1+/2+/3+ descendants despite a nominal reference charge field. The graph distinguishes the protein-bound structural core from the reduced 1+ functional preparation and does not equate all crystal and assay states.

### Edge activase-cluster-association

graph: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

Selected primary structural Results resolve the cubane within E. coli PFL activase, with its unique iron coordinated by SAM in the peptide-bound state. This supports BINDS without treating full-length PFL docking or inner-sphere electron transfer as directly observed.

### Edge pfl-glycyl-radical-generation

graph: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

Separate anaerobic EPR experiments detect the PFL glycyl radical after incubation with photoreduced activase and SAM. The protein is the CATALYZES subject, and the context retains the required reduced cluster, SAM and full-length PFL; free cluster sufficiency is not claimed.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

The structure uses a short PFL peptide and the functional experiment uses full-length PFL. Both concern E. coli activase, but they remain distinct preparations rather than a single structure demonstrating every catalytic event.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

Association and measured radical generation provide the two supported links. The explicit reduced-state and SAM conditions preserve the material activation requirement without inventing an elementary electron-transfer chain.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/iron-sulfur-4fe-4s.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/iron-sulfur-4fe-4s/2026-12-11T060536Z-codex-causal-curator-e572bf.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:49883; Pinned issuing ChEBI source projection in data/provenance/seed_sources.json; live official page retrieval failed during the independent preflight | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json; results entry for iron-sulfur-4fe-4s | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid18852451 | https://pubmed.ncbi.nlm.nih.gov/18852451/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | The PFL activase catalytic core contains an iron-sulfur cluster and SAM. The substrate-bound structure uses a seven-residue PFL peptide, while the full-length protein docking model is not an observed complex. |
| pfl-structure | https://pmc.ncbi.nlm.nih.gov/articles/PMC2571006/; Selected primary Results, AdoMet Radical Core and Figures 1/2; not complete original HTML | supports | The cluster is positioned in the partial barrel active site. Fully ordered SAM coordinates its unique iron in the peptide-bound structure; full-length PFL docking is modeled. |
| pmid24338017 | https://pubmed.ncbi.nlm.nih.gov/24338017/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | PFL activation requires reduced activase and SAM. Pyruvate and oxamate enhance radical formation; calculated in vivo complex occupancy is distinct from measured EPR radical production. |
| pfl-function | https://pmc.ncbi.nlm.nih.gov/articles/PMC3937645/; Selected primary Methods, PFL Activation Studies; Results, PFL Activation and Figure 4 | supports | Anaerobic assays mix photoreduced activase, SAM and full-length PFL. EPR detects glycyl-radical formation, enhanced by pyruvate or oxamate; the preparation explicitly contains reduced [4Fe-4S](1+) activase. |
| native-gate | .temp/causal-expansion-20261211/check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-precommit-guard | .temp/causal-expansion-20261211/site-build-batch-13-before-commit.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Two primary abstracts and selected primary structure/EPR Methods/Results passages inspected. These are rendered selections, not complete publisher articles or reprocessed raw spectra/coordinates.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- An initial site build began before the scientific commit completed and exited at the commit-source-changes guard. Its original log is retained as site-build-batch-13-before-commit.log. The post-commit build/check rerun passed without code or data remediation; only that completed rerun supplies the passing site check.
- All 13 selected source artifact hashes match the pinned manifest. Twelve receipts were already present; the matching THF rendered-deposition receipt completed after the scientific pin and now verifies the same original object hash. The pinned manifest truthfully records its earlier in-progress state without an invented record hash. All 13 artifacts are durable locally with Drive publication pending, not successful sharing. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T062034Z-iron-sulfur-4fe-4s-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of iron-sulfur-4fe-4s graph additions at 64c8d4a
started_at: '2026-12-11T06:07:14Z'
finished_at: '2026-12-11T06:20:34Z'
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
  git_revision: 64c8d4af8eac9a9690be10231c7c7188eb06ba78
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-13.yaml
    sha256: e1e2885968f75692e3c504d6a8aa55a513b989ee43f027b13545b19a48f8b9f1
    role: context
  - path: data/cofactors/iron-sulfur-4fe-4s.yaml
    sha256: 813d9f4c4425157c98d57eafb524e52fd866c4aa5c1b44c00ebe143da3a4dcf5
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
  - path: history/records/iron-sulfur-4fe-4s/2026-12-11T060536Z-codex-causal-curator-e572bf.yaml
    sha256: b1c259957e9492dbc04237adfd39ab97fa36728b4d8f787317612419477e24fc
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:iron-sulfur-4fe-4s
  path: data/cofactors/iron-sulfur-4fe-4s.yaml
  label: iron-sulfur-4fe-4s causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-4fe-4s.yaml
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
  - CofactorMech:iron-sulfur-4fe-4s
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 735.37 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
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
  - CofactorMech:iron-sulfur-4fe-4s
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
  - CofactorMech:iron-sulfur-4fe-4s
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-13/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  summary: All eight input sets match the immutable pin. Eight graphs and nine edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/iron-sulfur-4fe-4s.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 813d9f4c4425157c98d57eafb524e52fd866c4aa5c1b44c00ebe143da3a4dcf5
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/iron-sulfur-4fe-4s/2026-12-11T060536Z-codex-causal-curator-e572bf.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: b1c259957e9492dbc04237adfd39ab97fa36728b4d8f787317612419477e24fc
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:49883
  locator: Pinned issuing ChEBI source projection in data/provenance/seed_sources.json;
    live official page retrieval failed during the independent preflight
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json
  locator: results entry for iron-sulfur-4fe-4s
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1e38a0b9e85e732eb37364b5e2dad370b92f9479dff2ec2bcde1923faf367b52
- evidence_id: pmid18852451
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/18852451/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: The PFL activase catalytic core contains an iron-sulfur cluster and SAM.
    The substrate-bound structure uses a seven-residue PFL peptide, while the full-length
    protein docking model is not an observed complex.
  snapshot_sha256: 987e4336ec5fd52d4b3aa223ec4af084c5ca525ecf78c2dc28ae01b993764221
- evidence_id: pfl-structure
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2571006/
  locator: Selected primary Results, AdoMet Radical Core and Figures 1/2; not complete
    original HTML
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: The cluster is positioned in the partial barrel active site. Fully ordered
    SAM coordinates its unique iron in the peptide-bound structure; full-length PFL
    docking is modeled.
  snapshot_sha256: e1588e77eef9192b85c23d415c809f148fea548e61ff47bf8139544cd79daa2a
- evidence_id: pmid24338017
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24338017/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: PFL activation requires reduced activase and SAM. Pyruvate and oxamate
    enhance radical formation; calculated in vivo complex occupancy is distinct from
    measured EPR radical production.
  snapshot_sha256: f67cb4467ecc48154206a4069240c2ae8f315abf54b19738565e3daa27236a87
- evidence_id: pfl-function
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3937645/
  locator: Selected primary Methods, PFL Activation Studies; Results, PFL Activation
    and Figure 4
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Anaerobic assays mix photoreduced activase, SAM and full-length PFL. EPR
    detects glycyl-radical formation, enhanced by pyruvate or oxamate; the preparation
    explicitly contains reduced [4Fe-4S](1+) activase.
  snapshot_sha256: 72cc48cc052d831f746ea5f66671f7079b5f880822af0174a0090e10a8e39b84
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-13.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:20:34Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: c855c8c2885510e5ac716e97ebc8d3c58469d586a0fc202d1a97cacd6ddbfaba
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-13.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:20:34Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-batch-13.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:20:34Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-13.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:20:34Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
- evidence_id: site-precommit-guard
  kind: validation
  reference: .temp/causal-expansion-20261211/site-build-batch-13-before-commit.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T06:20:34Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: c6bc13aba757c9f253634e13cce9f0d3da935f2e7e07faddffbe1932d948d6bd
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:49883 is the generic cubane class; its pinned projection contains
    explicit 0/1+/2+/3+ descendants despite a nominal reference charge field. The
    graph distinguishes the protein-bound structural core from the reduced 1+ functional
    preparation and does not equate all crystal and assay states.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - chemical
  - record
- assessment_id: activase-cluster-association
  area: graph
  topic: Edge activase-cluster-association
  outcome: supported
  summary: Selected primary structural Results resolve the cubane within E. coli PFL
    activase, with its unique iron coordinated by SAM in the peptide-bound state.
    This supports BINDS without treating full-length PFL docking or inner-sphere electron
    transfer as directly observed.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - pmid18852451
  - pfl-structure
  - record
- assessment_id: pfl-glycyl-radical-generation
  area: graph
  topic: Edge pfl-glycyl-radical-generation
  outcome: supported
  summary: Separate anaerobic EPR experiments detect the PFL glycyl radical after
    incubation with photoreduced activase and SAM. The protein is the CATALYZES subject,
    and the context retains the required reduced cluster, SAM and full-length PFL;
    free cluster sufficiency is not claimed.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - pmid24338017
  - pfl-function
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The structure uses a short PFL peptide and the functional experiment uses
    full-length PFL. Both concern E. coli activase, but they remain distinct preparations
    rather than a single structure demonstrating every catalytic event.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - pmid18852451
  - pfl-structure
  - pmid24338017
  - pfl-function
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: Association and measured radical generation provide the two supported links.
    The explicit reduced-state and SAM conditions preserve the material activation
    requirement without inventing an elementary electron-transfer chain.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - pmid18852451
  - pfl-structure
  - pmid24338017
  - pfl-function
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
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
    history in data/cofactors/iron-sulfur-4fe-4s.yaml at exact revision 64c8d4af8eac9a9690be10231c7c7188eb06ba78.
  selection: 'Explicit single-record selection from the eight-record cluster and organic-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Two primary abstracts and selected primary structure/EPR Methods/Results passages
  inspected. These are rendered selections, not complete publisher articles or reprocessed
  raw spectra/coordinates.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- An initial site build began before the scientific commit completed and exited at
  the commit-source-changes guard. Its original log is retained as site-build-batch-13-before-commit.log.
  The post-commit build/check rerun passed without code or data remediation; only
  that completed rerun supplies the passing site check.
- All 13 selected source artifact hashes match the pinned manifest. Twelve receipts
  were already present; the matching THF rendered-deposition receipt completed after
  the scientific pin and now verifies the same original object hash. The pinned manifest
  truthfully records its earlier in-progress state without an invented record hash.
  All 13 artifacts are durable locally with Drive publication pending, not successful
  sharing. No full text is included in this review bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
