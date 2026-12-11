# Causal graph batch 08 review checkpoint — 11 December 2026

This dated checkpoint covers the graph additions to three records at commit `01b37411830657e1fb3aecbae460bbdbf677f3a4`, after merging the 122-record corpus. All three independent scientific reviews have `pass_with_limitations` verdicts and no confirmed findings. The declared scope is each record’s `/causal_graphs` additions and preservation of prior fields/history; legacy cross-corpus claims were not reassessed.

Coverage at this revision is 30 of 122 records, comprising 31 graphs and 52 edges. The other 92 records remain in the curation queue. The earlier 14-record report is a historical snapshot.

| Record | Scientific review | Structured source |
| --- | --- | --- |
| CofactorMech:bacillithiol | [Markdown](../../reviews/structured/20261211T044038Z-bacillithiol-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T044038Z-bacillithiol-causal-independent/review.yaml) |
| CofactorMech:glutathione | [Markdown](../../reviews/structured/20261211T044038Z-glutathione-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T044038Z-glutathione-causal-independent/review.yaml) |
| CofactorMech:mycothiol | [Markdown](../../reviews/structured/20261211T044038Z-mycothiol-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T044038Z-mycothiol-causal-independent/review.yaml) |

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). Hosted checks for the scientific-input commit also passed; deployment was skipped. These structural checks are separate from the scientific reviews.

Selected evidence is retained and registered locally. New shared-library publication attempts returned pending receipts; successful Drive publication is not claimed.

The independent merge integration review is a structural preservation review, not a scientific review: [Markdown](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.md) · [YAML](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.yaml).

See the [batch manifest](2026-12-11-batch-08.yaml) for sources and hashes and the [expanded coverage inventory](2026-12-11-expansion-coverage.yaml) for every record. PR #23 remains a draft.
