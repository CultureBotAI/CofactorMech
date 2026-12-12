# Independent review of w-bis-mgd graph additions at f0b46c7

- Review: 20261211T071431Z-w-bis-mgd-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:00:00Z
- Finished UTC: 2026-12-11T07:14:31Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 2 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/w-bis-mgd.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.

Selection: Explicit single-record selection from the ten-record molybdenum, tungsten, heme and nickel-iron cluster tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0b46c77693bbe9f642ece2329e4f070e54c6119.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:w-bis-mgd | data/cofactors/w-bis-mgd.yaml # /causal_graphs | maintained | w-bis-mgd causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:w-bis-mgd | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 822.99 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:w-bis-mgd | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:w-bis-mgd | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:w-bis-mgd | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:w-bis-mgd | All ten input sets match the immutable pin. Ten graphs and twelve edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:w-bis-mgd.

CHEBI:61128 issuing projection is oxotungsten bis-MGD, distinct from non-nucleotide tungstopterin. Remediated PDB 1E18 component DC9 independently confirms oxo W and the matching scaffold. Ser147 is an additional protein ligand; protonation and catalytic redox intermediates are not inferred.

### Edge wdmsor-cofactor-association

graph: supported. Targets: CofactorMech:w-bis-mgd.

Primary crystallography/spectroscopy support W coordination by two pyranopterin dithiolenes, serine and oxygen. RCSB 1E18 version 2.0 and CCD DC9 resolve that oxygen as the oxotungsten component of the reference scaffold, avoiding unsupported extrapolation from the abstract wording alone.

### Edge wdmsor-dmso-reduction

graph: supported. Targets: CofactorMech:w-bis-mgd.

The primary experimental comparison reports DMSO reduction by W-substituted R. capsulatus DMSOR and no significant reverse DMS oxidation. The one-direction CATALYZES edge preserves that distinction and does not assign a bond-level oxygen-transfer path.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:w-bis-mgd.

This is experimental W substitution in an enzyme normally using Mo, not an obligatory physiological W requirement. Binding and solution turnover are separate observations; isolated cofactor sufficiency and reversibility are excluded.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:w-bis-mgd.

