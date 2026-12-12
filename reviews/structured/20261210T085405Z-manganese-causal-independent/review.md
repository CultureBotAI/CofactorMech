# Independent review of manganese causal-graph additions at ce71358

- Review: 20261210T085405Z-manganese-causal-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:49:14Z
- Finished UTC: 2026-12-10T08:54:05Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two directed edges are supported within their stated experimental scope. This verdict covers /causal_graphs at the pinned commit and does not reassess all legacy relations or later additions.

## Scope And Provenance

Scientific review of the complete /causal_graphs addition in this one record, with identity and history-preservation cross-checks.

Selection: Explicit one-record selection from the copper/manganese graph tranche in draft PR #23.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce713586927a147cb60ac29d95efbbed007b87ea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:manganese | data/cofactors/manganese.yaml # /causal_graphs | maintained | manganese causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:manganese | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. These structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:manganese | All 22 governed artifacts match the immutable claw pin. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:manganese | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |

## Scientific And Domain Assessments

### Chemical reference identity

identity: supported. Targets: CofactorMech:manganese.

The ChEBI anchor matches the supplied metal; assay and catalytic redox-state limitations are explicit.

### manganese-binding

graph: supported. Targets: CofactorMech:manganese.

Metal uptake and reconstituted enzyme analysis support incorporation; the edge does not assert a fixed oxidation state during catalysis.

### soda-catalysis

graph: supported. Targets: CofactorMech:manganese.

The final paragraph of section 3.5 supports recovered activity comparable to directly isolated metallated enzyme; section 2.18 identifies the assay.

### Strain, preparation and mechanistic uncertainty

scope: supported. Targets: CofactorMech:manganese.

The BW25113 delta-sodA expression context is correct. The graph keeps proposed subunit dissociation outside established causal steps and does not infer cellular protection.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ce713586927a147cb60ac29d95efbbed007b87ea/data/cofactors/manganese.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the graph and appended history event are the only record changes relative to ccead6a. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:29035; Entity name, definition, formula, net charge and cofactor role | supports | The anchor is the named divalent metal ion. The graph does not assign that oxidation state throughout turnover. |
| paper-21044611 | https://pubmed.ncbi.nlm.nih.gov/21044611/; Bibliographic identity and primary-study abstract | supports | Identity matches DOI 10.1016/j.abb.2010.10.021 and the inspected PMC author manuscript. |
| manganese-fulltext | https://pmc.ncbi.nlm.nih.gov/articles/PMC3018548/; Sections 2.3-2.8, 2.14, 2.18, 3.2.1 and 3.5; Figure 4 caption | supports | The reconstituted preparation has approximately one manganese per active site and high measured SOD activity; the strain and MnCl2 reagent are specified. |

## Limits And Additional Notes

- Primary full text was inspected as the PMC author manuscript via retained and independently refreshed text extraction. This review does not extend to all proposed metal-uptake mechanisms or cellular phenotypes.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait links, nor an all-record graph-completeness assessment.
- Native checks ran in the active worktree, while all reviewed input bytes were checked against the pinned commit. Three tests were skipped.
- No new site build or site-output review was performed for this data-only tranche. Shared-literature Drive publication was not re-verified; retained source artifact hashes were checked.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T085405Z-manganese-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of manganese causal-graph additions at ce71358
started_at: '2026-12-10T08:49:14Z'
finished_at: '2026-12-10T08:54:05Z'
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
  git_revision: ce713586927a147cb60ac29d95efbbed007b87ea
  state: git_commit
  inputs:
  - path: data/cofactors/manganese.yaml
    sha256: 9957b602ebab8367461113a4940cf7730d828d5f3097566cf0277ae40aa16610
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
- target_id: CofactorMech:manganese
  path: data/cofactors/manganese.yaml
  selector: /causal_graphs
  label: manganese causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/manganese.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:manganese
  summary: 243 tests passed and 3 skipped; lint, 14-record validation and seed audit
    passed. These structural checks do not establish scientific truth.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: vendored
  name: Pinned governance payload
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:manganese
  summary: All 22 governed artifacts match the immutable claw pin.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
