# Independent adversarial scientific and provenance review of the non-plant eukaryotic model-organism cofactor expansion

- Review: 20261210T084455Z-eukaryotic-model-organism-cofactor-expansion-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T08:15:30Z
- Finished UTC: 2026-12-10T08:44:55Z
- Reviewer: Antigravity independent read-only adversarial review subagent (Rounds 1-2) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 3 newly created non-plant eukaryotic/cross-domain cofactor records (expanding CofactorMech from 115 to 118 records) and all 5 enriched existing non-seed records have verified, strictly bounded evidence support at commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040. Zero unresolved Blocker, Major, or Minor findings remain after resolving all 3 Major, 5 Minor, and Note-5 findings raised in Round 1 and confirming resolution in Round 2 (including live verification of all 122 Swiss-Prot cofactors and CHEBI:83100). All 14 original seed records, governed files, and prior structured review bundles remain untouched. This review does not authorize a merge or promote provisional MIM status.

## Scope And Provenance

All 3 newly created non-plant eukaryotic model-organism/cross-domain CofactorRecord files and all 5 enriched existing non-seed CofactorRecord files (8 targets), audited alongside all 15 new append-only history sidecars (161 total), all 22 new seed_sources.json projections (655 total), README.md, data/provenance/README.md, and immutability of the 115-record baseline and 14 original seeds.

Selection: Every CofactorRecord created or edited in the 2026-12-10 non-plant eukaryotic model-organism expansion batch at exact commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040; no sampling.
Coverage: full; 8 reviewed / 8 in the declared population.
Source: git_commit at Git base c3b393b648c5b3ec4d7d1603a381a41c0e50a040.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:myo-inositol-hexakisphosphate | data/cofactors/myo-inositol-hexakisphosphate.yaml | maintained | myo-inositol hexakisphosphate (IP6) (CHEBI:17401) |
| CofactorMech:r-dihydrolipoamide | data/cofactors/r-dihydrolipoamide.yaml | maintained | (R)-dihydrolipoamide (CHEBI:43711) |
| CofactorMech:tetrahydrodictyopterin | data/cofactors/tetrahydrodictyopterin.yaml | maintained | tetrahydrodictyopterin (CHEBI:52447) |
| CofactorMech:6-hydroxy-fad | data/cofactors/6-hydroxy-fad.yaml | maintained | 6-hydroxy-FAD (CHEBI:40260) |
| CofactorMech:l-ascorbic-acid | data/cofactors/l-ascorbic-acid.yaml | maintained | L-ascorbic acid (CHEBI:29073) |
| CofactorMech:mio-cofactor | data/cofactors/mio-cofactor.yaml | maintained | 4-methylideneimidazole-5-one (MIO) cofactor (CHEBI:155971) |
| CofactorMech:mo-molybdopterin | data/cofactors/mo-molybdopterin.yaml | maintained | Mo(VI)O2(OH)-molybdopterin cofactor (CHEBI:71306) |
| CofactorMech:tetrahydrobiopterin | data/cofactors/tetrahydrobiopterin.yaml | maintained | sapropterin ((6R)-L-erythro-5,6,7,8-tetrahydrobiopterin) (CHEBI:59560) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full native lint, LinkML validation, seed audit, and pytest suite | passed | True | CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:r-dihydrolipoamide, CofactorMech:tetrahydrodictyopterin, CofactorMech:6-hydroxy-fad, CofactorMech:l-ascorbic-acid, CofactorMech:mio-cofactor, CofactorMech:mo-molybdopterin, CofactorMech:tetrahydrobiopterin | Passed ruff lint, LinkML schema/record/history validation (118 records, 161 sidecars), offline seed_audit (118 records, 162 candidates, 39 supplier links, 655 projections), and pytest (221 passed, 3 skipped). |
| Governed vendored artifact synchronization check | passed | True | CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:r-dihydrolipoamide, CofactorMech:tetrahydrodictyopterin, CofactorMech:6-hydroxy-fad, CofactorMech:l-ascorbic-acid, CofactorMech:mio-cofactor, CofactorMech:mo-molybdopterin, CofactorMech:tetrahydrobiopterin | Confirmed all 22 governed artifacts match the immutable pinned claw revision in scripts/.vendored_canon_ref without local edits. |
| Independent read-only adversarial scientific and provenance audit (Rounds 1-2) | passed | True | CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:r-dihydrolipoamide, CofactorMech:tetrahydrodictyopterin, CofactorMech:6-hydroxy-fad, CofactorMech:l-ascorbic-acid, CofactorMech:mio-cofactor, CofactorMech:mo-molybdopterin, CofactorMech:tetrahydrobiopterin | Independent read-only research subagent (c06f16ae-2682-484b-bad0-0a60e9561b24) audited all 3 new records, 5 enriched records, 22 new source projections, 15 new history sidecars, and README/provenance accounting across Rounds 1 and 2, reaching pass_with_limitations with 0 open Blocker, Major, or Minor findings after verifying resolution of all 3 Major, 5 Minor, and Note-5 items. |

## Scientific And Domain Assessments

### Three newly curated non-plant eukaryotic / cross-domain cofactors

evidence: supported. Targets: CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:r-dihydrolipoamide, CofactorMech:tetrahydrodictyopterin.

