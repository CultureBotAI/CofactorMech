# Independent review of tetrahydrodictyopterin graph additions at 758eadb

- Review: 20261211T055911Z-tetrahydrodictyopterin-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T05:50:05Z
- Finished UTC: 2026-12-11T05:59:11Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/tetrahydrodictyopterin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.

Selection: Explicit single-record selection from the ten-record enzyme-cofactor tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 758eadb77c40cb92d45affc0a38975ecdfade3a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:tetrahydrodictyopterin | data/cofactors/tetrahydrodictyopterin.yaml # /causal_graphs | maintained | tetrahydrodictyopterin causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:tetrahydrodictyopterin | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 548.29 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:tetrahydrodictyopterin | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:tetrahydrodictyopterin | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:tetrahydrodictyopterin | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:tetrahydrodictyopterin | All ten input sets match the immutable pin. Ten graphs and fourteen edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:tetrahydrodictyopterin.

CHEBI:52447 specifies the D-threo side chain (1-prime R,2-prime R) while leaving ring C6 stereochemistry unspecified. The graph scopes the assayed DH4 preparation rather than asserting equal activity of every ring stereoisomer or equating it to the L-erythro BH4 comparator.

### Edge assay-cofactor-activity

graph: supported. Targets: CofactorMech:tetrahydrodictyopterin.

The characterized D. discoideum PAH experiment reports greater activity with DH4 than BH4 in vitro. ENABLES is an assay-limited cofactor activity statement. The later Ax2 genetic/pteridine study instead supports BH4 preference in vivo, so the graph correctly avoids physiological DH4 requirement.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:tetrahydrodictyopterin.

The enzyme characterization and the later Ax2 physiological interpretation are distinct studies. The abstract supports in vitro activity; it is not a basis to claim that every purification or assay protocol detail was independently verified.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:tetrahydrodictyopterin.

One conditional activity edge is sufficient for the declared enzyme assay. The explicit in vivo limitation is material and is retained; adding a universal physiological requirement would contradict the later study's interpretation.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:tetrahydrodictyopterin.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/tetrahydrodictyopterin.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/tetrahydrodictyopterin/2026-12-11T054832Z-codex-causal-curator-d383e6.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:52447; Official CHEBI:52447 IUPAC and InChI read through Tavily after direct current/legacy page access failed; pinned issuing projection corroborates name/formula/class. Bracket-damaged extracted SMILES were not used | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json; results entry for tetrahydrodictyopterin | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid18835579 | https://pubmed.ncbi.nlm.nih.gov/18835579/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Characterized Dictyostelium discoideum phenylalanine hydroxylase has greater activity with DH4 than BH4 under the reported in vitro conditions. Mammalian-like phenylalanine allostery is absent. |
| pmid21871890 | https://pubmed.ncbi.nlm.nih.gov/21871890/; Primary-study abstract and bibliographic metadata, preserved Valency response | supports | Genetic and pteridine measurements in D. discoideum Ax2 suggest BH4 is the preferred PAH cofactor in vivo and DH4 serves mainly as an antioxidant. This limits physiological extrapolation without contradicting the separate in vitro DH4 activity. |
| native-gate | .temp/causal-expansion-20261211/check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/site-check-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-12.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Both primary abstracts, the official ChEBI IUPAC/InChI via rendered extraction and the pinned issuing projection were inspected. Full experimental articles were not retrieved. PMID 21871890 original bytes were locally inspected; library registration was in progress at the scientific pin. The subsequently completed matching receipt verifies durable local registration with Drive publication pending.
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
review_id: 20261211T055911Z-tetrahydrodictyopterin-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of tetrahydrodictyopterin graph additions at 758eadb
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
  - path: data/cofactors/tetrahydrodictyopterin.yaml
    sha256: a25c658ebc695bb55b36ffdeaf95532b90a5059455bd0c86bbb2917f51717f83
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
  - path: history/records/tetrahydrodictyopterin/2026-12-11T054832Z-codex-causal-curator-d383e6.yaml
    sha256: 2fbbdb4279a70e9e4670ba5463f862cb4625910c69bf84409159151c4417f3fe
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:tetrahydrodictyopterin
  path: data/cofactors/tetrahydrodictyopterin.yaml
  label: tetrahydrodictyopterin causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydrodictyopterin.yaml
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
  - CofactorMech:tetrahydrodictyopterin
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
  - CofactorMech:tetrahydrodictyopterin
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
  - CofactorMech:tetrahydrodictyopterin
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
  - CofactorMech:tetrahydrodictyopterin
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
  - CofactorMech:tetrahydrodictyopterin
  summary: All ten input sets match the immutable pin. Ten graphs and fourteen edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/data/cofactors/tetrahydrodictyopterin.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: a25c658ebc695bb55b36ffdeaf95532b90a5059455bd0c86bbb2917f51717f83
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/758eadb77c40cb92d45affc0a38975ecdfade3a1/history/records/tetrahydrodictyopterin/2026-12-11T054832Z-codex-causal-curator-d383e6.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 2fbbdb4279a70e9e4670ba5463f862cb4625910c69bf84409159151c4417f3fe
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:52447
  locator: Official CHEBI:52447 IUPAC and InChI read through Tavily after direct current/legacy
    page access failed; pinned issuing projection corroborates name/formula/class.
    Bracket-damaged extracted SMILES were not used
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-12/pin-and-history.json
  locator: results entry for tetrahydrodictyopterin
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: a0e4846c00ce0e14c590957c1aa811432a88ad85e6c9b583cc8aaad0796befa5
- evidence_id: pmid18835579
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/18835579/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Characterized Dictyostelium discoideum phenylalanine hydroxylase has greater
    activity with DH4 than BH4 under the reported in vitro conditions. Mammalian-like
    phenylalanine allostery is absent.
  snapshot_sha256: b42981c7aeac2806c678833be7e9b1a7c9cb07695c02a16c3b92f37c68218d9e