- check_id: pin
  name: Pinned input and prior-history preservation
  command: uv run python .temp/causal-20261210/review-copper-manganese/verify_pin.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:manganese
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ce713586927a147cb60ac29d95efbbed007b87ea/data/cofactors/manganese.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: Complete file read; the graph and appended history event are the only record
    changes relative to ccead6a.
  snapshot_sha256: 9957b602ebab8367461113a4940cf7730d828d5f3097566cf0277ae40aa16610
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:29035
  locator: Entity name, definition, formula, net charge and cofactor role
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: The anchor is the named divalent metal ion. The graph does not assign that
    oxidation state throughout turnover.
- evidence_id: paper-21044611
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/21044611/
  locator: Bibliographic identity and primary-study abstract
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: Identity matches DOI 10.1016/j.abb.2010.10.021 and the inspected PMC author
    manuscript.
  snapshot_sha256: 07dc94e6855b42366bdbf868a65c9abffa6c165f04fbfdb28a87c5a042637f03
- evidence_id: manganese-fulltext
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3018548/
  locator: Sections 2.3-2.8, 2.14, 2.18, 3.2.1 and 3.5; Figure 4 caption
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: The reconstituted preparation has approximately one manganese per active
    site and high measured SOD activity; the strain and MnCl2 reagent are specified.
  snapshot_sha256: fa4a35d849b95e27ff0eff9fdfbb0d71d94985a049c64656299f18d1d3d74733
assessments:
- assessment_id: identity
  area: identity
  topic: Chemical reference identity
  outcome: supported
  summary: The ChEBI anchor matches the supplied metal; assay and catalytic redox-state
    limitations are explicit.
  target_ids:
  - CofactorMech:manganese
  evidence_ids:
  - chemical
  - record
- assessment_id: incorporation
  area: graph
  topic: manganese-binding
  outcome: supported
  summary: Metal uptake and reconstituted enzyme analysis support incorporation; the
    edge does not assert a fixed oxidation state during catalysis.
  target_ids:
  - CofactorMech:manganese
  evidence_ids:
  - manganese-fulltext
  - record
- assessment_id: catalysis
  area: graph
  topic: soda-catalysis
  outcome: supported
  summary: The final paragraph of section 3.5 supports recovered activity comparable
    to directly isolated metallated enzyme; section 2.18 identifies the assay.
  target_ids:
  - CofactorMech:manganese
  evidence_ids:
  - manganese-fulltext
  - record
- assessment_id: scope
  area: scope
  topic: Strain, preparation and mechanistic uncertainty
  outcome: supported
  summary: The BW25113 delta-sodA expression context is correct. The graph keeps proposed
    subunit dissociation outside established causal steps and does not infer cellular
    protection.
  target_ids:
  - CofactorMech:manganese
  evidence_ids:
  - manganese-fulltext
  - record
findings: []
actions: []
limitations:
- Primary full text was inspected as the PMC author manuscript via retained and independently
  refreshed text extraction. This review does not extend to all proposed metal-uptake
  mechanisms or cellular phenotypes.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait
  links, nor an all-record graph-completeness assessment.
- Native checks ran in the active worktree, while all reviewed input bytes were checked
  against the pinned commit. Three tests were skipped.
- No new site build or site-output review was performed for this data-only tranche.
  Shared-literature Drive publication was not re-verified; retained source artifact
  hashes were checked.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
notes:
- No confirmed actionable findings in this bounded review. No GitHub issues were created,
  and no curation or status promotion was performed.
summary: The two directed edges are supported within their stated experimental scope.
  This verdict covers /causal_graphs at the pinned commit and does not reassess all
  legacy relations or later additions.
scope:
  description: Scientific review of the complete /causal_graphs addition in this one
    record, with identity and history-preservation cross-checks.
  selection: 'Explicit one-record selection from the copper/manganese graph tranche
    in draft PR #23.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - CofactorMech:manganese
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
