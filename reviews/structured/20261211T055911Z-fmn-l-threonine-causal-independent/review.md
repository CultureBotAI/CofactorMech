# Independent review of fmn-l-threonine graph additions at 758eadb

- Review: 20261211T055911Z-fmn-l-threonine-causal-independent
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

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/fmn-l-threonine.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 758eadb77c40cb92d45affc0a38975ecdfade3a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:fmn-l-threonine | data/cofactors/fmn-l-threonine.yaml # /causal_graphs | maintained | fmn-l-threonine causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:fmn-l-threonine | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 548.29 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:fmn-l-threonine | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:fmn-l-threonine | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:fmn-l-threonine | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:fmn-l-threonine | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:fmn-l-threonine.

CHEBI:74347 is the free-amino-acid FMN-L-threonine reference, while CHEBI:74346 is its peptide residue. The amended graph explicitly distinguishes these entities and uses the reference moiety within a larger protein conjugate. Static covalent BINDS does not assert free-compound binding kinetics or identity of the complete conjugate.

### Edge nqrb-linkage

graph: supported. Targets: CofactorMech:fmn-l-threonine.

Primary peptide mass spectrometry and fragmentation directly support an FMN phosphate linkage to NqrB Thr235 in V. alginolyticus. The edge represents that covalent moiety without transferring V. cholerae residue numbering.

### Edge nqrc-linkage

graph: supported. Targets: CofactorMech:fmn-l-threonine.

The separate NqrC fluorescent peptide and post-source decay identify the corresponding attachment at Thr223. The graph does not collapse the two subunits or replace the peptide linkage with free FMN association.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:fmn-l-threonine.

Both sites are V. alginolyticus residue assignments from fluorescent peptides. No ApbE transferase reaction, electron-transfer pathway, physiological flavin redox distribution or reversible binding equilibrium is inferred.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:fmn-l-threonine.

The two covalent-association edges cover both measured subunits. A biosynthetic or respiratory activity edge would require different evidence and is not necessary for this structural-chemical endpoint.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:fmn-l-threonine.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/fmn-l-threonine.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/fmn-l-threonine/2026-12-11T054744Z-codex-causal-curator-b72089.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:74347; Pinned issuing ChEBI source projection in data/provenance/seed_sources.json, including the CHEBI:74346 is_substituent_group_from CHEBI:74347 relation; live current/legacy/API routes were unavailable | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json; results entry for fmn-l-threonine | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid11163785 | https://pubmed.ncbi.nlm.nih.gov/11163785/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Fluorescent peptides from Vibrio alginolyticus NqrB and NqrC contain FMN. MALDI-TOF and post-source decay assign phosphate-mediated covalent attachments at Thr235 and Thr223, respectively. |
| native-gate | .temp/causal-expansion-20261211/check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Primary abstract and pinned issuing-database projection were inspected. Live ChEBI retrieval failed; no fresh full-article, peptide-spectrum or complete protein-conjugate structure analysis is claimed.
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
review_id: 20261211T055911Z-fmn-l-threonine-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of fmn-l-threonine graph additions at 758eadb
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
  - path: data/cofactors/fmn-l-threonine.yaml
    sha256: 144a989846e71f94be06513a89dc6a0e69ab07758fd869848bdadb31aa9bf5be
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
  - path: history/records/fmn-l-threonine/2026-12-11T054744Z-codex-causal-curator-b72089.yaml
    sha256: 7c012f23fce715348ebbf71f720ece171cf11b7015142245b99d7b391992351a
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:fmn-l-threonine
  path: data/cofactors/fmn-l-threonine.yaml
  label: fmn-l-threonine causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fmn-l-threonine.yaml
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
  - CofactorMech:fmn-l-threonine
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
  - CofactorMech:fmn-l-threonine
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
  - CofactorMech:fmn-l-threonine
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
  - CofactorMech:fmn-l-threonine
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
  - CofactorMech:fmn-l-threonine
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/fmn-l-threonine.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 144a989846e71f94be06513a89dc6a0e69ab07758fd869848bdadb31aa9bf5be
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/fmn-l-threonine/2026-12-11T054744Z-codex-causal-curator-b72089.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 7c012f23fce715348ebbf71f720ece171cf11b7015142245b99d7b391992351a
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:74347
  locator: Pinned issuing ChEBI source projection in data/provenance/seed_sources.json,
    including the CHEBI:74346 is_substituent_group_from CHEBI:74347 relation; live
    current/legacy/API routes were unavailable
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json
  locator: results entry for fmn-l-threonine
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: a0e4846c00ce0e14c590957c1aa811432a88ad85e6c9b583cc8aaad0796befa5
- evidence_id: pmid11163785
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11163785/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Fluorescent peptides from Vibrio alginolyticus NqrB and NqrC contain FMN.
    MALDI-TOF and post-source decay assign phosphate-mediated covalent attachments
    at Thr235 and Thr223, respectively.
  snapshot_sha256: a9a0658eadc8e5d832525ea8212b6a81544094ded48ac6f9e4f2c95e8908f7ec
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
  summary: CHEBI:74347 is the free-amino-acid FMN-L-threonine reference, while CHEBI:74346
    is its peptide residue. The amended graph explicitly distinguishes these entities
    and uses the reference moiety within a larger protein conjugate. Static covalent
    BINDS does not assert free-compound binding kinetics or identity of the complete
    conjugate.
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - chemical
  - record
- assessment_id: nqrb-linkage
  area: graph
  topic: Edge nqrb-linkage
  outcome: supported
  summary: Primary peptide mass spectrometry and fragmentation directly support an
    FMN phosphate linkage to NqrB Thr235 in V. alginolyticus. The edge represents
    that covalent moiety without transferring V. cholerae residue numbering.
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - pmid11163785
  - record
- assessment_id: nqrc-linkage
  area: graph
  topic: Edge nqrc-linkage
  outcome: supported
  summary: The separate NqrC fluorescent peptide and post-source decay identify the
    corresponding attachment at Thr223. The graph does not collapse the two subunits
    or replace the peptide linkage with free FMN association.
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - pmid11163785
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: Both sites are V. alginolyticus residue assignments from fluorescent peptides.
    No ApbE transferase reaction, electron-transfer pathway, physiological flavin
    redox distribution or reversible binding equilibrium is inferred.
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - pmid11163785
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: The two covalent-association edges cover both measured subunits. A biosynthetic
    or respiratory activity edge would require different evidence and is not necessary
    for this structural-chemical endpoint.
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - pmid11163785
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:fmn-l-threonine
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
    history in data/cofactors/fmn-l-threonine.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:fmn-l-threonine
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Primary abstract and pinned issuing-database projection were inspected. Live ChEBI
  retrieval failed; no fresh full-article, peptide-spectrum or complete protein-conjugate
  structure analysis is claimed.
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
