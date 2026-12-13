# First map decision for the cofactor catalogue

Evaluated 13 December 2026 using the [published 122-record corpus](https://github.com/CultureBotAI/CofactorMech/tree/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/data/cofactors). An appropriate question for a text-map trial is “Which other records describe a similar chemical form or attachment when their names differ?” All 122 records have distinct IDs, nonempty names and descriptions. Each would have one labelled point linking to its existing catalogue record. The three catalogue categories can overlap and should remain available as filters.

**Trial a text map locally.** Use the fleet’s pinned semantic-text pipeline on the name and curated description. There is a concrete reason to explore descriptions. A literal substring comparison on the frozen records gave the following results. Each row counts records. A record may occur in more than one row.

| Query | Existing name and identifier search | Description contains the term |
|---|---:|---:|
| oxidized | 0 | 6 |
| reduced | 0 | 12 |
| covalently | 0 | 9 |
| stereoisomer | 0 | 2 |

The four examples measure text availability. Semantic neighbour quality and the benefit of displaying points in two dimensions are still unmeasured. In the first trial, compare neighbours from the original descriptions and from descriptions with repeated catalogue wording removed. An identity introduction occurs in 98 descriptions and the same qualification sentence occurs in 84. Keep each original description available on the record page. For these browsing questions, inspect a few returned records and compare the shared map with a simple search over descriptions. Use that comparison to decide whether a public map adds value. [Current search fields](https://github.com/CultureBotAI/CofactorMech/blob/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/src/cofactormech/site_templates/catalogue.html#L37) · [Fleet map plan](https://github.com/CultureBotAI/CultureBotAI.github.io/blob/7d495f3f714e58cee670dd1fb2a99998b2d1df03/_fleet/reviews/maps-and-causal-diagrams-20261211/map-unification-plan.md)

**Defer the chemical map.** All 122 records have distinct ChEBI identifiers. Of the two ChEBI accessions with a saved SMILES string in the repository’s frozen source bundle, one matches a record’s own chemical identifier (CHEBI:157765). The other, CHEBI:157767, is cited as a comparator. This gives one exact structure candidate among 122 catalogue records before any parsing or fingerprint checks. Counts apply to this source bundle. A future structure map needs a versioned set of compatible structures, a decision on chemical forms and a reported denominator. The open chemical-anchor issue documents cases where the identifier describes a free species and the record discusses a bound group. [Frozen source bundle](https://github.com/CultureBotAI/CofactorMech/blob/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/data/provenance/seed_sources.json) · [Chemical-anchor issue](https://github.com/CultureBotAI/CofactorMech/issues/44)

## Reproduce the comparison

From a checkout containing source commit `73e633bd2986ccc0cb46804cb11a8e74d60fc20d`, run:

```sh
python3 scripts/adhoc/evaluate_first_map.py
```

The standard-library script reads the frozen Git blobs and emits the counts, matched structure record IDs and out-of-catalogue snapshot accessions. It uses the public catalogue’s case-insensitive substring rule. Description hits use the same rule on the original description only. No downloads or embeddings are required.