The structural and functional edges adequately connect the bound W core to the measured protein endpoint under the selected conditions. No elementary intermediates are needed for this declared scope.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:w-bis-mgd.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/w-bis-mgd.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/w-bis-mgd/2026-12-11T065613Z-codex-causal-curator-654dcd.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:61128; Live official ChEBI access failed during preflight; exact issuing-ontology identifier, formula, structure and relations in pinned data/provenance/seed_sources.json were independently inspected. Independently inspected official RCSB 1E18 version 2.0 and CCD DC9 confirm oxotungsten bis-MGD identity. | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json; results entry for w-bis-mgd | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-10835270 | https://pubmed.ncbi.nlm.nih.gov/10835270/; Primary metadata and complete abstract inspected; full article access not implied | supports | Primary abstract reports structural and spectroscopic W-DMSOR characterization, DMSO reduction, and no significant reverse DMS oxidation by the W-substituted enzyme. |
| wdmsor-identity | https://www.rcsb.org/structure/1E18; RCSB 1E18 version 2.0 small molecules and linked CCD DC9 identity | supports | Remediated 1E18 represents the cofactor as bis-molybdopterin guanine dinucleotide oxo tungsten, CCD DC9, with W=O in its component representation. This resolves the primary abstract wording that names only an additional oxygen ligand. |
| native-gate | .temp/causal-expansion-20261211/check-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Scientific access comprises the inspected primary abstract and declared chemical-identity resources; no complete primary article or raw crystallographic/spectroscopic reanalysis is claimed. Additional official RCSB 1E18/DC9 identity pages inspected. The pinned issuing ChEBI projection is used where live ChEBI access failed.
- Exact solution speciation or enzyme-bound protonation is not established merely by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed; skipped cases are not treated as scientific verification.
- All 16 selected source artifact hashes match the pinned manifest and durable local object bytes. Matching receipt object and record hashes were independently verified. Drive publication remains pending; successful sharing is not claimed. Twelve metadata abstracts, two rendered primary-text responses and two official database response artifacts are distinguished by access scope. No full text is included in this review bundle.
- No confirmed findings or proposed edits in this bounded scope. No data, code, history, Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments provide the separate scientific judgement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T071431Z-w-bis-mgd-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of w-bis-mgd graph additions at f0b46c7
started_at: '2026-12-11T07:00:00Z'
finished_at: '2026-12-11T07:14:31Z'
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
  git_revision: f0b46c77693bbe9f642ece2329e4f070e54c6119
  state: git_commit
  inputs:
  - path: curation/causal_graphs/2026-12-11-batch-15.yaml
    sha256: 696abf16a05f29497f2bf8e63b4cb54d9591fbbe414081ea4b21cad250a1beeb
    role: context
  - path: data/cofactors/w-bis-mgd.yaml
    sha256: 0caff0f328133e3ac058a01d5d79cc4f7ed2db647b3df6fa96e45f9cc18476e3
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
  - path: history/records/w-bis-mgd/2026-12-11T065613Z-codex-causal-curator-654dcd.yaml
    sha256: 64522c1d6a409f15eb821325cd3cfe169b4feae2571218587c7f4608d08dacbc
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:w-bis-mgd
  path: data/cofactors/w-bis-mgd.yaml
  label: w-bis-mgd causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/w-bis-mgd.yaml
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
  - CofactorMech:w-bis-mgd
  summary: 122 records and source audit validated; lint passed; 300 tests passed and
    3 skipped in 822.99 seconds. Structural validation is not scientific evidence.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:w-bis-mgd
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
  - CofactorMech:w-bis-mgd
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
  - CofactorMech:w-bis-mgd
  summary: Closed LinkML schemas validated.
  scope_note: Parent-executed gate with actual exit confirmed; retained output independently
    inspected. Reviewed inputs match the historical review pin.
- check_id: pin
  name: Independent exact input and append-only history verification
  command: uv run python .temp/causal-expansion-20261211/review-batch-15/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:w-bis-mgd
  summary: All ten input sets match the immutable pin. Ten graphs and twelve edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/w-bis-mgd.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 0caff0f328133e3ac058a01d5d79cc4f7ed2db647b3df6fa96e45f9cc18476e3
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/w-bis-mgd/2026-12-11T065613Z-codex-causal-curator-654dcd.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 64522c1d6a409f15eb821325cd3cfe169b4feae2571218587c7f4608d08dacbc
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:61128
  locator: Live official ChEBI access failed during preflight; exact issuing-ontology
    identifier, formula, structure and relations in pinned data/provenance/seed_sources.json
    were independently inspected. Independently inspected official RCSB 1E18 version
    2.0 and CCD DC9 confirm oxotungsten bis-MGD identity.
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json
  locator: results entry for w-bis-mgd
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: e5ce7f34703a8cff36187b94259b3b6ae45759b639701d92640bdbe70fb01709
- evidence_id: pmid-10835270
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10835270/
  locator: Primary metadata and complete abstract inspected; full article access not
    implied
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Primary abstract reports structural and spectroscopic W-DMSOR characterization,
    DMSO reduction, and no significant reverse DMS oxidation by the W-substituted
    enzyme.
  snapshot_sha256: 3fd4669bd3755ec2c8aeb6e0c946a9588f3c96f0ef5191f439b9ebfd04efd9cf
