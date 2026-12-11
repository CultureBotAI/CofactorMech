# Independent review of pyruvoyl-cofactor graph additions at 64c8d4a

- Review: 20261211T062034Z-pyruvoyl-cofactor-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/pyruvoyl-cofactor.yaml at exact revision 64c8d4af8eac9a9690be10231c7c7188eb06ba78.

Selection: Explicit single-record selection from the eight-record cluster and organic-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 64c8d4af8eac9a9690be10231c7c7188eb06ba78.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:pyruvoyl-cofactor | data/cofactors/pyruvoyl-cofactor.yaml # /causal_graphs | maintained | pyruvoyl-cofactor causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:pyruvoyl-cofactor | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 735.37 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:pyruvoyl-cofactor | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:pyruvoyl-cofactor | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:pyruvoyl-cofactor | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:pyruvoyl-cofactor | All eight input sets match the immutable pin. Eight graphs and nine edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:pyruvoyl-cofactor.

Live CHEBI:15361 is free pyruvate anion. The graph explicitly uses that inherited reference convention for the protein-associated pyruvoyl moiety, distinguishes the complete protein conjugate, and does not claim that free pyruvate is recruited as a diffusible cofactor. The reference formula is not the formula of the covalent group plus protein.

### Edge pyruvoyl-incorporation

graph: supported. Targets: CofactorMech:pyruvoyl-cofactor.

The primary refined-structure abstract places the mature enzyme's pyruvoyl group in its intersubunit active site after alpha/beta-chain formation. Static covalent BINDS is supported under the explicit moiety convention; reversible free-pyruvate binding is not supported and is not asserted.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:pyruvoyl-cofactor.

The organism designation remains Lactobacillus 30a as reported, without guessing a modern taxonomic identity. Structural placement is distinct from kinetic proof of electron withdrawal and from observing every maturation reaction step.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:pyruvoyl-cofactor.

The single structural-incorporation edge is sufficient for this mature-protein endpoint. An electron-withdrawal or maturation pathway would require additional interpretation/evidence and is not necessary to support the stated association.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:pyruvoyl-cofactor.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/pyruvoyl-cofactor.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/pyruvoyl-cofactor/2026-12-11T060604Z-codex-causal-curator-ceaa00.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:15361; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json; results entry for pyruvoyl-cofactor | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid8464063 | https://pubmed.ncbi.nlm.nih.gov/8464063/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Refined mature Lactobacillus 30a histidine decarboxylase contains alpha/beta chains and a pyruvoyl group at the intersubunit active-site region. Its electron-withdrawing function is interpreted from structural placement, not a kinetic measurement in this abstract. |
| native-gate | .temp/causal-expansion-20261211/check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-13.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-precommit-guard | .temp/causal-expansion-20261211/site-build-batch-13-before-commit.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and live issuing pyruvate identity inspected. Full article, raw diffraction data and a complete chemical representation of the N-terminal conjugate were not newly analyzed. The positive identity assessment depends on the graph's explicit reference-moiety limits.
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
review_id: 20261211T062034Z-pyruvoyl-cofactor-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of pyruvoyl-cofactor graph additions at 64c8d4a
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
  - path: data/cofactors/pyruvoyl-cofactor.yaml
    sha256: 7a61cdc49614465b8730ef2b3115c1b83468996926d8d650134a7c93c013434c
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
  - path: history/records/pyruvoyl-cofactor/2026-12-11T060604Z-codex-causal-curator-ceaa00.yaml
    sha256: f4021a3b3ad9dda60978af3cbc07d6278637d5cdd0e25403b591594998bf49d1
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:pyruvoyl-cofactor
  path: data/cofactors/pyruvoyl-cofactor.yaml
  label: pyruvoyl-cofactor causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyruvoyl-cofactor.yaml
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
  - CofactorMech:pyruvoyl-cofactor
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
  - CofactorMech:pyruvoyl-cofactor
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
  - CofactorMech:pyruvoyl-cofactor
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
  - CofactorMech:pyruvoyl-cofactor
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
  - CofactorMech:pyruvoyl-cofactor
  summary: All eight input sets match the immutable pin. Eight graphs and nine edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/data/cofactors/pyruvoyl-cofactor.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 7a61cdc49614465b8730ef2b3115c1b83468996926d8d650134a7c93c013434c
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/64c8d4af8eac9a9690be10231c7c7188eb06ba78/history/records/pyruvoyl-cofactor/2026-12-11T060604Z-codex-causal-curator-ceaa00.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: f4021a3b3ad9dda60978af3cbc07d6278637d5cdd0e25403b591594998bf49d1
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:15361
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-13/pin-and-history.json
  locator: results entry for pyruvoyl-cofactor
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: 1e38a0b9e85e732eb37364b5e2dad370b92f9479dff2ec2bcde1923faf367b52
- evidence_id: pmid8464063
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8464063/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T06:20:34Z'
  support: supports
  summary: Refined mature Lactobacillus 30a histidine decarboxylase contains alpha/beta
    chains and a pyruvoyl group at the intersubunit active-site region. Its electron-withdrawing
    function is interpreted from structural placement, not a kinetic measurement in
    this abstract.
  snapshot_sha256: 52392bacba016f6488ddf335afdde3a9904396328d04c6c8cfefdd4c72a675d4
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
  summary: Live CHEBI:15361 is free pyruvate anion. The graph explicitly uses that
    inherited reference convention for the protein-associated pyruvoyl moiety, distinguishes
    the complete protein conjugate, and does not claim that free pyruvate is recruited
    as a diffusible cofactor. The reference formula is not the formula of the covalent
    group plus protein.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - chemical
  - record
- assessment_id: pyruvoyl-incorporation
  area: graph
  topic: Edge pyruvoyl-incorporation
  outcome: supported
  summary: The primary refined-structure abstract places the mature enzyme's pyruvoyl
    group in its intersubunit active site after alpha/beta-chain formation. Static
    covalent BINDS is supported under the explicit moiety convention; reversible free-pyruvate
    binding is not supported and is not asserted.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - pmid8464063
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The organism designation remains Lactobacillus 30a as reported, without
    guessing a modern taxonomic identity. Structural placement is distinct from kinetic
    proof of electron withdrawal and from observing every maturation reaction step.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - pmid8464063
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The single structural-incorporation edge is sufficient for this mature-protein
    endpoint. An electron-withdrawal or maturation pathway would require additional
    interpretation/evidence and is not necessary to support the stated association.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - pmid8464063
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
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
    history in data/cofactors/pyruvoyl-cofactor.yaml at exact revision 64c8d4af8eac9a9690be10231c7c7188eb06ba78.
  selection: 'Explicit single-record selection from the eight-record cluster and organic-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:pyruvoyl-cofactor
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and live issuing pyruvate identity inspected. Full article, raw
  diffraction data and a complete chemical representation of the N-terminal conjugate
  were not newly analyzed. The positive identity assessment depends on the graph's
  explicit reference-moiety limits.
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
