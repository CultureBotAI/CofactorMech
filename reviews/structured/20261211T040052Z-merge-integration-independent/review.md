# Independent adversarial integration review of the 122-record merge at f45ae0f

- Review: 20261211T040052Z-merge-integration-independent
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T03:53:45Z
- Finished UTC: 2026-12-11T04:00:52Z
- Reviewer: Codex independent_graph_review sub-agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

No confirmed actionable integration finding. The merge retains both branches, all prior graph/history/review bytes, exact historical-review provenance checks and a working 122-record native/catalogue gate. This is an implementation and preservation review, not a scientific verdict on upstream records.

## Scope And Provenance

Merge integration at the exact historical commit f45ae0fd918df07a80557efd22e5d8606ecb50af: complete parent-tree preservation plus 13 maintained implementation, documentation and regression-test surfaces.

Selection: All overlapping parent edits and new upstream implementation/test surfaces that interact with the existing native graph feature, plus unchanged graph schema/validator/site controls.
Coverage: full; 13 reviewed / 13 in the declared population.
Source: git_commit at Git base f45ae0fd918df07a80557efd22e5d8606ecb50af.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| integration:1 | README.md | maintained | README.md |
| integration:2 | justfile | maintained | justfile |
| integration:3 | src/cofactormech/schema/cofactormech.yaml | maintained | src/cofactormech/schema/cofactormech.yaml |
| integration:4 | src/cofactormech/validate.py | maintained | src/cofactormech/validate.py |
| integration:5 | src/cofactormech/seed_audit.py | maintained | src/cofactormech/seed_audit.py |
| integration:6 | src/cofactormech/site.py | maintained | src/cofactormech/site.py |
| integration:7 | src/cofactormech/site_templates/record.html | maintained | src/cofactormech/site_templates/record.html |
| integration:8 | scripts/prepare_review_sources.py | maintained | scripts/prepare_review_sources.py |
| integration:9 | tests/test_native.py | maintained | tests/test_native.py |
| integration:10 | tests/test_seed_evidence.py | maintained | tests/test_seed_evidence.py |
| integration:11 | tests/test_curated_evidence.py | maintained | tests/test_curated_evidence.py |
| integration:12 | tests/test_review_event_base.py | maintained | tests/test_review_event_base.py |
| integration:13 | tests/test_site.py | maintained | tests/test_site.py |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Expanded native integration gate | passed | True | integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13 | Lint, 122-record native validation, 696 source projections and 162 candidate dispositions passed; pytest: 300 passed, 3 skipped in 577.18 seconds. Structural validation does not establish scientific truth. |
| Governed-file verification | passed | True | integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13 | All 22 governed artifacts match the pinned claw revision. |
| Expanded catalogue build and integrity | passed | False | integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13 | Build and read-only integrity check succeeded for 122 records and 123 pages; local links, fragments and bound file hashes valid. |
| Independent full-tree integration preservation | passed | True | integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13 | Compared all four immutable Git trees. All 71 left-only and 308 right-only changed paths retain their originating parent mode/type/blob; shared edits are README.md and justfile. All parent paths and history/review blobs are preserved. |
| Independent inspected-input and site-source pin verification | passed | True | integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13 | 17 inspected input hashes and all 122 site source hashes equal the pinned merge blobs; manifest revision equals the full merge SHA. |

## Scientific And Domain Assessments

### Preservation of both branches and their review/history evidence

provenance: supported. Targets: integration:1, integration:2, integration:3, integration:4, integration:5, integration:6, integration:7, integration:8, integration:9, integration:10, integration:11, integration:12, integration:13.

The merge preserves all 108 upstream-added records and all 14 previously reviewed graph record bytes, including their histories. All history and retained-review blobs from both parents remain identical. The complete merged tree retains both parent path sets.