All three newly added records (myo-inositol-hexakisphosphate CHEBI:17401, tetrahydrodictyopterin CHEBI:52447, r-dihydrolipoamide CHEBI:43711) carry verified ChEBI cofactor roles, experimental ECO:0000269 non-plant eukaryotic UniProt evidence (P78563, P53065, Q54XS1, P09622, P12695), strictly evidence-scoped descriptions, and transparent chemical disclosures (CHEBI:58130 fully deprotonated 12- conjugate base used by UniProt/Rhea; CHEBI:52447 (1'R,2'R) D-threo side chain with unspecified pterin C6; and CHEBI:43711 free primary-amide anchor vs covalent lysyl residue CHEBI:83100 lacking a ChEBI cofactor role).

### Five existing non-seed cofactor records enriched with verified non-plant eukaryotic evidence

evidence: supported. Targets: CofactorMech:6-hydroxy-fad, CofactorMech:l-ascorbic-acid, CofactorMech:mio-cofactor, CofactorMech:mo-molybdopterin, CofactorMech:tetrahydrobiopterin.

All five enriched non-seed records gain verified non-plant eukaryotic model-organism evidence without altering any of the 14 initial seed records: 6-hydroxy-fad adds PTM EC:1.6.5.- via experimental Homo sapiens AIFM2/FSP1 (Q9BRQ8, 4 ECO:0000269 PMIDs, closing its PTM exemplar research gap); l-ascorbic-acid adds physiological metazoan PTM EC:1.14.11.4 via Homo sapiens PLOD1 (Q02809, PMID:8621606); tetrahydrobiopterin adds PTM EC:1.14.13.39 via Homo sapiens NOS1 (P29475, PMID:25286850); mo-molybdopterin adds PTM EC:1.8.3.1 via Gallus gallus SUOX (P07850, PMID:9428520); and mio-cofactor adds Homo sapiens HAL (P42357, ECO:0000250 PTM) with strictly scoped descriptions and updated research gaps.

### Append-only history, non-plant taxonomic scope, baseline immutability, and role-gap accounting

provenance: supported. Targets: CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:r-dihydrolipoamide, CofactorMech:tetrahydrodictyopterin, CofactorMech:6-hydroxy-fad, CofactorMech:l-ascorbic-acid, CofactorMech:mio-cofactor, CofactorMech:mo-molybdopterin, CofactorMech:tetrahydrobiopterin.

All 15 newly authored history sidecars (3 CREATE + 12 EDIT across initial batch and Round-1 remediations; 161 total) were produced via cofactormech new-history with ai_agent provenance. Zero Viridiplantae/plant cofactors or plant exemplars were introduced, all 22 new source projections match raw SHA-256 digests with CC-BY-4.0 licenses and 0 orphans, all 14 original seed records and both earlier structured review bundles remain untouched, and README/provenance documentation reconciles all counts and 31 upstream ChEBI role-gap eukaryotic cofactors.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-seed-sources | data/provenance/seed_sources.json@c3b393b648c5b3ec4d7d1603a381a41c0e50a040; $.sources[633:655] (22 newly added projections; 655 total) | supports | Retains 655 CC-BY-4.0 factual source projections (22 newly added: 3 ChEBI JSONs, 8 pinned ProteinTraitsMech YAMLs at commit 8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f, and 11 non-plant eukaryotic UniProtKB/Swiss-Prot JSONs with organism.lineage, entryAudit, and verbatim excerpts), verified for 0 orphans and 22/22 exact raw-byte SHA-256 parity. |
| ev-provenance-readme | data/provenance/README.md@c3b393b648c5b3ec4d7d1603a381a41c0e50a040; sections Current corpus summary and Eukaryotic model-organism expansion excluding plants (2026-12-10) | supports | Documents the 118-record corpus totals (14 initial seeds + 101 microbiology + 3 eukaryotic/cross-domain; 78 PROSTHETIC_GROUP, 29 COENZYME, 16 METAL_ION; 161 append-only history sidecars; 39 MIM links / 38 paths / 124 deferred; 54 PathwayMech links / 39 paths; 155 PTM links = 89 COFACTOR_REQ + 66 EC; 655 source projections), full-depth 632-entity ChEBI transitive closure (373 uncovered entities triaged), non-plant eukaryotic Swiss-Prot coverage (45/59 covered, 14 uncovered = 9 generic + 4 nonmetal/nucleotide + 1 LTQ role gap), all-domains Swiss-Prot coverage (85/122 covered, 37 uncovered = 14+7+2+3+1+1+9), and explicit exclusions and 31 upstream ChEBI role-gap eukaryotic cofactors. |
| ev-root-readme | README.md@c3b393b648c5b3ec4d7d1603a381a41c0e50a040; lines 3-5 (corpus scope and count summary) | supports | Synchronizes repository overview scope (microbiology and non-plant eukaryotic model organisms) and exact 118-record count. |
| ev-uniprot-chebi-live | https://rest.uniprot.org/uniprotkb/; 11 newly added UniProtKB/Swiss-Prot projections (P78563, P53065, Q9V3R6, Q54XS1, P09622, P12695, Q9BRQ8, Q02809, P29475, P07850, P42357) plus live ChEBI CHEBI:83100 and 122-entity Swiss-Prot SPARQL verification | supports | Independent adversarial audit verified all 82 JSON Pointers across all 8 touched records, exact ECO-to-PMID pairings, 11/11 non-plant eukaryotic organism.lineage fields, verbatim excerpts, 4/4 ChEBI conjugate pairs (17401&lt;-&gt;58130, 40260&lt;-&gt;60470, 29073&lt;-&gt;38290, 71306&lt;-&gt;71302), live ChEBI CHEBI:83100 (roles=[]), and live all-domains Swiss-Prot COFACTOR counts (122 = 85 covered + 37 uncovered). |
| ev-gate-checks | data/cofactors/myo-inositol-hexakisphosphate.yaml@c3b393b648c5b3ec4d7d1603a381a41c0e50a040; just check (118 records, 161 sidecars, 655 projections, 221 passed, 3 skipped) and just check-vendored (22/22 OK) | supports | Full repository validation suite passed cleanly on exact reviewed state: ruff check, cofactormech validate (118 records, 161 append-only sidecars), cofactormech.seed_audit (118 records, 162 candidates, 39 supplier links, 655 projections), pytest (221 passed, 3 skipped empty command-contract cases), and check_vendored_sync.sh (22/22 governed artifacts OK). |
| ev-prior-microbio-review | reviews/structured/20261210T070521Z-microbiology-cofactor-expansion-review/review.yaml; 115-record microbiology baseline and 14 original seed immutability baseline | context_only | Confirmed all 14 original seed records, all 110 untouched microbiology records, curation/mim_candidates.tsv, all governed files, and both earlier structured review bundles remain byte-identical. |

