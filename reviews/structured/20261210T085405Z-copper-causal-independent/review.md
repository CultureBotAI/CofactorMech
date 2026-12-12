# Independent review of copper causal-graph additions at ce71358

- Review: 20261210T085405Z-copper-causal-independent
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
| CofactorMech:copper | data/cofactors/copper.yaml # /causal_graphs | maintained | copper causal graph |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, corpus, history, seed and test gates | passed | True | CofactorMech:copper | 243 tests passed and 3 skipped; lint, 14-record validation and seed audit passed. These structural checks do not establish scientific truth. |
| Pinned governance payload | passed | True | CofactorMech:copper | All 22 governed artifacts match the immutable claw pin. |
| Pinned input and prior-history preservation | passed | True | CofactorMech:copper | Input hashes match committed blobs; existing non-graph fields and all prior history events are unchanged. |

## Scientific And Domain Assessments

### Chemical reference identity

identity: supported. Targets: CofactorMech:copper.

The ChEBI anchor matches the supplied metal; assay and catalytic redox-state limitations are explicit.

### copper-coordination

graph: supported. Targets: CofactorMech:copper.

The structural statement and BINDS direction match the inspected primary abstract.

### cuznsod-catalysis

graph: supported. Targets: CofactorMech:copper.

The activity statement is restricted to the chemically inactivated enzyme and its copper reactivation, without generalizing to arbitrary metal-free preparations.

### Separate experiments and biological generalization

scope: supported. Targets: CofactorMech:copper.

The graph identifies separate structural and reactivation studies, acknowledges zinc as a co-component, and avoids inferred survival phenotypes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | https://github.com/CultureBotAI/CofactorMech/blob/ce713586927a147cb60ac29d95efbbed007b87ea/data/cofactors/copper.yaml; /causal_graphs and appended /curation_history event | supports | Complete file read; the graph and appended history event are the only record changes relative to ccead6a. |
| chemical | https://www.ebi.ac.uk/chebi/CHEBI:29036; Entity name, definition, formula, net charge and cofactor role | supports | The anchor is the named divalent metal ion. The graph does not assign that oxidation state throughout turnover. |
| paper-9405149 | https://pubmed.ncbi.nlm.nih.gov/9405149/; Primary-study abstract, active-site coordination | supports | The functional monomeric E. coli Cu,Zn-SOD structure identifies active-site Cu(II), including His61 coordination. |
| paper-7929223 | https://pubmed.ncbi.nlm.nih.gov/7929223/; Primary-study abstract, chemical inactivation and reactivation | supports | Cu(II) addition restores activity after diethyldithiocarbamate treatment; the reconstituted enzyme retains cyanide sensitivity. |

## Limits And Additional Notes

- Copper full texts were not inspected. Both claims are bounded to primary-study abstracts, independently checked through PubMed or a fresh Valency lookup.
- This is not a complete scientific review of legacy ingredient, pathway or protein-trait links, nor an all-record graph-completeness assessment.
- Native checks ran in the active worktree, while all reviewed input bytes were checked against the pinned commit. Three tests were skipped.
- No new site build or site-output review was performed for this data-only tranche. Shared-literature Drive publication was not re-verified; retained source artifact hashes were checked.
- No confirmed actionable findings in this bounded review. No GitHub issues were created, and no curation or status promotion was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T085405Z-copper-causal-independent
kind: record
repository: CultureBotAI/CofactorMech
title: Independent review of copper causal-graph additions at ce71358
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
  - path: data/cofactors/copper.yaml
    sha256: 3df7ed9816b0bb3af1c860b6fcd8b107f761fb017b9e5198893dd6fc5abfc371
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
- target_id: CofactorMech:copper
  path: data/cofactors/copper.yaml
  selector: /causal_graphs
  label: copper causal graph
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/copper.yaml
    role: maintained scientific record
checks:
- check_id: native
  name: Native lint, schema, corpus, history, seed and test gates
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - CofactorMech:copper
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
  - CofactorMech:copper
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
  - CofactorMech:copper
  summary: Input hashes match committed blobs; existing non-graph fields and all prior
    history events are unchanged.
  scope_note: Validation ran in the active worktree; reviewed input bytes were independently
    matched to the pinned commit. Other records are not scientifically assessed here.
evidence:
- evidence_id: record
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/ce713586927a147cb60ac29d95efbbed007b87ea/data/cofactors/copper.yaml
  locator: /causal_graphs and appended /curation_history event
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: Complete file read; the graph and appended history event are the only record
    changes relative to ccead6a.
  snapshot_sha256: 3df7ed9816b0bb3af1c860b6fcd8b107f761fb017b9e5198893dd6fc5abfc371
- evidence_id: chemical
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:29036
  locator: Entity name, definition, formula, net charge and cofactor role
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: The anchor is the named divalent metal ion. The graph does not assign that
    oxidation state throughout turnover.
- evidence_id: paper-9405149
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/9405149/
  locator: Primary-study abstract, active-site coordination
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: The functional monomeric E. coli Cu,Zn-SOD structure identifies active-site
    Cu(II), including His61 coordination.
  snapshot_sha256: 72b8023e67c8ba139230bf4831f32bd66a5eb508a73d0ae63ddfd95f6e0c1550
- evidence_id: paper-7929223
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7929223/
  locator: Primary-study abstract, chemical inactivation and reactivation
  accessed_at: '2026-12-10T08:54:05Z'
  support: supports
  summary: Cu(II) addition restores activity after diethyldithiocarbamate treatment;
    the reconstituted enzyme retains cyanide sensitivity.
  snapshot_sha256: 33dd4e81f4b77d9b2be3525751ca62375dcff1a955f3a873659ed3fff9ba299d
assessments:
- assessment_id: identity
  area: identity
  topic: Chemical reference identity
  outcome: supported
  summary: The ChEBI anchor matches the supplied metal; assay and catalytic redox-state
    limitations are explicit.
  target_ids:
  - CofactorMech:copper
  evidence_ids:
  - chemical
  - record
- assessment_id: coordination
  area: graph
  topic: copper-coordination
  outcome: supported
  summary: The structural statement and BINDS direction match the inspected primary
    abstract.
  target_ids:
  - CofactorMech:copper
  evidence_ids:
  - paper-9405149
  - record
- assessment_id: catalysis
  area: graph
  topic: cuznsod-catalysis
  outcome: supported
  summary: The activity statement is restricted to the chemically inactivated enzyme
    and its copper reactivation, without generalizing to arbitrary metal-free preparations.
  target_ids:
  - CofactorMech:copper
  evidence_ids:
  - paper-7929223
  - record
- assessment_id: scope
  area: scope
  topic: Separate experiments and biological generalization
  outcome: supported
  summary: The graph identifies separate structural and reactivation studies, acknowledges
    zinc as a co-component, and avoids inferred survival phenotypes.
  target_ids:
  - CofactorMech:copper
  evidence_ids:
  - record
  - paper-9405149
  - paper-7929223
findings: []
actions: []
limitations:
- Copper full texts were not inspected. Both claims are bounded to primary-study abstracts,
  independently checked through PubMed or a fresh Valency lookup.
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
  - CofactorMech:copper
  exclusions:
  - target: Legacy related_records, research_gaps and non-graph evidence
    reason: Read for context and checked unchanged; their scientific assertions and
      upstream corpus targets were not independently reassessed.
  - target: Other cofactor records and later branch revisions
    reason: Outside this pinned, explicitly selected review.
```