Merge f45ae0fd918df07a80557efd22e5d8606ecb50af; parents f2ca8dd421794e398ca9a05d396fd6df9358f025 and 1dda7641a8b00bed85e67435c209917c3895a172; merge base 1af737829b74a619610a7ee81972357d7fe178fd. The immutable tree comparison covers every tracked path, independent of filesystem ignore rules. All 14 graph records retain 14 graphs and 27 edges. This is byte preservation, not a renewed scientific assessment.

### README and task recipe integration

consistency: supported. Targets: integration:1, integration:2.

README retains causal mechanism guidance and describes the expanded 122-record catalogue. The merged justfile keeps positional argument forwarding with quoted "$@" for new-history while adding historical source preparation to tests and review-event checks. Neither branch feature is lost.

### Optional graph integration with expanded records

schema: supported. Targets: integration:3, integration:4, integration:9.

The graph schema, semantic validator and native graph tests match the reviewed prior branch exactly. Optional causal_graphs permits the 108 graphless upstream records while preserving validation of the 14 existing graphs. The expanded native gate validates all 122 records.

### Exact source-projection and pathway alias checks

grounding: supported. Targets: integration:5, integration:10.

Upstream seed auditing resolves MetaCyc aliases from the record chemical and requires ChEBI accession citations to match both that chemical reference and an actual matching pathway endpoint. Conjugate-form links continue to require exact ChEBI endpoints. The corresponding acceptance and rejection regressions coexist with the graph records.

### Expanded corpus regression compatibility

consistency: supported. Targets: integration:11.

The new curated-evidence regressions assert bounded upstream record properties without enforcing an obsolete corpus size or excluding the optional graph field. These checks preserve upstream behavior during integration; their assertions are not independent experimental source review.

### Historical review inputs retained across squashed upstream merges

provenance: supported. Targets: integration:8, integration:12.

Source preparation requests full nonzero historical SHAs and verifies the exact resolved commit after a fetch; it does not substitute HEAD. Tests cover unavailable historical review inputs, recovery from origin and offline reuse after recovery. Existing governed review validation remains intact.

### Mixed graph-bearing and graphless catalogue rendering

representation: supported. Targets: integration:6, integration:7, integration:13.

The unchanged site builder enumerates the corpus dynamically and binds source bytes to the current commit. Optional graph rendering remains intact. The actual merged catalogue contains 122 records and 123 validated pages; all downloaded source hashes equal the merge blobs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| code-1 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/README.md; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-2 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/justfile; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-3 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/schema/cofactormech.yaml; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-4 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/validate.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-5 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/seed_audit.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-6 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/site.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-7 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/site_templates/record.html; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-8 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/scripts/prepare_review_sources.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-9 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_native.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-10 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_seed_evidence.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-11 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_curated_evidence.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-12 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_review_event_base.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| code-13 | https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_site.py; Pinned file and relevant difference against the two merge parents | supports | Inspected the maintained integration surface and preserved prior causal implementation. |
| preservation | .temp/causal-expansion-20261211/review-merge/preservation.json; Full immutable Git trees, modes and blob IDs for merge, both parents and merge base | supports | All 108 upstream added records, 14 prior reviewed graph records, parent history/review blobs and parent tree paths are preserved. Only README.md and justfile changed on both branches. |
| pin-site | .temp/causal-expansion-20261211/review-merge/pin-and-site.json; Inspected inputs and generated site manifest against merge Git blobs | supports | All 17 inspected inputs and 122 generated site source hashes match the pinned merge; site manifest revision is the exact merge SHA. |
| native-gate | .temp/causal-expansion-20261211/check-merge.log; Complete curator-run just check output independently read by the reviewer | supports | Lint, 122-record native validation, 696 source projections and 162 candidate dispositions passed; pytest: 300 passed, 3 skipped in 577.18 seconds. Structural validation does not establish scientific truth. |
| vendored-gate | .temp/causal-expansion-20261211/check-vendored-merge.log; Complete curator-run governed-file verification output | supports | All 22 governed artifacts match the pinned claw revision. |
| site-gate | .temp/causal-expansion-20261211/site-check-merge.log; Complete curator-run generated catalogue integrity output | supports | 122 records and 123 pages; local links, fragments and bound file hashes valid. |
| prior-implementation | reviews/structured/20261210T084448Z-implementation-causal-independent/review.yaml; Previously retained independent implementation review and mutation negative controls | context_only | The causal implementation and associated regression-test bytes are unchanged. Prior negative controls are retained context, not rerun or reported as new integration testing. |

