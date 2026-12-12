# Mo-MCD preparation clarification — batch 18 review checkpoint

At scientific-input commit `2f9b2bdfffc246d1db21e4e38fa16d34da0dee0b`, the Mo-MCD graph explicitly identifies the isopropanol-containing 1VLB crystal preparation. It preserves the primary authors' oxidized Mo(VI) reference assignment and the existing water/hydroxide, component-name and truncated-model limitations. The excluded preparations are the distinct reduced and glycerol/ethylene-glycol Mo-site adducts. No new graph or cross-corpus relation was added.

Independent review confirmed one minor preparation-scope finding in [issue #62](https://github.com/CultureBotAI/CofactorMech/issues/62). The [original finding](../../reviews/structured/20261211T082527Z-mo-mcd-preparation-finding/review.md) remains immutable. The [successor review](../../reviews/structured/20261211T083008Z-mo-mcd-preparation-resolved/review.md) ([structured YAML](../../reviews/structured/20261211T083008Z-mo-mcd-preparation-resolved/review.yaml)) resolves that same finding with explicit lineage and a `pass_with_limitations` verdict. Legacy cross-corpus claims are outside this scientific review's scope.

Validation passed: `just check` (300 tests passed, 3 skipped), `just validate-schema`, `just check-vendored` (22 governed artifacts), `just build-site` and `just check-site` (122 records, 123 pages). The first vendored-check attempt failed on an upstream read timeout; its retained retry passed. Hosted checks at the scientific-input commit passed; deployment was skipped. The cumulative checker validated 127 review bundles in their declared scopes.

The [coverage inventory](2026-12-11-expansion-coverage.yaml) verifies matching independent reviews for all 116 graph-bearing records. Coverage remains 116/122 records, 117 graphs and 161 edges; the [six unresolved records](2026-12-11-remaining-evidence-gaps.md) still prevent completion of the goal. The [primary-evidence follow-up](2026-12-11-remaining-evidence-followup.md) records additional inspected routes and their limits.

The [batch manifest](2026-12-11-batch-18.yaml) retains the six selected evidence artifacts. Original, receipt and durable-object hashes match; Drive publication remains pending. The new primary source identifies archaeal GAOR2 as MCD and does not fill the Mo-MGD gap.

PR #23 remains a draft. No merge or external ChEBI posting was performed.
