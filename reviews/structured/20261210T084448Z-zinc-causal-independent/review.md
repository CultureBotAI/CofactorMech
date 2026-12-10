# Independent review of zinc causal-graph additions at ccead6a

- Review: 20261210T084448Z-zinc-causal-independent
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
| CofactorMech:zinc | data/cofactors/zinc.yaml # /causal_graphs | maintained | zinc causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:zinc | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. Structural results do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:zinc | All 22 governed artifacts match the immutable claw pin. |
| Generated site integrity | passed | False | CofactorMech:zinc | Read-only check passed for 14 records, 15 pages, local links and bound hashes. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:zinc | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |

## Scientific And Domain Assessments

### Exact cofactor anchor

identity: supported. Targets: CofactorMech:zinc.

The focal ChEBI ID and charge agree with the record and the metal species used in the cited context.

### Edge zinc-coordination

graph: supported. Targets: CofactorMech:zinc.

The protein-bound catalytic-site zinc and named ligands agree with the structural results.

### Edge vchca-catalysis

graph: supported. Targets: CofactorMech:zinc.

The catalytic edge matches the purified-enzyme assay, with uncatalyzed-rate subtraction and alkaline solution conditions.

### Edge bicarbonate-production

graph: supported. Targets: CofactorMech:zinc.

The downstream product is the bicarbonate-forming reaction characterized in the source; no unrelated physiological outcome is appended.

### Organism and assay generalization

scope: supported. Targets: CofactorMech:zinc.

Recombinant VchCA beta, accession WP_002051193.1, with source-matched in vitro conditions. No claim about microbial virulence or antimicrobial efficacy is made.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/zinc.yaml; /causal_graphs and /curation_history | supports | Complete record read; graph additions and append-only event compared with the base revision. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:29105; Entity name, net charge and cofactor role | supports | The graph anchor denotes the same divalent ion as the parent cofactor record. |
| paper-26627652 | https://pubmed.ncbi.nlm.nih.gov/26627652/; Primary-study abstract; retained CBORG Valency response | supports | Bibliographic identity and abstract match the privately retained primary full text. |
| zinc-fulltext | https://doi.org/10.1107/S1399004715018635; Sections 2.1, 2.3, 3.1, 3.2; Figure 3 and Table 2 | supports | Primary full text supports protein identity, coordination and the bicarbonate-forming kinetic assay. Crystal and solution conformations are distinguished. |

## Limits And Additional Notes

- The open active solution conformation is an interpretation, correctly separated from the observed closed crystal site. This review does not establish cellular zinc requirements.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait links, nor an all-record graph-completeness assessment.
- The native gate reports three skipped tests. Required schema/data/history, lint, seed and vendored gates completed successfully.
- External literature Drive publication was not re-verified; retained local source artifacts were checked by SHA-256 and source content.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084448Z-zinc-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of zinc causal-graph additions at ccead6a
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
  - path: data/cofactors/zinc.yaml
    sha256: 9599e4ad96174da643a08f3d6cca546e616c225c648ef13e397fa9505b96472b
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
- target_id: CofactorMech:zinc
  path: data/cofactors/zinc.yaml
  selector: /causal_graphs
  label: zinc causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/zinc.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:zinc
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
  - CofactorMech:zinc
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
  - CofactorMech:zinc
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
  - CofactorMech:zinc
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ccead6ac3a9dcdb394a2baeaea19422e8f76133e/data/cofactors/zinc.yaml
  locator: /causal_graphs and /curation_history
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Complete record read; graph additions and append-only event compared with
    the base revision.
  snapshot_sha256: 9599e4ad96174da643a08f3d6cca546e616c225c648ef13e397fa9505b96472b
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:29105
  locator: Entity name, net charge and cofactor role
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: The graph anchor denotes the same divalent ion as the parent cofactor record.
- evidence_id: paper-26627652
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26627652/
  locator: Primary-study abstract; retained CBORG Valency response
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Bibliographic identity and abstract match the privately retained primary
    full text.
  snapshot_sha256: 65e079e298d53cfa2b93c4a118fc103561049d95b95f1eaaf704bd45034d0a10
- evidence_id: zinc-fulltext
  kind: primary_source
  reference: https://doi.org/10.1107/S1399004715018635
  locator: Sections 2.1, 2.3, 3.1, 3.2; Figure 3 and Table 2
  accessed_at: '2026-12-10T08:44:48Z'
  support: supports
  summary: Primary full text supports protein identity, coordination and the bicarbonate-forming
    kinetic assay. Crystal and solution conformations are distinguished.
  snapshot_sha256: 48186b78f01f04f6c6cfa90fcb4f7d9f01078f66a6c9bc88124b901c13385350
assessments:
- assessment_id: identity
  area: identity
  topic: Exact cofactor anchor
  outcome: supported
  summary: The focal ChEBI ID and charge agree with the record and the metal species
    used in the cited context.
  target_ids:
  - CofactorMech:zinc
  evidence_ids:
  - chemical
  - record
- assessment_id: zinc-coordination
  area: graph
  topic: Edge zinc-coordination
  outcome: supported
  summary: The protein-bound catalytic-site zinc and named ligands agree with the
    structural results.
  target_ids:
  - CofactorMech:zinc
  evidence_ids:
  - zinc-fulltext
  - record
- assessment_id: vchca-catalysis
  area: graph
  topic: Edge vchca-catalysis
  outcome: supported
  summary: The catalytic edge matches the purified-enzyme assay, with uncatalyzed-rate
    subtraction and alkaline solution conditions.
  target_ids:
  - CofactorMech:zinc
  evidence_ids:
  - zinc-fulltext
  - record
- assessment_id: bicarbonate-production
  area: graph
  topic: Edge bicarbonate-production
  outcome: supported
  summary: The downstream product is the bicarbonate-forming reaction characterized
    in the source; no unrelated physiological outcome is appended.
  target_ids:
  - CofactorMech:zinc
  evidence_ids:
  - zinc-fulltext
  - record
- assessment_id: scope
  area: scope
  topic: Organism and assay generalization
  outcome: supported
  summary: Recombinant VchCA beta, accession WP_002051193.1, with source-matched in
    vitro conditions. No claim about microbial virulence or antimicrobial efficacy
    is made.
  target_ids:
  - CofactorMech:zinc
  evidence_ids:
  - record
  - paper-26627652
findings: []
actions: []
limitations:
- The open active solution conformation is an interpretation, correctly separated
  from the observed closed crystal site. This review does not establish cellular zinc
  requirements.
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
  - CofactorMech:zinc
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