## Limits And Additional Notes

- Upstream ChEBI role-gating boundary for eukaryotes: 31 verified eukaryotic model-organism cofactor entities (including LTQ CHEBI:20489/73669, formylglycine CHEBI:37012, coenzyme Q10/Q9/Q6/ubiquinol-10, rhodoquinone-9, phyllohydroquinone/menaquinone-4/menaquinol-4, 11-cis-/all-trans-retinal, PAPS, 10-formyl-/5-methyl-/5-formyl-/5-formimino-THF, dihydrofolic acid, ergothioneine, ovothiol A, trypanothione, glutathionylspermidine, and biliverdin) currently lack CHEBI:23357/23354/26348 roles enforced by seed_audit.py, and 8-formyl-FAD has no ChEBI entity yet; they remain excluded and documented in data/provenance/README.md until upstream ChEBI updates.
- Covalent-residue and stereocenter upstream ChEBI representations: r-dihydrolipoamide uses free primary amide CHEBI:43711 as the ChEBI cofactor-role anchor for covalent lysyl residue CHEBI:83100 (lacking a ChEBI cofactor role), and tetrahydrodictyopterin (CHEBI:52447) leaves the pterin C6 stereocenter unspecified in ChEBI; both constraints are explicitly disclosed on the records.
- Plant scope exclusion: Viridiplantae/Embryophyta cofactors (such as phytochromobilin CHEBI:26116/15619/146182) and land-plant enzyme exemplars are intentionally excluded per requested scope.
- Issuing-database vs full-text PDF verification: primary PubMed articles behind UniProt ECO:0000269 experimental citations were verified via issuing UniProtKB records and PubMed/Europe PMC abstracts rather than full-text PDF reanalysis; mio-cofactor human HAL (P42357) and IP6 Drosophila ADAT1 (Q9V3R6) carry ECO:0000250 sequence-similarity annotations explicitly disclosed alongside ECO:0000269 exemplars.
- All 39 MediaIngredientMech supplier/precursor links remain PROVISIONAL pending upstream MIM: identifier adoption; PathwayMech YeastPathways_PWY3O-402 encodes IP6 (CHEBI:58130) via GO-CAM has_output/has_input edges outside seed_audit.py's produces/consumes/has_cofactor predicate scope and is honestly recorded as a PathwayMech research gap.
- The live stdout of full_chebi_role_sweep.py (632 total entities, skipped_huge=[]) was not saved to a separate log file, though the persisted 373-entity uncovered JSON, 59-entity non-plant Eukaryota Swiss-Prot JSON, and live 122-entity all-domains Swiss-Prot query were independently verified. Remote CI/merge decisions remain separate from this scientific review verdict.
- Pre-commit adversarial Round 1 surfaced 3 Major findings (Major-1 false l-selenocysteine coverage claim and slug/classification errors in data/provenance/README.md; Major-2 undisclosed CHEBI:43711 vs CHEBI:83100 proxy split and uncited Mus musculus/OGDH/BCKDH/GCS claims in r-dihydrolipoamide.yaml; Major-3 uncited description scope claims across myo-inositol-hexakisphosphate, mio-cofactor, mo-molybdopterin, and tetrahydrobiopterin plus stale mio-cofactor PTM gap), 5 Minor findings (Minor-1 CHEBI:45360 contradiction, Minor-2 CHEBI:4222 is_a subclass wording, Minor-3 CHEBI:52447 unspecified C6, Minor-4 CHEBI:58130 protonation wording, Minor-5 ChEBI closure caveat), and Note-5 (6-hydroxy-fad uncited bacterial ETF mention). Every finding was resolved via 7 append-only cofactormech new-history EDIT transactions and README updates prior to commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040 and verified RESOLVED in Round 2.
- This immutable review assesses source.state=git_commit at exact revision c3b393b648c5b3ec4d7d1603a381a41c0e50a040. A later commit adding this review bundle changes repository HEAD but not the reviewed scientific input bytes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084455Z-eukaryotic-model-organism-cofactor-expansion-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Independent adversarial scientific and provenance review of the non-plant eukaryotic
  model-organism cofactor expansion
