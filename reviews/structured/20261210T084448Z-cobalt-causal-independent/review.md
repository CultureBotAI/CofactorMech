# Independent review of cobalt causal-graph additions at ccead6a

- Review: 20261210T084448Z-cobalt-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:39:00Z
- Finished UTC: 2026-12-10T08:44:48Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 3 directed edges are supported within the stated experimental scope. The verdict covers /causal_graphs at the pinned commit, not the entire record or the corpus.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition in this one record, with identity and history-preservation cross-checks.

Selection: Explicit record selected from the first three graph-bearing records in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ccead6ac3a9dcdb394a2baeaea19422e8f76133e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:cobalt | data/cofactors/cobalt.yaml # /causal_graphs | maintained | cobalt causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:cobalt | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural results do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:cobalt | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:cobalt | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:cobalt | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor anchor

identity: supported. Targets: CofactorMech:cobalt.

The focal ChEBI ID and charge agree with the record and the metal species used in the cited context.

### Edge cobalt-binding

graph: supported. Targets: CofactorMech:cobalt.

The binding edge correctly distinguishes the first loading event from the weaker second site.

### Edge metap-cleavage

graph: supported. Targets: CofactorMech:cobalt.

The activity edge is supported by anaerobic Co(II) reconstitution and substrate-kinetic observations.

### Edge excess-cobalt-inhibition

graph: supported. Targets: CofactorMech:cobalt.

The high-metal inhibition edge agrees with the reported titration behavior and is condition-specific.

### Organism and assay generalization

scope: supported. Targets: CofactorMech:cobalt.

Purified E. coli MetAP assays only. The explicit physiological-iron caveat prevents a cellular cobalt-requirement inference.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/cobalt.yaml; /causal_graphs and /curation_history | supports | Complete record read; graph additions and append-only event compared with the base revision. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:48828; Entity name, net charge and cofactor role | supports | The graph anchor denotes the same divalent ion as the parent cofactor record. |
| paper-10460163 | https://pubmed.ncbi.nlm.nih.gov/10460163/; Primary-study abstract; retained CBORG Valency response | supports | Primary abstract reports metal-dependent anaerobic activity and supports iron rather than cobalt as the likely cellular metal. |
| paper-10736182 | https://pubmed.ncbi.nlm.nih.gov/10736182/; Primary-study abstract; retained CBORG Valency response | supports | Primary abstract reports distinct metal-binding events and inhibition under excess metal. |

## Limits And Additional Notes

- Cobalt study full texts were not inspected; the graph is bounded to the primary-study abstracts, independently corroborated on PubMed.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait links, nor an all-record graph-completeness assessment.
- The native gate reports three skipped tests. Required schema/data/history, lint, seed and vendored gates completed successfully.
- External literature Drive publication was not re-verified; retained local source artifacts were checked by SHA-256 and source content.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084448Z-cobalt-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of cobalt causal-graph additions at ccead6a
started_at: '2026-12-10T08:39:00Z'
finished_at: '2026-12-10T08:44:48Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Separate context-aware reviewer; did not author the records
    or implementation and independently inspected pinned inputs, sources and tests.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: ccead6ac3a9dcdb394a2baeaea19422e8f76133e
  state: git_commit
  inputs:
  - path: data/cofactors/cobalt.yaml
    sha256: 5e6384848e7d4421275e501adc3cf951488a0dde6976c04167e5d9dc4d20780f
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: context
targets:
- target_id: CofactorMech:cobalt
  path: data/cofactors/cobalt.yaml
  selector: /causal_graphs
  label: cobalt causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cobalt.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cobalt
  summary: 243 tests passed and 3 skipped; lint, 14-record validation and seed audit
    passed. Structural results do not establish scientific truth.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cobalt
  summary: All 22 governed artifacts match the immutable claw pin.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: site
  name: Generated site integrity
  command: just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - CofactorMech:cobalt
  summary: Read-only check passed for 14 records, 15 pages, local links and bound
    hashes.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: pin
  name: Pinned input and prior-history preservation
  command: uv run python .temp/causal-20261210/review-first-three/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:cobalt
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/cobalt.yaml
  locator: /causal_graphs and /curation_history
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Complete record read; graph additions and append-only event compared with
    the base revision.
  snapshot_sha256: 5e6384848e7d4421275e501adc3cf951488a0dde6976c04167e5d9dc4d20780f
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:48828
  locator: Entity name, net charge and cofactor role
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: The graph anchor denotes the same divalent ion as the parent cofactor record.
- evidence_id: paper-10460163
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10460163/
  locator: Primary-study abstract; retained CBORG Valency response
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Primary abstract reports metal-dependent anaerobic activity and supports
    iron rather than cobalt as the likely cellular metal.
  snapshot_sha256: 07e604d48746acc8daf36fb495659d713120448d6a7d75e7bf5468a5a7ec481d
- evidence_id: paper-10736182
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10736182/
  locator: Primary-study abstract; retained CBORG Valency response
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Primary abstract reports distinct metal-binding events and inhibition under
    excess metal.
  snapshot_sha256: b8347f6bcc7a67655004c810d1621a098ea3aa17d51b56b94bf8c29ebaf00faa
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor anchor
  outcome: supported
  summary: The focal ChEBI ID and charge agree with the record and the metal species
    used in the cited context.
  target_ids:
  - CofactorMech:cobalt
  evidence_ids:
  - chemical
  - record
- assessment_id: cobalt-binding
  area: graph
  topic: Edge cobalt-binding
  outcome: supported
  summary: The binding edge correctly distinguishes the first loading event from the
    weaker second site.
  target_ids:
  - CofactorMech:cobalt
  evidence_ids:
  - paper-10736182
  - record
- assessment_id: metap-cleavage
  area: graph
  topic: Edge metap-cleavage
  outcome: supported
  summary: The activity edge is supported by anaerobic Co(II) reconstitution and substrate-kinetic
    observations.
  target_ids:
  - CofactorMech:cobalt
  evidence_ids:
  - paper-10460163
  - record
- assessment_id: excess-cobalt-inhibition
  area: graph
  topic: Edge excess-cobalt-inhibition
  outcome: supported
  summary: The high-metal inhibition edge agrees with the reported titration behavior
    and is condition-specific.
  target_ids:
  - CofactorMech:cobalt
  evidence_ids:
  - paper-10736182
  - record
- assessment_id: scope
  area: scope
  topic: Organism and assay generalization
  outcome: supported
  summary: Purified E. coli MetAP assays only. The explicit physiological-iron caveat
    prevents a cellular cobalt-requirement inference.
  target_ids:
  - CofactorMech:cobalt
  evidence_ids:
  - record
  - paper-10460163
  - paper-10736182
findings: []
actions: []
limitations:
- Cobalt study full texts were not inspected; the graph is bounded to the primary-study
  abstracts, independently corroborated on PubMed.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait
  links, nor an all-record graph-completeness assessment.
- The native gate reports three skipped tests. Required schema/data/history, lint,
  seed and vendored gates completed successfully.
- External literature Drive publication was not re-verified; retained local source
  artifacts were checked by SHA-256 and source content.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
notes:
- No confirmed actionable findings in this bounded review. No GitHub issues were created,
  and no curation or status promotion was performed.
summary: The 3 directed edges are supported within the stated experimental scope.
  The verdict covers /causal_graphs at the pinned commit, not the entire record or
  the corpus.
scope:
  description: Scientific review of the complete /causal_graphs addition in this one
    record, with identity and history-preservation cross-checks.
  selection: 'Explicit record selected from the first three graph-bearing records
    in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:cobalt
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
