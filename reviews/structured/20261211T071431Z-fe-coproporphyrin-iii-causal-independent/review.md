# Independent review of fe-coproporphyrin-iii graph additions at f0b46c7

- Review: 20261211T071431Z-fe-coproporphyrin-iii-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T07:00:00Z
- Finished UTC: 2026-12-11T07:14:31Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 1 graph and 1 directed edge(s) are supported within their declared scope. No confirmed actionable finding in the additions or appended history. Legacy relations were not reassessed.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition and appended history in data/cofactors/fe-coproporphyrin-iii.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.

Selection: Explicit single-record selection from the ten-record molybdenum, tungsten, heme and nickel-iron cluster tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0b46c77693bbe9f642ece2329e4f070e54c6119.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:fe-coproporphyrin-iii | data/cofactors/fe-coproporphyrin-iii.yaml # /causal_graphs | maintained | fe-coproporphyrin-iii causal-graph additions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, source and tests | passed | True | CofactorMech:fe-coproporphyrin-iii | 122 records and source audit validated; lint passed; 300 tests passed and 3 skipped in 822.99 seconds. Structural validation is not scientific evidence. |
| Pinned governance payload | passed | True | CofactorMech:fe-coproporphyrin-iii | All 22 governed artifacts match the pinned claw revision. |
| Generated catalogue integrity | passed | False | CofactorMech:fe-coproporphyrin-iii | Build/check succeeded at the reviewed revision with 122 records and 123 pages; bound hashes, local links and fragments valid. |
| Closed LinkML schema | passed | True | CofactorMech:fe-coproporphyrin-iii | Closed LinkML schemas validated. |
| Independent exact input and append-only history verification | passed | True | CofactorMech:fe-coproporphyrin-iii | All ten input sets match the immutable pin. Ten graphs and twelve edges were added; prior fields, events and sidecars are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor and chemical-state identity

identity: supported. Targets: CofactorMech:fe-coproporphyrin-iii.

Official CHEBI:60454 structure and InChI specify Fe(II) coproporphyrinIII. The measured reduced bound tetrapyrrole is distinct from ferric coproheme, harderoheme and heme b; its consumed-substrate role is explicitly preserved rather than implying an unchanged permanent prosthetic group.

### Edge ferrous-coproheme-association

graph: supported. Targets: CofactorMech:fe-coproporphyrin-iii.

Anaerobic dithionite reduction followed by reductant removal and primary UV-visible/resonance Raman analysis support five-coordinate high-spin Fe(II) coproheme in HemQ. Figure 6 marker bands1467/1353 cm-1 substantiate coordination/spin and valence. SaHemQ identity follows the explicitly cited primary preparation study.

### Organism, preparation and experimental limits

scope: supported. Targets: CofactorMech:fe-coproporphyrin-iii.

The graph is S. aureus HemQ in a deliberately reduced in-vitro preparation. Rapid air oxidation is not assigned as O2-driven decarboxylation: the study did not observe vinyl formation in that reaction. Carboxyl protonation, physiological oxidant delivery and high-valent intermediates remain unresolved.

### Sufficiency for the declared experimental endpoint

completeness: supported. Targets: CofactorMech:fe-coproporphyrin-iii.

One state-specific association edge is adequate. Neither free-cofactor sufficiency nor a complete consumed-substrate pathway is required for this bounded structural/spectroscopic endpoint.

### Append-only native curation history

provenance: supported. Targets: CofactorMech:fe-coproporphyrin-iii.