started_at: '2026-12-10T08:15:30Z'
finished_at: '2026-12-10T08:44:55Z'
reviewer:
  identity: Antigravity independent read-only adversarial review subagent (Rounds
    1-2)
  kind: agent
  model: Gemini
  independence: independent
  independence_basis: An independent read-only research subagent (c06f16ae-2682-484b-bad0-0a60e9561b24)
    audited all 3 newly created records, 5 enriched records, 15 new history sidecars,
    22 new source projections, raw ChEBI/UniProt/PTM caches, live UniProt SPARQL and
    ChEBI endpoints, and README/provenance documentation separately from the curator
    across two review rounds without write access; the curator formatted and saved
    this YAML directly from the independent Round-2 pass_with_limitations report and
    live workspace gate outputs.
skill: CofactorMech docs/record-review-profile.md, .agents/skills/review-yaml-record/SKILL.md,
  and governed structured-record-review contract
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All 3 newly created non-plant eukaryotic/cross-domain cofactor records (expanding
  CofactorMech from 115 to 118 records) and all 5 enriched existing non-seed records
  have verified, strictly bounded evidence support at commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040.
  Zero unresolved Blocker, Major, or Minor findings remain after resolving all 3 Major,
  5 Minor, and Note-5 findings raised in Round 1 and confirming resolution in Round
  2 (including live verification of all 122 Swiss-Prot cofactors and CHEBI:83100).
  All 14 original seed records, governed files, and prior structured review bundles
  remain untouched. This review does not authorize a merge or promote provisional
  MIM status.
source:
  git_revision: c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  state: git_commit
  inputs:
  - path: README.md
    sha256: 9e0a1004c99315c5a0de32c7a28da7d5eac101ef2ecdd2d75900591ecc37f024
    role: context
  - path: data/cofactors/6-hydroxy-fad.yaml
    sha256: 2a62f5137282b8aa0829c2bf86bc4bba7205d8ecc2d97d31c723ab3f5765bf2c
    role: target
  - path: data/cofactors/l-ascorbic-acid.yaml
    sha256: 02b7829c202f1b6dfc3e206f43193b73172a44731b4beb00a77751db27c9a04e
    role: target
  - path: data/cofactors/mio-cofactor.yaml
    sha256: 6b630896b54caa10e0d86fe3189e6efa434e749477da74aed47f914b49dbd662
    role: target
  - path: data/cofactors/mo-molybdopterin.yaml
    sha256: 76494bd43bbcbda922f0b23d4a0687c38fac5c4a354e797373de9687c346fb53
    role: target
  - path: data/cofactors/myo-inositol-hexakisphosphate.yaml
    sha256: cc61570f1359b40d5e1f8e8edce24e99d08a300dc6f5a2fdfbaf5f660b7b2519
    role: target
  - path: data/cofactors/r-dihydrolipoamide.yaml
    sha256: 3fd6cbd5a57596ac25fdc17c024e628903dab23318c2e8be32932f7470b00764
    role: target
  - path: data/cofactors/tetrahydrobiopterin.yaml
    sha256: 895ad795ad44710329f95a41d695bba0aa3104a431b4fc39bea507b0a80ae447
    role: target
  - path: data/cofactors/tetrahydrodictyopterin.yaml
    sha256: 114e7bc106231ea0636a5e1ddd407879168cf672177d6cecc1c2b972628da468
    role: target
  - path: data/provenance/README.md
    sha256: 39f898124ece0031895236fe2f0402e8cce7ff19258f6d7c23d369ec81d3ee39
    role: context
  - path: data/provenance/seed_sources.json
    sha256: d9e71b2a730888dc2b6627ee85d3ac10040b349e76321d6267d1817fd607d542
    role: context
  - path: history/records/6-hydroxy-fad/2026-12-10T080906Z-antigravity-curator-20782a.yaml
    sha256: 981cd092b370be59e62de0d45159c70e205d56870824518d63881d1738ecb0f3
    role: context
  - path: history/records/6-hydroxy-fad/2026-12-10T083231Z-antigravity-curator-fc3a7f.yaml
    sha256: 3c2690ed6523c54f5ca877d7d9c29c0060c885f9d28af37950c25e486d9090d3
    role: context
  - path: history/records/l-ascorbic-acid/2026-12-10T080912Z-antigravity-curator-869e48.yaml
    sha256: 7d6c7f71a045eb9b6c3f08caea1eb1ed034db1997ea4fb497a706a685bc4ac2f
    role: context
  - path: history/records/mio-cofactor/2026-12-10T080930Z-antigravity-curator-da7b37.yaml
    sha256: c26125a82209c84dc6d3d9f967493e1d0fed1ca582be442bbdebe1a459ecc07e
    role: context
  - path: history/records/mio-cofactor/2026-12-10T083158Z-antigravity-curator-8faa76.yaml
    sha256: d4618449f1fef61b10ea1384d76e2e952e76425ce970ced9a8c1470fde746a30
    role: context
  - path: history/records/mo-molybdopterin/2026-12-10T080924Z-antigravity-curator-dd0f6a.yaml
    sha256: ee1242d10644084fdc53dba736f2f4bbe4df47177b927f13289934296d2fb0c1
    role: context
  - path: history/records/mo-molybdopterin/2026-12-10T083209Z-antigravity-curator-9c3af5.yaml
    sha256: a618bf128584c018aa095b71ffa07db8b471a4aa76fb3917b4d39ac34c9e8042
    role: context
  - path: history/records/myo-inositol-hexakisphosphate/2026-12-10T080848Z-antigravity-curator-85be24.yaml
    sha256: bc0d88aec76f6a25eff49bf104ae34e3ec9a0e69bffa00e2c1212627ee6c34a0
    role: context
  - path: history/records/myo-inositol-hexakisphosphate/2026-12-10T083139Z-antigravity-curator-2dec8e.yaml
    sha256: faf5348aeba53c8089b433933695f8ef38bdbdb3473d3043eaf48711daf8f6e6
    role: context
  - path: history/records/r-dihydrolipoamide/2026-12-10T080900Z-antigravity-curator-e8e303.yaml
    sha256: 61f2c658085acc5c8438961ea643f44d14a8a792658d344f42f7933f1d596ec7
    role: context
  - path: history/records/r-dihydrolipoamide/2026-12-10T083130Z-antigravity-curator-d10096.yaml
    sha256: 75f16189686278eb4559de44fc926a34989e00559cdc3a066e4651d590211f4f
    role: context
  - path: history/records/tetrahydrobiopterin/2026-12-10T080918Z-antigravity-curator-b3e589.yaml
    sha256: 38d2caebacfc4ab72f1c525e494a5c4452570b66b1c51057c4a102dd3dba7e31
    role: context
  - path: history/records/tetrahydrobiopterin/2026-12-10T083220Z-antigravity-curator-45c13c.yaml
    sha256: 9f835a6a8d3d030c38701c1b36067e24058e3fd7683c0ee249ede01449a97cca
    role: context
  - path: history/records/tetrahydrodictyopterin/2026-12-10T080854Z-antigravity-curator-68be73.yaml
    sha256: adeeae8b1a874acdee7b84eb52e2dceba62679bc19393ad205302b2111ddf410
    role: context
  - path: history/records/tetrahydrodictyopterin/2026-12-10T083148Z-antigravity-curator-05c6d3.yaml
    sha256: 503184d62b194b6de606734b89c3f87b1158041ea48c52c47ae7f382cc18e036
    role: context