## Limits And Additional Notes

- Only 14 of 122 records have graphs at this pin; the 108 graphless records are an explicit remaining curation scope, not proof of graph coverage.
- The original 14 scientific review conclusions were preserved, not broadened to the added corpus or reissued as new scientific assessments.
- The full native, governed-file and catalogue checks were executed by the parent curator; this reviewer independently inspected their retained outputs and performed separate immutable-tree and source-hash checks.
- Prior implementation mutation checks were not repeated because their implementation and regression-test inputs are unchanged.
- Three native tests were skipped in the observed full gate; this report does not treat skipped cases as executed.
- No code/data edits, Git commits, GitHub mutations, scientific status promotions or curation history writes were made by this reviewer.
- Structured review validity is separate from biological truth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T040052Z-merge-integration-independent
kind: repository
repository: CultureBotAI/CofactorMech
title: Independent adversarial integration review of the 122-record merge at f45ae0f
started_at: '2026-12-11T03:53:45Z'
finished_at: '2026-12-11T04:00:52Z'
reviewer:
  identity: Codex independent_graph_review sub-agent
  kind: agent
  independence: independent
  independence_basis: Separate reviewer who did not author the merge or source changes;
    independently compared both parent trees, inspected integration code and gate
    outputs, and verified pinned input and generated site hashes. Earlier independent
    reviews of unchanged causal code are disclosed as context.
skill: .claude/skills/curate-cofactor/SKILL.md (independent PR review required by
  AGENTS.md)
completion: completed
verdict: pass_with_limitations
scientific_review: false
source:
  git_revision: f45ae0fd918df07a80557efd22e5d8606ecb50af
  state: git_commit
  inputs:
  - path: README.md
    sha256: 731bcdd0de7207d815659a9eca7fa4b0619e2cac5eaad78039f5fcfd9ae25b06
    role: target
  - path: docs/causal-graphs.md
    sha256: ae956282c9408683c1361834bc5945e79f6a15418b6d077f0e8e05dda90258db
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: justfile
    sha256: 0853575926a737a8a2ea1f817acb96017ba957702057d3d1e651a3be67ae5c45
    role: target
  - path: reviews/structured/20261210T084448Z-implementation-causal-independent/review.yaml
    sha256: 81bf2e111b9cbe7c7a2fa72398a358b3c8defd65af367adec468f87eaaa02f71
    role: context
  - path: scripts/check_review_event_base.py
    sha256: a94b2009fbeb94981b242e8fff29640ed4493fdb707f3f288cd88e00ef0b9699
    role: context
  - path: scripts/prepare_review_sources.py
    sha256: 86c21a92a91d0405955afbdcf53c35c7484efa1e42a32051901fea665e72a189
    role: target
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
    role: target
  - path: src/cofactormech/seed_audit.py
    sha256: e1add71cb45cfbcf24c3e67d62094029f513ac8d798774e94ba0862fea2a39fa
    role: target
  - path: src/cofactormech/site.py
    sha256: 5d250753893c69319391bf8333cd5cae392082ab5b20126d2f2a447389fc9287
    role: target
  - path: src/cofactormech/site_templates/record.html
    sha256: c9e9d263099607cee221e276bbd484a16e4d43fc77f57825975d0f7300bdc5a1
    role: target
  - path: src/cofactormech/validate.py
    sha256: e59582c5193bf7b8754a533e4b2a0867482a6dbdd17d3e7df68cf4ccceb5b60e
    role: target
  - path: tests/test_curated_evidence.py
    sha256: ff04c8bfe5457ac2ae1d9360a023b296216f33b2787f2efd4d976cc5e5fb13fa
    role: target
  - path: tests/test_native.py
    sha256: 60fcf9491cc38542276e61fb4faafe95743d0fbff1e21c3f9a4e9da1139d5d53
    role: target
  - path: tests/test_review_event_base.py
    sha256: 90b4063ca43b5c5f1fb954ea81718aff990a3c7df9082083a7ded418fad96238
    role: target
  - path: tests/test_seed_evidence.py
    sha256: 0e9e7e50909776a36c7b7893d537737ac8b6ad454569f73f1f24e5bf6fae2d6d
    role: target
  - path: tests/test_site.py
    sha256: 29e1ed7aadfce42643d7cbb3159d9c0773aeba66d25a9dc62fdea7812d65a349
    role: target