- evidence_id: wdmsor-identity
  kind: database
  reference: https://www.rcsb.org/structure/1E18
  locator: RCSB 1E18 version 2.0 small molecules and linked CCD DC9 identity
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Remediated 1E18 represents the cofactor as bis-molybdopterin guanine dinucleotide
    oxo tungsten, CCD DC9, with W=O in its component representation. This resolves
    the primary abstract wording that names only an additional oxygen ligand.
  snapshot_sha256: 2c66703be9182f4bbb29daae0915b2c4d5854975eb06affb325927777ded5dc2
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: 13d03380c23a28328205003bdf6d661dded9562cba947c3ab5ac14551f96311e
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/vendored-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-site-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: schema-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/schema-batch-15.log
  locator: Complete curator-run output independently inspected by reviewer
  accessed_at: '2026-12-11T07:14:31Z'
  support: context_only
  summary: Structural result is recorded separately from the scientific assessment.
  snapshot_sha256: f95cf9d3e8359f39e5c8305e269aebac06a6b2f316380470f0724a16c2597ce4
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor and chemical-state identity
  outcome: supported
  summary: CHEBI:61128 issuing projection is oxotungsten bis-MGD, distinct from non-nucleotide
    tungstopterin. Remediated PDB 1E18 component DC9 independently confirms oxo W
    and the matching scaffold. Ser147 is an additional protein ligand; protonation
    and catalytic redox intermediates are not inferred.
  target_ids:
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - chemical
  - record
- assessment_id: wdmsor-cofactor-association
  area: graph
  topic: Edge wdmsor-cofactor-association
  outcome: supported
  summary: Primary crystallography/spectroscopy support W coordination by two pyranopterin
    dithiolenes, serine and oxygen. RCSB 1E18 version 2.0 and CCD DC9 resolve that
    oxygen as the oxotungsten component of the reference scaffold, avoiding unsupported
    extrapolation from the abstract wording alone.
  target_ids:
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - pmid-10835270
  - wdmsor-identity
  - record
- assessment_id: wdmsor-dmso-reduction
  area: graph
  topic: Edge wdmsor-dmso-reduction
  outcome: supported
  summary: The primary experimental comparison reports DMSO reduction by W-substituted
    R. capsulatus DMSOR and no significant reverse DMS oxidation. The one-direction
    CATALYZES edge preserves that distinction and does not assign a bond-level oxygen-transfer
    path.
  target_ids:
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - pmid-10835270
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: This is experimental W substitution in an enzyme normally using Mo, not
    an obligatory physiological W requirement. Binding and solution turnover are separate
    observations; isolated cofactor sufficiency and reversibility are excluded.
  target_ids:
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - pmid-10835270
  - wdmsor-identity
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The structural and functional edges adequately connect the bound W core
    to the measured protein endpoint under the selected conditions. No elementary
    intermediates are needed for this declared scope.
  target_ids:
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - pmid-10835270
  - wdmsor-identity
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:w-bis-mgd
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
    history in data/cofactors/w-bis-mgd.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.
  selection: 'Explicit single-record selection from the ten-record molybdenum, tungsten,
    heme and nickel-iron cluster tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:w-bis-mgd
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Scientific access comprises the inspected primary abstract and declared chemical-identity
  resources; no complete primary article or raw crystallographic/spectroscopic reanalysis
  is claimed. Additional official RCSB 1E18/DC9 identity pages inspected. The pinned
  issuing ChEBI projection is used where live ChEBI access failed.
- Exact solution speciation or enzyme-bound protonation is not established merely
  by a reference-form chemical identifier.
- This verdict covers graph additions and history only; it neither replaces earlier
  reviews nor resolves unrelated legacy findings.
- Three native tests were skipped in the observed gate. Required executed checks passed;
  skipped cases are not treated as scientific verification.
- All 16 selected source artifact hashes match the pinned manifest and durable local
  object bytes. Matching receipt object and record hashes were independently verified.
  Drive publication remains pending; successful sharing is not claimed. Twelve metadata
  abstracts, two rendered primary-text responses and two official database response
  artifacts are distinguished by access scope. No full text is included in this review
  bundle.
notes:
- No confirmed findings or proposed edits in this bounded scope. No data, code, history,
  Git refs or GitHub objects were changed by this reviewer.
- Native and site checks establish structural consistency; the primary-source assessments
  provide the separate scientific judgement.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
```