scope:
  description: All 3 newly created non-plant eukaryotic model-organism/cross-domain
    CofactorRecord files and all 5 enriched existing non-seed CofactorRecord files
    (8 targets), audited alongside all 15 new append-only history sidecars (161 total),
    all 22 new seed_sources.json projections (655 total), README.md, data/provenance/README.md,
    and immutability of the 115-record baseline and 14 original seeds.
  selection: Every CofactorRecord created or edited in the 2026-12-10 non-plant eukaryotic
    model-organism expansion batch at exact commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040;
    no sampling.
  coverage: full
  population_size: 8
  reviewed_target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
targets:
- target_id: CofactorMech:myo-inositol-hexakisphosphate
  path: data/cofactors/myo-inositol-hexakisphosphate.yaml
  label: myo-inositol hexakisphosphate (IP6) (CHEBI:17401)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/myo-inositol-hexakisphosphate.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:r-dihydrolipoamide
  path: data/cofactors/r-dihydrolipoamide.yaml
  label: (R)-dihydrolipoamide (CHEBI:43711)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/r-dihydrolipoamide.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:tetrahydrodictyopterin
  path: data/cofactors/tetrahydrodictyopterin.yaml
  label: tetrahydrodictyopterin (CHEBI:52447)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydrodictyopterin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:6-hydroxy-fad
  path: data/cofactors/6-hydroxy-fad.yaml
  label: 6-hydroxy-FAD (CHEBI:40260)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/6-hydroxy-fad.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:l-ascorbic-acid
  path: data/cofactors/l-ascorbic-acid.yaml
  label: L-ascorbic acid (CHEBI:29073)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/l-ascorbic-acid.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mio-cofactor
  path: data/cofactors/mio-cofactor.yaml
  label: 4-methylideneimidazole-5-one (MIO) cofactor (CHEBI:155971)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mio-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mo-molybdopterin
  path: data/cofactors/mo-molybdopterin.yaml
  label: Mo(VI)O2(OH)-molybdopterin cofactor (CHEBI:71306)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-molybdopterin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:tetrahydrobiopterin
  path: data/cofactors/tetrahydrobiopterin.yaml
  label: sapropterin ((6R)-L-erythro-5,6,7,8-tetrahydrobiopterin) (CHEBI:59560)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydrobiopterin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
checks:
- check_id: just-check
  name: Full native lint, LinkML validation, seed audit, and pytest suite
  status: passed
  required: true
  summary: Passed ruff lint, LinkML schema/record/history validation (118 records,
    161 sidecars), offline seed_audit (118 records, 162 candidates, 39 supplier links,
    655 projections), and pytest (221 passed, 3 skipped).
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
  command: just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
  - ev-seed-sources
