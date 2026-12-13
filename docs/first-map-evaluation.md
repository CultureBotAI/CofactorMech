# First map decision for the cofactor catalogue

**Keep the public text map on hold.** An offline trial covered all 122 catalogue records with the fleet’s pinned semantic-text model. It tested whether descriptions help a reader find records that discuss similar chemical forms or attachment. Ordinary description search already finds examples missed by the public name and identifier search. On four queries, the trial did not establish a retrieval advantage that justifies a public two-dimensional map. [Published corpus](https://github.com/CultureBotAI/CofactorMech/tree/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/data/cofactors) · [Fleet plan](https://github.com/CultureBotAI/CultureBotAI.github.io/blob/7d495f3f714e58cee670dd1fb2a99998b2d1df03/_fleet/reviews/maps-and-causal-diagrams-20261211/map-unification-plan.md)

## What a reader can find

Evaluated 13 December 2026. Both text variants used one point candidate per record, with its name followed by its description. All 122 records have distinct IDs and nonempty names and descriptions. For each query, the last two columns count how many of the five highest-ranked descriptions contain the literal query string. The same record can appear in different query results. [Current search fields](https://github.com/CultureBotAI/CofactorMech/blob/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/src/cofactormech/site_templates/catalogue.html#L37) · [Ranked record IDs and model profile](evidence/first-map-retrieval.json)

| Query | Existing name and identifier search | Literal description search | Original text, out of 5 | Template-cleaned text, out of 5 |
|---|---:|---:|---:|---:|
| oxidized | 0 | 6 | 1 | 1 |
| reduced | 0 | 12 | 5 | 5 |
| covalently | 0 | 9 | 2 | 1 |
| stereoisomer | 0 | 2 | 1 | 1 |

Literal overlap measures agreement with a reproducible search. A record can use a synonym or mention the term in an unrelated context. Wider release should depend on independently judged examples of similar-record discovery that ordinary description search misses. No two-dimensional projection or reader study was performed.

**Repeated wording affects the neighbours.** An identity introduction occurs in 98 descriptions and a standard qualification sentence occurs in 84. The cleaned variant removed the exact name-and-ChEBI opening sentence when present and the exact qualification sentence wherever present. This changed 98 inputs. Across the 122 records, 88 kept the same closest neighbour. Of the 610 top-five neighbour memberships, 471 were common to both variants. For the first record by catalogue ID, 3′-hydroxyechinenone, both variants ranked echinenone first and shared four of five neighbours.

## Chemical structure coverage

**Defer the chemical map.** All 122 records have distinct ChEBI identifiers. Of the two ChEBI accessions with a saved SMILES string in the repository’s frozen source bundle, one matches a record’s own chemical identifier (CHEBI:157765). The other, CHEBI:157767, is cited as a comparator. This gives one exact structure candidate among 122 catalogue records before parsing or fingerprint checks. A future structure map needs a versioned set of compatible structures, a decision on chemical forms and a reported denominator. The open chemical-anchor issue documents cases where the identifier describes a free species and the record discusses a bound group. [Frozen source bundle](https://github.com/CultureBotAI/CofactorMech/blob/73e633bd2986ccc0cb46804cb11a8e74d60fc20d/data/provenance/seed_sources.json) · [Chemical-anchor issue](https://github.com/CultureBotAI/CofactorMech/issues/44)

## Reproduce the results

Run `python3 scripts/adhoc/evaluate_first_map.py` from a checkout containing source commit `73e633bd2986ccc0cb46804cb11a8e74d60fc20d`. This standard-library check reads the frozen Git blobs and reports text eligibility, literal search counts, exact structure matches and unmatched source accessions.

For the optional retrieval trial, point `pipeline` at the [CLAW embedding pipeline](https://github.com/CultureBotAI/culturebotai-claw/blob/170639fd63574d85ee2256cb31e00f9592ceef59/src/kg_microbe_governance/artifacts/scripts/embedding_pipeline.py) in a local checkout. Use the CPU environment and software versions in the linked receipt, with model revision `d4aa6901d3a41ba39fb536a557fa166f842b0e09` already in the local Hugging Face cache. The script checks the pipeline checksum and enables offline mode before loading the encoder. Both corpus and query embeddings use the pinned profile with unit normalization. Queries use the four literal strings above. Rankings use cosine similarity with ties ordered by record ID. Record-neighbour rankings exclude the record itself.

```sh
pipeline=/path/to/culturebotai-claw/src/kg_microbe_governance/artifacts/scripts/embedding_pipeline.py
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 TOKENIZERS_PARALLELISM=false
python3 scripts/adhoc/pilot_text_retrieval.py plan --pipeline "$pipeline" --output .temp/text-pilot
python3 scripts/adhoc/pilot_text_retrieval.py canary --pipeline "$pipeline" --output .temp/text-pilot
```

The canary encodes the first record in stable ID order, persists the vector and verifies it after reopening the SQLite cache. On the published trial it contained 1,024 floats and occupied 4,096 bytes, with SHA-256 `c60e430aeb965869bfadbf48b2260e35afe2d9e4b830892b39148cf696bfe1dd`. Then run:

```sh
python3 scripts/adhoc/pilot_text_retrieval.py full --pipeline "$pipeline" --output .temp/text-pilot
```

The full run rechecks that canary before encoding the remaining records. Each variant records its ordered input and vector digests in `full-receipt.json`. Of 244 document inputs across both variants, 220 had distinct record-and-text pairs. The 24 unchanged descriptions reused their original vectors. Two runs from fresh caches produced matching hashes for all 220 vectors and the same query rankings.