targets:
- target_id: integration:1
  path: README.md
  label: README.md
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: README.md
    role: maintained integration source
- target_id: integration:2
  path: justfile
  label: justfile
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: justfile
    role: maintained integration source
- target_id: integration:3
  path: src/cofactormech/schema/cofactormech.yaml
  label: src/cofactormech/schema/cofactormech.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/schema/cofactormech.yaml
    role: maintained integration source
- target_id: integration:4
  path: src/cofactormech/validate.py
  label: src/cofactormech/validate.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/validate.py
    role: maintained integration source
- target_id: integration:5
  path: src/cofactormech/seed_audit.py
  label: src/cofactormech/seed_audit.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/seed_audit.py
    role: maintained integration source
- target_id: integration:6
  path: src/cofactormech/site.py
  label: src/cofactormech/site.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/site.py
    role: maintained integration source
- target_id: integration:7
  path: src/cofactormech/site_templates/record.html
  label: src/cofactormech/site_templates/record.html
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: src/cofactormech/site_templates/record.html
    role: maintained integration source
- target_id: integration:8
  path: scripts/prepare_review_sources.py
  label: scripts/prepare_review_sources.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: scripts/prepare_review_sources.py
    role: maintained integration source
- target_id: integration:9
  path: tests/test_native.py
  label: tests/test_native.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_native.py
    role: maintained integration source
- target_id: integration:10
  path: tests/test_seed_evidence.py
  label: tests/test_seed_evidence.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_seed_evidence.py
    role: maintained integration source
- target_id: integration:11
  path: tests/test_curated_evidence.py
  label: tests/test_curated_evidence.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_curated_evidence.py
    role: maintained integration source
- target_id: integration:12
  path: tests/test_review_event_base.py
  label: tests/test_review_event_base.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_review_event_base.py
    role: maintained integration source
- target_id: integration:13
  path: tests/test_site.py
  label: tests/test_site.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: tests/test_site.py
    role: maintained integration source
checks:
- check_id: native
  name: Expanded native integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  summary: 'Lint, 122-record native validation, 696 source projections and 162 candidate
    dispositions passed; pytest: 300 passed, 3 skipped in 577.18 seconds. Structural
    validation does not establish scientific truth.'
  scope_note: Executed by the parent curator at the merge state; reviewer independently
    inspected retained output and matched inspected inputs to the pinned merge. Actual
    exit codes confirmed by the parent.
- check_id: vendored
  name: Governed-file verification
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  summary: All 22 governed artifacts match the pinned claw revision.
  scope_note: Executed by the parent curator at the merge state; reviewer independently
    inspected retained output and matched inspected inputs to the pinned merge. Actual
    exit codes confirmed by the parent.
- check_id: site
  name: Expanded catalogue build and integrity
  command: just build-site && just check-site
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  summary: Build and read-only integrity check succeeded for 122 records and 123 pages;
    local links, fragments and bound file hashes valid.
  scope_note: Executed by the parent curator at the merge state; reviewer independently
    inspected retained output and matched inspected inputs to the pinned merge. Actual
    exit codes confirmed by the parent.
- check_id: preservation
  name: Independent full-tree integration preservation
  command: uv run python .temp/causal-expansion-20261211/review-merge/audit_preservation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  summary: Compared all four immutable Git trees. All 71 left-only and 308 right-only
    changed paths retain their originating parent mode/type/blob; shared edits are
    README.md and justfile. All parent paths and history/review blobs are preserved.
  scope_note: Mechanical preservation of the pinned trees; no scientific reassessment
    of upstream additions.