- check_id: just-check-vendored
  name: Governed vendored artifact synchronization check
  status: passed
  required: true
  summary: Confirmed all 22 governed artifacts match the immutable pinned claw revision
    in scripts/.vendored_canon_ref without local edits.
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
- check_id: independent-adversarial-rereview
  name: Independent read-only adversarial scientific and provenance audit (Rounds
    1-2)
  status: passed
  required: true
  summary: Independent read-only research subagent (c06f16ae-2682-484b-bad0-0a60e9561b24)
    audited all 3 new records, 5 enriched records, 22 new source projections, 15 new
    history sidecars, and README/provenance accounting across Rounds 1 and 2, reaching
    pass_with_limitations with 0 open Blocker, Major, or Minor findings after verifying
    resolution of all 3 Major, 5 Minor, and Note-5 items.
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
  command: Read-only adversarial scientific verification (subagent c06f16ae-2682-484b-bad0-0a60e9561b24)
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-uniprot-chebi-live
  - ev-provenance-readme
  - ev-seed-sources
  - ev-prior-microbio-review
evidence:
- evidence_id: ev-seed-sources
  kind: database
  reference: data/provenance/seed_sources.json@c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  locator: $.sources[633:655] (22 newly added projections; 655 total)
  accessed_at: '2026-12-10T08:44:55Z'
  support: supports
  summary: 'Retains 655 CC-BY-4.0 factual source projections (22 newly added: 3 ChEBI
    JSONs, 8 pinned ProteinTraitsMech YAMLs at commit 8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f,
    and 11 non-plant eukaryotic UniProtKB/Swiss-Prot JSONs with organism.lineage,
    entryAudit, and verbatim excerpts), verified for 0 orphans and 22/22 exact raw-byte
    SHA-256 parity.'
  snapshot_sha256: d9e71b2a730888dc2b6627ee85d3ac10040b349e76321d6267d1817fd607d542
- evidence_id: ev-provenance-readme
  kind: record_content
  reference: data/provenance/README.md@c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  locator: sections Current corpus summary and Eukaryotic model-organism expansion
    excluding plants (2026-12-10)
  accessed_at: '2026-12-10T08:44:55Z'
  support: supports
  summary: Documents the 118-record corpus totals (14 initial seeds + 101 microbiology
    + 3 eukaryotic/cross-domain; 78 PROSTHETIC_GROUP, 29 COENZYME, 16 METAL_ION; 161
    append-only history sidecars; 39 MIM links / 38 paths / 124 deferred; 54 PathwayMech
    links / 39 paths; 155 PTM links = 89 COFACTOR_REQ + 66 EC; 655 source projections),
    full-depth 632-entity ChEBI transitive closure (373 uncovered entities triaged),
    non-plant eukaryotic Swiss-Prot coverage (45/59 covered, 14 uncovered = 9 generic
    + 4 nonmetal/nucleotide + 1 LTQ role gap), all-domains Swiss-Prot coverage (85/122
    covered, 37 uncovered = 14+7+2+3+1+1+9), and explicit exclusions and 31 upstream
    ChEBI role-gap eukaryotic cofactors.
  snapshot_sha256: 39f898124ece0031895236fe2f0402e8cce7ff19258f6d7c23d369ec81d3ee39
  search_scope: 'Exhaustive non-plant eukaryotic sweep combining: (1) UniProtKB/Swiss-Prot
    SPARQL Eukaryota excluding Viridiplantae (taxon:2759 NOT taxon:33090) COFACTOR
    (59 entities) and Binding_Site_Annotation (top 300), (2) UniProtKB/Swiss-Prot
    Eukaryota excl. Viridiplantae polypeptide-derived MOD_RES/CROSSLNK annotations,
    (3) full-depth ChEBI transitive closure over all 6 cofactor sub-roles (CHEBI:23357/23354/24430/26348/26671/26672)
    terminating at depth 4 (632 entities; 373 uncovered triaged after excluding siderophores
    and covered conjugates), (4) 80 classic eukaryotic cofactors across Metazoa, Fungi,
    Amoebozoa, and protists, and (5) pinned MIM (0529fc6b), PathwayMech (9584009d),
    and ProteinTraitsMech (8d08b33c).'
- evidence_id: ev-root-readme
  kind: record_content
  reference: README.md@c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  locator: lines 3-5 (corpus scope and count summary)
  accessed_at: '2026-12-10T08:44:55Z'
  support: supports
  summary: Synchronizes repository overview scope (microbiology and non-plant eukaryotic
    model organisms) and exact 118-record count.
  snapshot_sha256: 9e0a1004c99315c5a0de32c7a28da7d5eac101ef2ecdd2d75900591ecc37f024
- evidence_id: ev-uniprot-chebi-live
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/
  locator: 11 newly added UniProtKB/Swiss-Prot projections (P78563, P53065, Q9V3R6,
    Q54XS1, P09622, P12695, Q9BRQ8, Q02809, P29475, P07850, P42357) plus live ChEBI
    CHEBI:83100 and 122-entity Swiss-Prot SPARQL verification
  accessed_at: '2026-12-10T08:36:00Z'
  support: supports
  summary: Independent adversarial audit verified all 82 JSON Pointers across all
    8 touched records, exact ECO-to-PMID pairings, 11/11 non-plant eukaryotic organism.lineage
    fields, verbatim excerpts, 4/4 ChEBI conjugate pairs (17401<->58130, 40260<->60470,
    29073<->38290, 71306<->71302), live ChEBI CHEBI:83100 (roles=[]), and live all-domains
    Swiss-Prot COFACTOR counts (122 = 85 covered + 37 uncovered).
