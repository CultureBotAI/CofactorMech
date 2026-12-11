# Causal graph batch 15 review checkpoint — 11 December 2026

This dated checkpoint covers the graph additions to ten records at commit `f0b46c77693bbe9f642ece2329e4f070e54c6119`, after merging the 122-record corpus. All ten independent scientific reviews have `pass_with_limitations` verdicts and no confirmed findings. The declared scope is each record’s `/causal_graphs` additions and preservation of prior fields/history; legacy cross-corpus claims were not reassessed.

Coverage at this revision is 92 of 122 records, comprising 93 graphs and 136 edges. The other 30 records remain in the curation queue. The earlier 14-record report is a historical snapshot.

| Record | Scientific review | Structured source |
| --- | --- | --- |
| CofactorMech:bis-molybdopterin-tungsten | [Markdown](../../reviews/structured/20261211T071431Z-bis-molybdopterin-tungsten-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-bis-molybdopterin-tungsten-causal-independent/review.yaml) |
| CofactorMech:fe-coproporphyrin-iii | [Markdown](../../reviews/structured/20261211T071431Z-fe-coproporphyrin-iii-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-fe-coproporphyrin-iii-causal-independent/review.yaml) |
| CofactorMech:ferroheme-d1 | [Markdown](../../reviews/structured/20261211T071431Z-ferroheme-d1-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-ferroheme-d1-causal-independent/review.yaml) |
| CofactorMech:mo-bis-mgd | [Markdown](../../reviews/structured/20261211T071431Z-mo-bis-mgd-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-mo-bis-mgd-causal-independent/review.yaml) |
| CofactorMech:mo-molybdopterin-sulfurated | [Markdown](../../reviews/structured/20261211T071431Z-mo-molybdopterin-sulfurated-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-mo-molybdopterin-sulfurated-causal-independent/review.yaml) |
| CofactorMech:mo-se-mcd | [Markdown](../../reviews/structured/20261211T071431Z-mo-se-mcd-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-mo-se-mcd-causal-independent/review.yaml) |
| CofactorMech:nickel-iron-sulfur-nife4s4 | [Markdown](../../reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent/review.yaml) |
| CofactorMech:nickel-iron-sulfur-nife4s5 | [Markdown](../../reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent/review.yaml) |
| CofactorMech:siroheme | [Markdown](../../reviews/structured/20261211T071431Z-siroheme-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-siroheme-causal-independent/review.yaml) |
| CofactorMech:w-bis-mgd | [Markdown](../../reviews/structured/20261211T071431Z-w-bis-mgd-causal-independent/review.md) | [YAML](../../reviews/structured/20261211T071431Z-w-bis-mgd-causal-independent/review.yaml) |

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). Hosted checks for the scientific-input commit also passed; deployment was skipped. These structural checks are separate from the scientific reviews.

Selected evidence is retained and registered locally. New shared-library publication attempts returned pending receipts; successful Drive publication is not claimed.

The independent merge integration review is a structural preservation review, not a scientific review: [Markdown](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.md) · [YAML](../../reviews/structured/20261211T040052Z-merge-integration-independent/review.yaml).

See the [batch manifest](2026-12-11-batch-15.yaml) for sources and hashes and the [expanded coverage inventory](2026-12-11-expansion-coverage.yaml) for every record. PR #23 remains a draft.