- check_id: pin-site
  name: Independent inspected-input and site-source pin verification
  command: python - (inline SHA-256 comparisons of inspected inputs and build/site/site-manifest.json
    against git show f45ae0fd918df07a80557efd22e5d8606ecb50af:<path>)
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  summary: 17 inspected input hashes and all 122 site source hashes equal the pinned
    merge blobs; manifest revision equals the full merge SHA.
  scope_note: Executed by the independent reviewer; retained result is pin-and-site.json.
evidence:
- evidence_id: code-1
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/README.md
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 731bcdd0de7207d815659a9eca7fa4b0619e2cac5eaad78039f5fcfd9ae25b06
- evidence_id: code-2
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/justfile
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 0853575926a737a8a2ea1f817acb96017ba957702057d3d1e651a3be67ae5c45
- evidence_id: code-3
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/schema/cofactormech.yaml
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: efdf5e2213e33d6f0590c22c6bbb59d6a69992a635ae89501e25344ddf0c3513
- evidence_id: code-4
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/validate.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: e59582c5193bf7b8754a533e4b2a0867482a6dbdd17d3e7df68cf4ccceb5b60e
- evidence_id: code-5
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/seed_audit.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: e1add71cb45cfbcf24c3e67d62094029f513ac8d798774e94ba0862fea2a39fa
- evidence_id: code-6
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/site.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 5d250753893c69319391bf8333cd5cae392082ab5b20126d2f2a447389fc9287
- evidence_id: code-7
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/src/cofactormech/site_templates/record.html
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: c9e9d263099607cee221e276bbd484a16e4d43fc77f57825975d0f7300bdc5a1
- evidence_id: code-8
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/scripts/prepare_review_sources.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 86c21a92a91d0405955afbdcf53c35c7484efa1e42a32051901fea665e72a189
- evidence_id: code-9
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_native.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 60fcf9491cc38542276e61fb4faafe95743d0fbff1e21c3f9a4e9da1139d5d53
- evidence_id: code-10
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_seed_evidence.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 0e9e7e50909776a36c7b7893d537737ac8b6ad454569f73f1f24e5bf6fae2d6d
- evidence_id: code-11
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_curated_evidence.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: ff04c8bfe5457ac2ae1d9360a023b296216f33b2787f2efd4d976cc5e5fb13fa
- evidence_id: code-12
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_review_event_base.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 90b4063ca43b5c5f1fb954ea81718aff990a3c7df9082083a7ded418fad96238
- evidence_id: code-13
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f45ae0fd918df07a80557efd22e5d8606ecb50af/tests/test_site.py
  locator: Pinned file and relevant difference against the two merge parents
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: Inspected the maintained integration surface and preserved prior causal
    implementation.
  snapshot_sha256: 29e1ed7aadfce42643d7cbb3159d9c0773aeba66d25a9dc62fdea7812d65a349
- evidence_id: preservation
  kind: validation
  reference: .temp/causal-expansion-20261211/review-merge/preservation.json
  locator: Full immutable Git trees, modes and blob IDs for merge, both parents and
    merge base
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: All 108 upstream added records, 14 prior reviewed graph records, parent
    history/review blobs and parent tree paths are preserved. Only README.md and justfile
    changed on both branches.
  snapshot_sha256: 4f511f58fe7b3cbdb9b264f3db798e227f56802ae546eccbda38352cd70f1e92
- evidence_id: pin-site
  kind: validation
  reference: .temp/causal-expansion-20261211/review-merge/pin-and-site.json
  locator: Inspected inputs and generated site manifest against merge Git blobs
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: All 17 inspected inputs and 122 generated site source hashes match the
    pinned merge; site manifest revision is the exact merge SHA.
  snapshot_sha256: 2c31cbe5dfbf73d25d33e0306c7a9dc2fb2695626fa18a54db73d70796fd2e61