- evidence_id: ev-gate-checks
  kind: validation
  reference: data/cofactors/myo-inositol-hexakisphosphate.yaml@c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  locator: just check (118 records, 161 sidecars, 655 projections, 221 passed, 3 skipped)
    and just check-vendored (22/22 OK)
  accessed_at: '2026-12-10T08:44:55Z'
  support: supports
  summary: 'Full repository validation suite passed cleanly on exact reviewed state:
    ruff check, cofactormech validate (118 records, 161 append-only sidecars), cofactormech.seed_audit
    (118 records, 162 candidates, 39 supplier links, 655 projections), pytest (221
    passed, 3 skipped empty command-contract cases), and check_vendored_sync.sh (22/22
    governed artifacts OK).'
- evidence_id: ev-prior-microbio-review
  kind: prior_review
  reference: reviews/structured/20261210T070521Z-microbiology-cofactor-expansion-review/review.yaml
  locator: 115-record microbiology baseline and 14 original seed immutability baseline
  accessed_at: '2026-12-10T08:36:00Z'
  support: context_only
  summary: Confirmed all 14 original seed records, all 110 untouched microbiology
    records, curation/mim_candidates.tsv, all governed files, and both earlier structured
    review bundles remain byte-identical.
assessments:
- assessment_id: new-eukaryotic-model-organism-cofactors
  area: evidence
  topic: Three newly curated non-plant eukaryotic / cross-domain cofactors
  outcome: supported
  summary: All three newly added records (myo-inositol-hexakisphosphate CHEBI:17401,
    tetrahydrodictyopterin CHEBI:52447, r-dihydrolipoamide CHEBI:43711) carry verified
    ChEBI cofactor roles, experimental ECO:0000269 non-plant eukaryotic UniProt evidence
    (P78563, P53065, Q54XS1, P09622, P12695), strictly evidence-scoped descriptions,
    and transparent chemical disclosures (CHEBI:58130 fully deprotonated 12- conjugate
    base used by UniProt/Rhea; CHEBI:52447 (1'R,2'R) D-threo side chain with unspecified
    pterin C6; and CHEBI:43711 free primary-amide anchor vs covalent lysyl residue
    CHEBI:83100 lacking a ChEBI cofactor role).
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  evidence_ids:
  - ev-seed-sources
  - ev-uniprot-chebi-live
  - ev-provenance-readme
  metrics:
  - name: newly_curated_eukaryotic_cofactors
    value: 3.0
    unit: records
    definition: Newly added non-plant eukaryotic model-organism / cross-domain CofactorRecord
      files verified at this commit (expanding corpus from 115 to 118).
    denominator: 118
  - name: eukaryota_noplant_swissprot_cofactor_coverage
    value: 45.0
    unit: chebi_entities
    definition: Distinct reviewed Swiss-Prot Eukaryota excluding Viridiplantae cofactors
      covered by the 118 curated records and conjugates; remaining 14 are strictly
      9 generic parents, 4 nonmetal anions/nucleotides/ammonium, and 1 upstream ChEBI
      role-gap entry (CHEBI:20489 LTQ).
    denominator: 59
  - name: all_domains_swissprot_cofactor_coverage
    value: 85.0
    unit: chebi_entities
    definition: Distinct reviewed Swiss-Prot cofactors across all life covered by
      the 118 curated records and verified ChEBI conjugates; remaining 37 partition
      cleanly as 14+7+2+3+1+1+9.
    denominator: 122
- assessment_id: eukaryotic-model-organism-record-enrichments
  area: evidence
  topic: Five existing non-seed cofactor records enriched with verified non-plant
    eukaryotic evidence
  outcome: supported
  summary: 'All five enriched non-seed records gain verified non-plant eukaryotic
    model-organism evidence without altering any of the 14 initial seed records: 6-hydroxy-fad
    adds PTM EC:1.6.5.- via experimental Homo sapiens AIFM2/FSP1 (Q9BRQ8, 4 ECO:0000269
    PMIDs, closing its PTM exemplar research gap); l-ascorbic-acid adds physiological
    metazoan PTM EC:1.14.11.4 via Homo sapiens PLOD1 (Q02809, PMID:8621606); tetrahydrobiopterin
    adds PTM EC:1.14.13.39 via Homo sapiens NOS1 (P29475, PMID:25286850); mo-molybdopterin
    adds PTM EC:1.8.3.1 via Gallus gallus SUOX (P07850, PMID:9428520); and mio-cofactor
    adds Homo sapiens HAL (P42357, ECO:0000250 PTM) with strictly scoped descriptions
    and updated research gaps.'
  target_ids:
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - ev-seed-sources
  - ev-uniprot-chebi-live
  - ev-provenance-readme
