# Causal graph batch 07 review checkpoint — 11 December 2026

This dated checkpoint covers the graph additions to six records at commit `6a9a8e18c931101d8050e7bd25f7cd0febb4c083`, after merging the 122-record corpus. All six independent scientific reviews have `pass_with_limitations` verdicts and no confirmed findings. The declared scope is each record’s `/causal_graphs` additions and preservation of prior fields/history; legacy cross-corpus claims were not reassessed.

Coverage at this revision is 27 of 122 records, comprising 28 graphs and 47 edges. The other 95 records remain in the curation queue. The earlier 14-record report is a historical snapshot.

| Record | Scientific review | Structured source |
| --- | --- | --- |
| CofactorMech:cadmium | [Markdown](../../reviews/structured/20261211T042906Z-cadmium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-cadmium-causal-independent/review.yaml) |
| CofactorMech:calcium | [Markdown](../../reviews/structured/20261211T042906Z-calcium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-calcium-causal-independent/review.yaml) |
| CofactorMech:cerium | [Markdown](../../reviews/structured/20261211T042906Z-cerium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-cerium-causal-independent/review.yaml) |
| CofactorMech:lanthanum | [Markdown](../../reviews/structured/20261211T042906Z-lanthanum-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-lanthanum-causal-independent/review.yaml) |
| CofactorMech:magnesium | [Markdown](../../reviews/structured/20261211T042906Z-magnesium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-magnesium-causal-independent/review.yaml) |
| CofactorMech:pyrroloquinoline-quinone | [Markdown](../../reviews/structured/20261211T042906Z-pyrroloquinoline-quinone-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T042906Z-pyrroloquinoline-quinone-causal-independent/review.yaml) |

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). Hosted checks for the scientific-input commit also passed; deployment was skipped. These structural checks are separate from the scientific reviews.

Selected evidence is retained and registered locally. New shared-library publication attempts returned pending receipts; successful Drive publication is not claimed.

The independent merge integration review is a structural preservation review, not a scientific review: [Markdown](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.md) · [YAML](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.yaml).

See the [batch manifest](2026-12-11-batch-07.yaml) for sources and hashes and the [expanded coverage inventory](2026-12-11-expansion-coverage.yaml) for every record. PR #23 remains a draft.
