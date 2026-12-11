# Causal graph review checkpoint — 11 December 2026

This dated checkpoint covers the graph additions to seven records at commit `48d2a331486389bff6a692edc742e15df736a990`, after merging the 122-record corpus. All seven independent scientific reviews have `pass_with_limitations` verdicts and no confirmed findings. The declared scope is each record’s `/causal_graphs` additions and preservation of prior fields/history; legacy cross-corpus claims were not reassessed.

Coverage at this revision is 21 of 122 records, comprising 22 graphs and 39 edges. The other 101 records remain in the curation queue. The earlier 14-record report is a historical snapshot.

| Record | Scientific review | Structured source |
| --- | --- | --- |
| CofactorMech:adenosylcobalamin | [Markdown](../../reviews/structured/20261211T041154Z-adenosylcobalamin-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-adenosylcobalamin-causal-independent/review.yaml) |
| CofactorMech:adenosylpseudocobalamin | [Markdown](../../reviews/structured/20261211T041256Z-adenosylpseudocobalamin-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041256Z-adenosylpseudocobalamin-causal-independent/review.yaml) |
| CofactorMech:cob-i-alamin | [Markdown](../../reviews/structured/20261211T041154Z-cob-i-alamin-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-cob-i-alamin-causal-independent/review.yaml) |
| CofactorMech:methylcobalamin | [Markdown](../../reviews/structured/20261211T041154Z-methylcobalamin-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-methylcobalamin-causal-independent/review.yaml) |
| CofactorMech:nadh | [Markdown](../../reviews/structured/20261211T041154Z-nadh-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-nadh-causal-independent/review.yaml) |
| CofactorMech:nadp | [Markdown](../../reviews/structured/20261211T041154Z-nadp-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-nadp-causal-independent/review.yaml) |
| CofactorMech:nadph | [Markdown](../../reviews/structured/20261211T041154Z-nadph-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T041154Z-nadph-causal-independent/review.yaml) |

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). Hosted checks for the scientific-input commit also passed; deployment was skipped. These structural checks are separate from the scientific reviews.

Selected evidence is retained and registered locally. New shared-library publication attempts returned pending receipts; successful Drive publication is not claimed.

The independent merge integration review is a structural preservation review, not a scientific review: [Markdown](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.md) · [YAML](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.yaml).

See the [batch manifest](2026-12-11-batch-06.yaml) for sources and hashes and the [expanded coverage inventory](2026-12-11-expansion-coverage.yaml) for every record. PR #23 remains a draft.