- assessment_id: provenance-history-and-nonplant-scope
  area: provenance
  topic: Append-only history, non-plant taxonomic scope, baseline immutability, and
    role-gap accounting
  outcome: supported
  summary: All 15 newly authored history sidecars (3 CREATE + 12 EDIT across initial
    batch and Round-1 remediations; 161 total) were produced via cofactormech new-history
    with ai_agent provenance. Zero Viridiplantae/plant cofactors or plant exemplars
    were introduced, all 22 new source projections match raw SHA-256 digests with
    CC-BY-4.0 licenses and 0 orphans, all 14 original seed records and both earlier
    structured review bundles remain untouched, and README/provenance documentation
    reconciles all counts and 31 upstream ChEBI role-gap eukaryotic cofactors.
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-molybdopterin
  - CofactorMech:tetrahydrobiopterin
  evidence_ids:
  - ev-seed-sources
  - ev-provenance-readme
  - ev-root-readme
  - ev-gate-checks
  - ev-prior-microbio-review
findings: []
actions: []
limitations:
- 'Upstream ChEBI role-gating boundary for eukaryotes: 31 verified eukaryotic model-organism
  cofactor entities (including LTQ CHEBI:20489/73669, formylglycine CHEBI:37012, coenzyme
  Q10/Q9/Q6/ubiquinol-10, rhodoquinone-9, phyllohydroquinone/menaquinone-4/menaquinol-4,
  11-cis-/all-trans-retinal, PAPS, 10-formyl-/5-methyl-/5-formyl-/5-formimino-THF,
  dihydrofolic acid, ergothioneine, ovothiol A, trypanothione, glutathionylspermidine,
  and biliverdin) currently lack CHEBI:23357/23354/26348 roles enforced by seed_audit.py,
  and 8-formyl-FAD has no ChEBI entity yet; they remain excluded and documented in
  data/provenance/README.md until upstream ChEBI updates.'
- 'Covalent-residue and stereocenter upstream ChEBI representations: r-dihydrolipoamide
  uses free primary amide CHEBI:43711 as the ChEBI cofactor-role anchor for covalent
  lysyl residue CHEBI:83100 (lacking a ChEBI cofactor role), and tetrahydrodictyopterin
  (CHEBI:52447) leaves the pterin C6 stereocenter unspecified in ChEBI; both constraints
  are explicitly disclosed on the records.'
- 'Plant scope exclusion: Viridiplantae/Embryophyta cofactors (such as phytochromobilin
  CHEBI:26116/15619/146182) and land-plant enzyme exemplars are intentionally excluded
  per requested scope.'
- 'Issuing-database vs full-text PDF verification: primary PubMed articles behind
  UniProt ECO:0000269 experimental citations were verified via issuing UniProtKB records
  and PubMed/Europe PMC abstracts rather than full-text PDF reanalysis; mio-cofactor
  human HAL (P42357) and IP6 Drosophila ADAT1 (Q9V3R6) carry ECO:0000250 sequence-similarity
  annotations explicitly disclosed alongside ECO:0000269 exemplars.'
- 'All 39 MediaIngredientMech supplier/precursor links remain PROVISIONAL pending
  upstream MIM: identifier adoption; PathwayMech YeastPathways_PWY3O-402 encodes IP6
  (CHEBI:58130) via GO-CAM has_output/has_input edges outside seed_audit.py''s produces/consumes/has_cofactor
  predicate scope and is honestly recorded as a PathwayMech research gap.'
- The live stdout of full_chebi_role_sweep.py (632 total entities, skipped_huge=[])
  was not saved to a separate log file, though the persisted 373-entity uncovered
  JSON, 59-entity non-plant Eukaryota Swiss-Prot JSON, and live 122-entity all-domains
  Swiss-Prot query were independently verified. Remote CI/merge decisions remain separate
  from this scientific review verdict.
notes:
- Pre-commit adversarial Round 1 surfaced 3 Major findings (Major-1 false l-selenocysteine
  coverage claim and slug/classification errors in data/provenance/README.md; Major-2
  undisclosed CHEBI:43711 vs CHEBI:83100 proxy split and uncited Mus musculus/OGDH/BCKDH/GCS
  claims in r-dihydrolipoamide.yaml; Major-3 uncited description scope claims across
  myo-inositol-hexakisphosphate, mio-cofactor, mo-molybdopterin, and tetrahydrobiopterin
  plus stale mio-cofactor PTM gap), 5 Minor findings (Minor-1 CHEBI:45360 contradiction,
  Minor-2 CHEBI:4222 is_a subclass wording, Minor-3 CHEBI:52447 unspecified C6, Minor-4
  CHEBI:58130 protonation wording, Minor-5 ChEBI closure caveat), and Note-5 (6-hydroxy-fad
  uncited bacterial ETF mention). Every finding was resolved via 7 append-only cofactormech
  new-history EDIT transactions and README updates prior to commit c3b393b648c5b3ec4d7d1603a381a41c0e50a040
  and verified RESOLVED in Round 2.
- This immutable review assesses source.state=git_commit at exact revision c3b393b648c5b3ec4d7d1603a381a41c0e50a040.
  A later commit adding this review bundle changes repository HEAD but not the reviewed
  scientific input bytes.
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261210T070521Z-microbiology-cofactor-expansion-review
  relationship: expands_on
tags:
- eukaryotic-model-organisms
- excluding-plants
- independent-review
- full-depth-chebi-closure
```
