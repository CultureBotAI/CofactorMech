# Causal graph batch 11 review checkpoint — 11 December 2026

This dated checkpoint covers the graph additions to ten records at commit `dff0393aaaabb9258407bce928514b6b09d04e0b`, after merging the 122-record corpus. All ten independent scientific reviews have `pass_with_limitations` verdicts and no confirmed findings. The declared scope is each record’s `/causal_graphs` additions and preservation of prior fields/history; legacy cross-corpus claims were not reassessed.

Coverage at this revision is 56 of 122 records, comprising 57 graphs and 92 edges. The other 66 records remain in the curation queue. The earlier 14-record report is a historical snapshot.

| Record | Scientific review | Structured source |
| --- | --- | --- |
| CofactorMech:coenzyme-f430 | [Markdown](../../reviews/structured/20261211T054024Z-coenzyme-f430-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-coenzyme-f430-causal-independent/review.yaml) |
| CofactorMech:dipyrromethane-cofactor | [Markdown](../../reviews/structured/20261211T054024Z-dipyrromethane-cofactor-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-dipyrromethane-cofactor-causal-independent/review.yaml) |
| CofactorMech:l-topaquinone | [Markdown](../../reviews/structured/20261211T054024Z-l-topaquinone-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-l-topaquinone-causal-independent/review.yaml) |
| CofactorMech:mio-cofactor | [Markdown](../../reviews/structured/20261211T054024Z-mio-cofactor-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-mio-cofactor-causal-independent/review.yaml) |
| CofactorMech:potassium | [Markdown](../../reviews/structured/20261211T054024Z-potassium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-potassium-causal-independent/review.yaml) |
| CofactorMech:prenyl-fmnh2 | [Markdown](../../reviews/structured/20261211T054024Z-prenyl-fmnh2-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-prenyl-fmnh2-causal-independent/review.yaml) |
| CofactorMech:s-adenosyl-l-methionine | [Markdown](../../reviews/structured/20261211T054024Z-s-adenosyl-l-methionine-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-s-adenosyl-l-methionine-causal-independent/review.yaml) |
| CofactorMech:sodium | [Markdown](../../reviews/structured/20261211T054024Z-sodium-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-sodium-causal-independent/review.yaml) |
| CofactorMech:tetrahydromonapterin | [Markdown](../../reviews/structured/20261211T054024Z-tetrahydromonapterin-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-tetrahydromonapterin-causal-independent/review.yaml) |
| CofactorMech:ttq-cofactor | [Markdown](../../reviews/structured/20261211T054024Z-ttq-cofactor-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T054024Z-ttq-cofactor-causal-independent/review.yaml) |

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). Hosted checks for the scientific-input commit also passed; deployment was skipped. These structural checks are separate from the scientific reviews.

Selected evidence is retained and registered locally. New shared-library publication attempts returned pending receipts; successful Drive publication is not claimed.

The independent merge integration review is a structural preservation review, not a scientific review: [Markdown](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.md) · [YAML](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.yaml).

See the [batch manifest](2026-12-11-batch-11.yaml) for sources and hashes and the [expanded coverage inventory](2026-12-11-expansion-coverage.yaml) for every record. PR #23 remains a draft.