The new event and sidecar agree; prior scientific fields, events and sidecars are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/fe-coproporphyrin-iii.yaml; /causal_graphs and appended /curation_history event | supports | Complete record read; scientific judgement is limited to the graph additions. Prior fields are unchanged. |
| history | https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/fe-coproporphyrin-iii/2026-12-11T065624Z-codex-causal-curator-27ff09.yaml; Complete appended AI-agent event sidecar | supports | Record, actor and EDIT event agree with the appended history entry; earlier history is preserved. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:60454; Live official identifier, name, formula, charge and structure; corresponding pinned source projection | supports | Chemical identity was independently checked. Ontology role membership was not treated as experimental mechanism evidence. |
| pin | .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json; results entry for fe-coproporphyrin-iii | supports | Pinned input hashes match; prior non-graph fields, history events and history sidecars are unchanged. |
| pmid-27982566 | https://pubmed.ncbi.nlm.nih.gov/27982566/; Primary metadata and complete abstract inspected; full article access not implied | supports | Primary abstract reports ferrous coproheme decarboxylase reactivity; the separately inspected rendered full text establishes the specific reduced association endpoint. |
| pmid-26083961 | https://pubmed.ncbi.nlm.nih.gov/26083961/; Primary metadata and complete abstract inspected; full article access not implied | supports | Primary preparation-study abstract identifies SaHemQ as S. aureus HemQ; this is reference 5 in the later ferrous-complex Methods. |
| copro-text | https://pmc.ncbi.nlm.nih.gov/articles/PMC5368639/; Rendered primary protein preparation and heme reduction Methods; UV-visible and resonance Raman Results; Figure 6 | supports | Anaerobic dithionite reduction and resonance Raman marker bands support the five-coordinate high-spin Fe(II) coproheme complex. Air exposure rapidly oxidizes it without propionate-to-vinyl conversion. |
| native-gate | .temp/causal-expansion-20261211/check-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| vendored-gate | .temp/causal-expansion-20261211/vendored-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| site-gate | .temp/causal-expansion-20261211/check-site-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |
| schema-gate | .temp/causal-expansion-20261211/schema-batch-15.log; Complete curator-run output independently inspected by reviewer | context_only | Structural result is recorded separately from the scientific assessment. |

## Limits And Additional Notes

- Both primary abstracts and relevant rendered primary Methods, Results and Figure 6 were inspected, with official chemical identity. Original article bytes and raw spectra were not reprocessed.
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
review_id: 20261211T071431Z-fe-coproporphyrin-iii-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of fe-coproporphyrin-iii graph additions at f0b46c7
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
  - path: data/cofactors/fe-coproporphyrin-iii.yaml
    sha256: 76cd4983d48234a9eeb9a73afb0e93eaee75de02ca48cf91637bc6eef2b2a981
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
  - path: history/records/fe-coproporphyrin-iii/2026-12-11T065624Z-codex-causal-curator-27ff09.yaml
    sha256: 58b9ea8ccedddf0ff74d7b33e97aa54e1db515f6516a8b049a8f3aba72e5d91b
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:fe-coproporphyrin-iii
  path: data/cofactors/fe-coproporphyrin-iii.yaml
  label: fe-coproporphyrin-iii causal-graph additions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fe-coproporphyrin-iii.yaml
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
  - CofactorMech:fe-coproporphyrin-iii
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
  - CofactorMech:fe-coproporphyrin-iii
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
  - CofactorMech:fe-coproporphyrin-iii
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
  - CofactorMech:fe-coproporphyrin-iii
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
  - CofactorMech:fe-coproporphyrin-iii
  summary: All ten input sets match the immutable pin. Ten graphs and twelve edges
    were added; prior fields, events and sidecars are unchanged.
  scope_note: Mechanical provenance check performed by this independent reviewer;
    it is not scientific validation.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/data/cofactors/fe-coproporphyrin-iii.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Complete record read; scientific judgement is limited to the graph additions.
    Prior fields are unchanged.
  snapshot_sha256: 76cd4983d48234a9eeb9a73afb0e93eaee75de02ca48cf91637bc6eef2b2a981
- evidence_id: history
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f0b46c77693bbe9f642ece2329e4f070e54c6119/history/records/fe-coproporphyrin-iii/2026-12-11T065624Z-codex-causal-curator-27ff09.yaml
  locator: Complete appended AI-agent event sidecar
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Record, actor and EDIT event agree with the appended history entry; earlier
    history is preserved.
  snapshot_sha256: 58b9ea8ccedddf0ff74d7b33e97aa54e1db515f6516a8b049a8f3aba72e5d91b
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:60454
  locator: Live official identifier, name, formula, charge and structure; corresponding
    pinned source projection
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Chemical identity was independently checked. Ontology role membership was
    not treated as experimental mechanism evidence.
- evidence_id: pin
  kind: validation
  reference: .temp/causal-expansion-20261211/review-batch-15/pin-and-history.json
  locator: results entry for fe-coproporphyrin-iii
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Pinned input hashes match; prior non-graph fields, history events and history
    sidecars are unchanged.
  snapshot_sha256: e5ce7f34703a8cff36187b94259b3b6ae45759b639701d92640bdbe70fb01709