- evidence_id: native-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-merge.log
  locator: Complete curator-run just check output independently read by the reviewer
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: 'Lint, 122-record native validation, 696 source projections and 162 candidate
    dispositions passed; pytest: 300 passed, 3 skipped in 577.18 seconds. Structural
    validation does not establish scientific truth.'
  snapshot_sha256: 0696c81fb03789968afa69dddc75882eba6380794028dd1c26faab90b189275c
- evidence_id: vendored-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/check-vendored-merge.log
  locator: Complete curator-run governed-file verification output
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: All 22 governed artifacts match the pinned claw revision.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
- evidence_id: site-gate
  kind: validation
  reference: .temp/causal-expansion-20261211/site-check-merge.log
  locator: Complete curator-run generated catalogue integrity output
  accessed_at: '2026-12-11T04:00:52Z'
  support: supports
  summary: 122 records and 123 pages; local links, fragments and bound file hashes
    valid.
  snapshot_sha256: db5817a3a6954daf721c1f1d37837d66548ebc388a43f293c6d1d21e8dac2a94
- evidence_id: prior-implementation
  kind: prior_review
  reference: reviews/structured/20261210T084448Z-implementation-causal-independent/review.yaml
  locator: Previously retained independent implementation review and mutation negative
    controls
  accessed_at: '2026-12-11T04:00:52Z'
  support: context_only
  summary: The causal implementation and associated regression-test bytes are unchanged.
    Prior negative controls are retained context, not rerun or reported as new integration
    testing.
  snapshot_sha256: 81bf2e111b9cbe7c7a2fa72398a358b3c8defd65af367adec468f87eaaa02f71
assessments:
- assessment_id: parent-preservation
  area: provenance
  topic: Preservation of both branches and their review/history evidence
  outcome: supported
  summary: The merge preserves all 108 upstream-added records and all 14 previously
    reviewed graph record bytes, including their histories. All history and retained-review
    blobs from both parents remain identical. The complete merged tree retains both
    parent path sets.
  details: Merge f45ae0fd918df07a80557efd22e5d8606ecb50af; parents f2ca8dd421794e398ca9a05d396fd6df9358f025
    and 1dda7641a8b00bed85e67435c209917c3895a172; merge base 1af737829b74a619610a7ee81972357d7fe178fd.
    The immutable tree comparison covers every tracked path, independent of filesystem
    ignore rules. All 14 graph records retain 14 graphs and 27 edges. This is byte
    preservation, not a renewed scientific assessment.
  target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  evidence_ids:
  - preservation
  - pin-site
- assessment_id: merged-entrypoints
  area: consistency
  topic: README and task recipe integration
  outcome: supported
  summary: README retains causal mechanism guidance and describes the expanded 122-record
    catalogue. The merged justfile keeps positional argument forwarding with quoted
    "$@" for new-history while adding historical source preparation to tests and review-event
    checks. Neither branch feature is lost.
  target_ids:
  - integration:1
  - integration:2
  evidence_ids:
  - code-1
  - code-2
  - preservation
  - native-gate
- assessment_id: native-graph
  area: schema
  topic: Optional graph integration with expanded records
  outcome: supported
  summary: The graph schema, semantic validator and native graph tests match the reviewed
    prior branch exactly. Optional causal_graphs permits the 108 graphless upstream
    records while preserving validation of the 14 existing graphs. The expanded native
    gate validates all 122 records.
  target_ids:
  - integration:3
  - integration:4
  - integration:9
  evidence_ids:
  - code-3
  - code-4
  - code-9
  - preservation
  - native-gate
  - prior-implementation
- assessment_id: seed-evidence
  area: grounding
  topic: Exact source-projection and pathway alias checks
  outcome: supported
  summary: Upstream seed auditing resolves MetaCyc aliases from the record chemical
    and requires ChEBI accession citations to match both that chemical reference and
    an actual matching pathway endpoint. Conjugate-form links continue to require
    exact ChEBI endpoints. The corresponding acceptance and rejection regressions
    coexist with the graph records.
  target_ids:
  - integration:5
  - integration:10
  evidence_ids:
  - code-5
  - code-10
  - native-gate