- evidence_id: pmid21871890
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/21871890/
  locator: Primary-study abstract and bibliographic metadata, preserved Valency response
  accessed_at: '2026-12-11T05:59:11Z'
  support: supports
  summary: Genetic and pteridine measurements in D. discoideum Ax2 suggest BH4 is
    the preferred PAH cofactor in vivo and DH4 serves mainly as an antioxidant. This
    limits physiological extrapolation without contradicting the separate in vitro
    DH4 activity.
  snapshot_sha256: 195acd282b2e6105b9c846e512d7b41dceff3fbd728de2240b9459e75f185ba5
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
  summary: CHEBI:52447 specifies the D-threo side chain (1-prime R,2-prime R) while
    leaving ring C6 stereochemistry unspecified. The graph scopes the assayed DH4
    preparation rather than asserting equal activity of every ring stereoisomer or
    equating it to the L-erythro BH4 comparator.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  evidence_ids:
  - chemical
  - record
- assessment_id: assay-cofactor-activity
  area: graph
  topic: Edge assay-cofactor-activity
  outcome: supported
  summary: The characterized D. discoideum PAH experiment reports greater activity
    with DH4 than BH4 in vitro. ENABLES is an assay-limited cofactor activity statement.
    The later Ax2 genetic/pteridine study instead supports BH4 preference in vivo,
    so the graph correctly avoids physiological DH4 requirement.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  evidence_ids:
  - pmid18835579
  - pmid21871890
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: The enzyme characterization and the later Ax2 physiological interpretation
    are distinct studies. The abstract supports in vitro activity; it is not a basis
    to claim that every purification or assay protocol detail was independently verified.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  evidence_ids:
  - pmid18835579
  - pmid21871890
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One conditional activity edge is sufficient for the declared enzyme assay.
    The explicit in vivo limitation is material and is retained; adding a universal
    physiological requirement would contradict the later study's interpretation.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  evidence_ids:
  - pmid18835579
  - pmid21871890
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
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
    history in data/cofactors/tetrahydrodictyopterin.yaml at exact revision 758eadb77c40cb92d45affc0a38975ecdfade3a1.
  selection: 'Explicit single-record selection from the ten-record enzyme-cofactor
    tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:tetrahydrodictyopterin
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Both primary abstracts, the official ChEBI IUPAC/InChI via rendered extraction and
  the pinned issuing projection were inspected. Full experimental articles were not
  retrieved. PMID 21871890 original bytes were locally inspected; library registration
  was in progress at the scientific pin. The subsequently completed matching receipt
  verifies durable local registration with Drive publication pending.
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