- evidence_id: pmid-27982566
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/27982566/
  locator: Primary metadata and complete abstract inspected; full article access not
    implied
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Primary abstract reports ferrous coproheme decarboxylase reactivity; the
    separately inspected rendered full text establishes the specific reduced association
    endpoint.
  snapshot_sha256: f97a6f40ab572065e60b199ff9d28d1d8c4b718076ae80263eb193b3298a5328
- evidence_id: pmid-26083961
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26083961/
  locator: Primary metadata and complete abstract inspected; full article access not
    implied
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Primary preparation-study abstract identifies SaHemQ as S. aureus HemQ;
    this is reference 5 in the later ferrous-complex Methods.
  snapshot_sha256: 82bbc83238464530f3b28f3a260bd4a9393988ccdc50fe374f430a1962ee68f2
- evidence_id: copro-text
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5368639/
  locator: Rendered primary protein preparation and heme reduction Methods; UV-visible
    and resonance Raman Results; Figure 6
  accessed_at: '2026-12-11T07:14:31Z'
  support: supports
  summary: Anaerobic dithionite reduction and resonance Raman marker bands support
    the five-coordinate high-spin Fe(II) coproheme complex. Air exposure rapidly oxidizes
    it without propionate-to-vinyl conversion.
  snapshot_sha256: 8431ae2ab5f1751ea86b894e23bde06f30e020a9c8a6d6253f045722aab53458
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
  summary: Official CHEBI:60454 structure and InChI specify Fe(II) coproporphyrinIII.
    The measured reduced bound tetrapyrrole is distinct from ferric coproheme, harderoheme
    and heme b; its consumed-substrate role is explicitly preserved rather than implying
    an unchanged permanent prosthetic group.
  target_ids:
  - CofactorMech:fe-coproporphyrin-iii
  evidence_ids:
  - chemical
  - record
- assessment_id: ferrous-coproheme-association
  area: graph
  topic: Edge ferrous-coproheme-association
  outcome: supported
  summary: Anaerobic dithionite reduction followed by reductant removal and primary
    UV-visible/resonance Raman analysis support five-coordinate high-spin Fe(II) coproheme
    in HemQ. Figure 6 marker bands1467/1353 cm-1 substantiate coordination/spin and
    valence. SaHemQ identity follows the explicitly cited primary preparation study.
  target_ids:
  - CofactorMech:fe-coproporphyrin-iii
  evidence_ids:
  - pmid-27982566
  - pmid-26083961
  - copro-text
  - record
- assessment_id: scope
  area: scope
  topic: Organism, preparation and experimental limits
  outcome: supported
  summary: 'The graph is S. aureus HemQ in a deliberately reduced in-vitro preparation.
    Rapid air oxidation is not assigned as O2-driven decarboxylation: the study did
    not observe vinyl formation in that reaction. Carboxyl protonation, physiological
    oxidant delivery and high-valent intermediates remain unresolved.'
  target_ids:
  - CofactorMech:fe-coproporphyrin-iii
  evidence_ids:
  - pmid-27982566
  - pmid-26083961
  - copro-text
  - record
- assessment_id: sufficiency
  area: completeness
  topic: Sufficiency for the declared experimental endpoint
  outcome: supported
  summary: One state-specific association edge is adequate. Neither free-cofactor
    sufficiency nor a complete consumed-substrate pathway is required for this bounded
    structural/spectroscopic endpoint.
  target_ids:
  - CofactorMech:fe-coproporphyrin-iii
  evidence_ids:
  - pmid-27982566
  - pmid-26083961
  - copro-text
  - record
- assessment_id: provenance
  area: provenance
  topic: Append-only native curation history
  outcome: supported
  summary: The new event and sidecar agree; prior scientific fields, events and sidecars
    are unchanged.
  target_ids:
  - CofactorMech:fe-coproporphyrin-iii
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
    history in data/cofactors/fe-coproporphyrin-iii.yaml at exact revision f0b46c77693bbe9f642ece2329e4f070e54c6119.
  selection: 'Explicit single-record selection from the ten-record molybdenum, tungsten,
    heme and nickel-iron cluster tranche in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:fe-coproporphyrin-iii
  exclusions:
  - target: Legacy related_records, non-graph evidence, descriptions and research
      gaps
    reason: Entire record read for context and checked unchanged; their scientific
      claims and linked corpus targets were not reassessed.
  - target: Other records and later branch revisions
    reason: Outside this pinned single-record review.
limitations:
- Both primary abstracts and relevant rendered primary Methods, Results and Figure
  6 were inspected, with official chemical identity. Original article bytes and raw
  spectra were not reprocessed.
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