- assessment_id: upstream-regressions
  area: consistency
  topic: Expanded corpus regression compatibility
  outcome: supported
  summary: The new curated-evidence regressions assert bounded upstream record properties
    without enforcing an obsolete corpus size or excluding the optional graph field.
    These checks preserve upstream behavior during integration; their assertions are
    not independent experimental source review.
  target_ids:
  - integration:11
  evidence_ids:
  - code-11
  - native-gate
- assessment_id: review-source-restore
  area: provenance
  topic: Historical review inputs retained across squashed upstream merges
  outcome: supported
  summary: Source preparation requests full nonzero historical SHAs and verifies the
    exact resolved commit after a fetch; it does not substitute HEAD. Tests cover
    unavailable historical review inputs, recovery from origin and offline reuse after
    recovery. Existing governed review validation remains intact.
  target_ids:
  - integration:8
  - integration:12
  evidence_ids:
  - code-8
  - code-12
  - native-gate
  - vendored-gate
- assessment_id: catalogue
  area: representation
  topic: Mixed graph-bearing and graphless catalogue rendering
  outcome: supported
  summary: The unchanged site builder enumerates the corpus dynamically and binds
    source bytes to the current commit. Optional graph rendering remains intact. The
    actual merged catalogue contains 122 records and 123 validated pages; all downloaded
    source hashes equal the merge blobs.
  target_ids:
  - integration:6
  - integration:7
  - integration:13
  evidence_ids:
  - code-6
  - code-7
  - code-13
  - pin-site
  - site-gate
findings: []
actions: []
summary: No confirmed actionable integration finding. The merge retains both branches,
  all prior graph/history/review bytes, exact historical-review provenance checks
  and a working 122-record native/catalogue gate. This is an implementation and preservation
  review, not a scientific verdict on upstream records.
scope:
  description: 'Merge integration at the exact historical commit f45ae0fd918df07a80557efd22e5d8606ecb50af:
    complete parent-tree preservation plus 13 maintained implementation, documentation
    and regression-test surfaces.'
  selection: All overlapping parent edits and new upstream implementation/test surfaces
    that interact with the existing native graph feature, plus unchanged graph schema/validator/site
    controls.
  coverage: full
  population_size: 13
  reviewed_target_ids:
  - integration:1
  - integration:2
  - integration:3
  - integration:4
  - integration:5
  - integration:6
  - integration:7
  - integration:8
  - integration:9
  - integration:10
  - integration:11
  - integration:12
  - integration:13
  exclusions:
  - target: Scientific claims in the 108 upstream-added records and legacy cross-corpus
      relations
    reason: Explicitly excluded from this integration review; only byte preservation
      and structural compatibility were checked.
  - target: New corrinoid graphs or any curation after f45ae0fd918df07a80557efd22e5d8606ecb50af
    reason: Later work requires a separate pinned scientific review.
  - target: Remote CI, deployment, merge authorization and runtime workflow activation
    reason: Not established by the local integration checks.
limitations:
- Only 14 of 122 records have graphs at this pin; the 108 graphless records are an
  explicit remaining curation scope, not proof of graph coverage.
- The original 14 scientific review conclusions were preserved, not broadened to the
  added corpus or reissued as new scientific assessments.
- The full native, governed-file and catalogue checks were executed by the parent
  curator; this reviewer independently inspected their retained outputs and performed
  separate immutable-tree and source-hash checks.
- Prior implementation mutation checks were not repeated because their implementation
  and regression-test inputs are unchanged.
- Three native tests were skipped in the observed full gate; this report does not
  treat skipped cases as executed.
notes:
- No code/data edits, Git commits, GitHub mutations, scientific status promotions
  or curation history writes were made by this reviewer.
- Structured review validity is separate from biological truth.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/23
- https://github.com/CultureBotAI/CofactorMech/commit/f45ae0fd918df07a80557efd22e5d8606ecb50af
```
