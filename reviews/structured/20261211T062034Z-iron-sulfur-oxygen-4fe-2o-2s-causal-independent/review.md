# Independent review of iron-sulfur-oxygen-4fe-2o-2s graph additions at 64c8d4a

- Review: 20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T06:07:14Z
- Finished UTC: 2026-12-11T06:20:34Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml at exact revision 64c8d4af8eac9a9690be10231c7c7188eb06ba78.

Selection: Explicit single-record selection from the eight-record cluster and organic-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 64c8d4af8eac9a9690be10231c7c7188eb06ba78.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml # /causal_graphs | maintained | iron-sulfur-oxygen-4fe-2o-2s causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 735.37 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | All eight input sets match the immutable pin. Eight graphs and nine edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

CHEBI:60519 names the four-iron/two-sulfur/two-oxygen hybrid core. Its H2Fe4O2S2 reference formula does not enumerate the complete protein coordination sphere, fix proton positions or identify the disordered additional bridge. The conventional cubane in the same HCP is a separate site.

### Edge hcp-hybrid-association

graph: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

The 1.6 angstrom structure and anomalous-scattering checks support the asymmetric hybrid site containing two sulfido and two oxo bridges. The graph retains the further unresolved bridge rather than declaring the reference formula a complete measured site composition.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

The preparation is D. vulgaris Hildenborough HCP. The source leaves protein function unresolved, so the graph does not import hydroxylamine/nitric-oxide reduction or stress-defense roles from the record's broader legacy description.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

A single structural-association edge covers the observed endpoint. Assigning a catalytic substrate or electron-transfer pathway would exceed this source and is properly omitted.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/iron-sulfur-oxygen-4fe-2o-2s/2026-12-11T060551Z-codex-causal-curator-5dfadb.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:60519; Pinned issuing ChEBI source projection in data/provenance/seed_sources.json; live official page retrieval failed during the independent preflight | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json; results entry for iron-sulfur-oxygen-4fe-2o-2s | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid11106482 | https://pubmed.ncbi.nlm.nih.gov/11106482/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | D. vulgaris Hildenborough HCP contains distinct conventional and hybrid iron clusters. The hybrid site has two sulfido and two oxo bridges plus an unresolved additional bridging ligand; its biological function remains unknown in the paper. |
| native-gate | .temp/causal-expansion-20261211/check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-precommit-guard | .temp/causal-expansion-20261211/site-build-batch-13-before-commit.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and pinned issuing chemical projection inspected. Live ChEBI retrieval failed; raw anomalous-difference data and the unresolved bridging-ligand identity were not reanalyzed.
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
review_id: 20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of iron-sulfur-oxygen-4fe-2o-2s graph additions at 64c8d4a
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
  - path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
    sha256: 20a3a9536ddb83770a8cc783c31b44db29d25033c42fb481c9ec43ddeb9b08fd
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
  - path: history/records/iron-sulfur-oxygen-4fe-2o-2s/2026-12-11T060551Z-codex-causal-curator-5dfadb.yaml
    sha256: f7485d6a71cc4fe43ed2e6993904915b31c5965c9ec4c64553a9bbd22e3d999a
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  label: iron-sulfur-oxygen-4fe-2o-2s causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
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
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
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
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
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
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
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
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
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
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  summary: All eight input sets match the immutable pin. Eight graphs and nine edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 20a3a9536ddb83770a8cc783c31b44db29d25033c42fb481c9ec43ddeb9b08fd
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/iron-sulfur-oxygen-4fe-2o-2s/2026-12-11T060551Z-codex-causal-curator-5dfadb.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: f7485d6a71cc4fe43ed2e6993904915b31c5965c9ec4c64553a9bbd22e3d999a
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:60519
  locator: Pinned issuing ChEBI source projection in data/provenance/seed_sources.json;
    live official page retrieval failed during the independent preflight
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json
  locator: results entry for iron-sulfur-oxygen-4fe-2o-2s
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1e38a0b9e85e732eb37364b5e2dad370b92f9479dff2ec2bcde1923faf367b52
- evidence_id: pmid11106482
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11106482/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: D. vulgaris Hildenborough HCP contains distinct conventional and hybrid
    iron clusters. The hybrid site has two sulfido and two oxo bridges plus an unresolved
    additional bridging ligand; its biological function remains unknown in the paper.
  snapshot_sha256: f518e23cec2abb0cdefad78b93fcc1fd2252c2793a07d3169b0c54db9014ae8d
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
  summary: CHEBI:60519 names the four-iron/two-sulfur/two-oxygen hybrid core. Its
    H2Fe4O2S2 reference formula does not enumerate the complete protein coordination
    sphere, fix proton positions or identify the disordered additional bridge. The
    conventional cubane in the same HCP is a separate site.
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  evidence_ids:
  - chemical
  - record
- assessment_id: hcp-hybrid-association
  area: graph
  topic: Edge hcp-hybrid-association
  outcome: supported
  summary: The 1.6 angstrom structure and anomalous-scattering checks support the
    asymmetric hybrid site containing two sulfido and two oxo bridges. The graph retains
    the further unresolved bridge rather than declaring the reference formula a complete
    measured site composition.
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  evidence_ids:
  - pmid11106482
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The preparation is D. vulgaris Hildenborough HCP. The source leaves protein
    function unresolved, so the graph does not import hydroxylamine/nitric-oxide reduction
    or stress-defense roles from the record's broader legacy description.
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  evidence_ids:
  - pmid11106482
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: A single structural-association edge covers the observed endpoint. Assigning
    a catalytic substrate or electron-transfer pathway would exceed this source and
    is properly omitted.
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  evidence_ids:
  - pmid11106482
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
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
    history in data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml at exact revision
    64c8d4af8eac9a9690be10231c7c7188eb06ba78.
  selection: 'Explicit single-record selection from the eight-record cluster and organic-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and pinned issuing chemical projection inspected. Live ChEBI retrieval
  failed; raw anomalous-difference data and the unresolved bridging-ligand identity
  were not reanalyzed.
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
