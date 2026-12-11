# Independent adversarial scientific and provenance review of the microbiology-domain cofactor follow-up expansion

- Review: 20261211T023830Z-microbiology-cofactor-followup-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T01:56:00Z
- Finished UTC: 2026-12-11T02:38:30Z
- Reviewer: Antigravity independent read-only adversarial review subagent (Rounds 1-3) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 4 newly added microbiology-domain cofactor records (expanding CofactorMech from 118 to 122 records: factor-iiim-cobamide CHEBI:157765, divinyl-chlorophyll-a-prime CHEBI:189420, geranylgeranyl-bacteriochlorophyll-a CHEBI:91131, and adenosylpseudocobalamin CHEBI:48573) carry verified ChEBI cofactor roles, exact raw-byte SHA-256 source projections (21 new, 694 total, 0 orphans), strictly evidence-scoped descriptions, and append-only curation history (8 new sidecars, 192 total) at commit 7f80810ccbd761010f068fe6cb9079a94ea0c731. Zero unresolved Blocker, Major, or Minor findings remain after resolving all 6 Major (M1-M6) and 11 Minor (m1-m11) findings raised across Rounds 1-2 and confirming clean sign-off across all 4 records, provenance docs, and regression tests. All 118 prior records (including the 14 initial seeds), 184 prior sidecars, 22 governed vendored artifacts, and prior structured review bundles remain untouched. This review does not authorize a merge or promote provisional MIM status.

## Scope And Provenance

All 4 newly created microbiology-domain CofactorRecord files (factor-iiim-cobamide, divinyl-chlorophyll-a-prime, geranylgeranyl-bacteriochlorophyll-a, adenosylpseudocobalamin), audited alongside all 8 new append-only history sidecars (192 total), all 21 new seed_sources.json projections (694 total), README.md, data/provenance/README.md, tests/test_curated_evidence.py, exclusion and role-gap accounting across the depth-7 ChEBI/Swiss-Prot/PTM/PathwayMech/MIM sweeps, and baseline immutability.

Selection: Every CofactorRecord created in the 2026-12-11 microbiology-domain follow-up expansion at exact commit 7f80810ccbd761010f068fe6cb9079a94ea0c731; no sampling.
Coverage: full; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base 7f80810ccbd761010f068fe6cb9079a94ea0c731.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:factor-iiim-cobamide | data/cofactors/factor-iiim-cobamide.yaml | maintained | 5-methoxybenzimidazolylcob(I)amide (Factor IIIm) (CHEBI:157765) |
| CofactorMech:divinyl-chlorophyll-a-prime | data/cofactors/divinyl-chlorophyll-a-prime.yaml | maintained | divinyl chlorophyll a' (CHEBI:189420) |
| CofactorMech:geranylgeranyl-bacteriochlorophyll-a | data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml | maintained | geranylgeranyl bacteriochlorophyll a (CHEBI:91131) |
| CofactorMech:adenosylpseudocobalamin | data/cofactors/adenosylpseudocobalamin.yaml | maintained | adenosylpseudocobalamin (adenosylpseudocoenzyme B12) (CHEBI:48573) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full native lint, LinkML validation, seed audit, and pytest suite | passed | True | CofactorMech:factor-iiim-cobamide, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, CofactorMech:adenosylpseudocobalamin | Passed ruff check, cofactormech validate (122 cofactor records, 192 append-only history sidecars), offline seed_audit (122 records, 162 candidate rows, 39 supplier links, 694 source projections), and pytest (269 passed, 3 skipped). |
| Governed vendored artifact synchronization check | passed | True | CofactorMech:factor-iiim-cobamide, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, CofactorMech:adenosylpseudocobalamin | Confirmed all 22 governed artifacts match the immutable pinned claw revision in scripts/.vendored_canon_ref without local edits. |
| Deterministic static catalogue build and integrity verification | passed | True | CofactorMech:factor-iiim-cobamide, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, CofactorMech:adenosylpseudocobalamin | Built static site into build/site and verified bound file hashes and all local links/fragments across 123 pages and 122 cofactor records. |
| Independent read-only adversarial scientific and provenance audit (Rounds 1-3) | passed | True | CofactorMech:factor-iiim-cobamide, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, CofactorMech:adenosylpseudocobalamin | Independent read-only research subagent (6f1366f5-54e2-4b9b-beed-909850d938b0) audited all 4 new records, 8 new history sidecars, 21 new source projections, raw ChEBI/UniProt/Europe PMC/PMC XML sources, docs, and tests across three passes, signing off with final verdict pass (0 Blocker, 0 Major, 0 Minor) after confirming remediation of M1-M6 and m1-m11. |

## Scientific And Domain Assessments

### Factor IIIm cobamide (CHEBI:157765) identity, UniProt binding sites, and crystallographic caveat

evidence: supported. Targets: CofactorMech:factor-iiim-cobamide.

Verified 5-methoxybenzimidazolylcob(I)amide (CHEBI:157765) as the native corrinoid prosthetic group of Neomoorella thermoacetica CoFeSP (Q07340 FUNCTION /comments/0 and binding site /features/7 Thr-340 ECO:0000305/ECO:0007744; Q07341 /features/2 Pro-188 ECO:0000269/ECO:0007744; PMIDs 2821001, 8449924, 22419154/PMC3326194), explicitly disclosing Co(I)/Co(II)/methyl-Co(III) cycling states, the base-on ChEBI sibling CHEBI:157767 and 2-star SMILES caveat, equal in vitro efficiency with cobalamin, and the PMC3326194 thermal-disorder cobalamin modeling caveat.

### Divinyl chlorophyll a' (CHEBI:189420) stereochemistry and Prochlorococcus PSI scope

evidence: supported. Targets: CofactorMech:divinyl-chlorophyll-a-prime.

Verified C13(2)-epimer relationship to CHEBI:73113 and 8-vinyl sibling relationship to CHEBI:189419, UniProt Q9L4N4 His-698 HAMAP rule-based binding site (ECO:0000255) and similarity P700 note (ECO:0000250), HPLC review evidence across four Prochlorococcus strains (PMID:27334004), and honest disclosure that atomic-resolution Prochlorococcus PSI structural confirmation remains pending.

### Geranylgeranyl bacteriochlorophyll a (CHEBI:91131) native R. rubrum LH1-RC role and bchP caveat

evidence: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

Verified 3-star all-trans-geranylgeranyl BChl a (CHEBI:91131) as the mature native photosynthetic prosthetic group of wild-type Rhodospirillum rubrum (2.76 A cryo-EM PMID:34323477, normal-phase HPLC PMID:24301602, natural bchP variant PMID:11872709) while explicitly scoping heterologous Rhodobacter sphaeroides bchP phytyl-substitution competence (Qian et al. 2003, PMID:12719425) and upstream UniProt RC annotation gaps.

### Adenosylpseudocobalamin (CHEBI:48573) N7-adeninyl structure, enzymatic catalysis, and ortholog selectivity

evidence: supported. Targets: CofactorMech:adenosylpseudocobalamin.

Verified 3-star alpha-N7-adeninyl cobamide coenzyme (CHEBI:48573) with L. leichmannii RNR coenzyme reaction and active-site cob(II)amide EPR base-on evidence (PMID:221006), NMR proof of native 7-adeninylcobamide scaffolds in C. cochlearium (PMID:10940017) and L. reuteri CRL1098 (PMID:17888910), ortholog-specific MCM selectivity distinguishing in vitro Ado[Ade]Cba Sm MCM binding from in vivo CN[Ade]Cba growth EC50 and Ec MCM Ado[2-MeAde]Cba affinity (PMID:31551329/PMC6759758), R. sphaeroides CbiZ remodeling initiation (PMID:19889098), and cyanobacterial/microalgal bioavailability contrasts (PMID:27040778).

### Append-only history, SHA-256 projections, copyright hygiene, regression tests, and frontier exhaustion

provenance: supported. Targets: CofactorMech:factor-iiim-cobamide, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, CofactorMech:adenosylpseudocobalamin.

All 8 new history sidecars (4 CREATE + 4 remediation EDIT; 192 total) were generated via cofactormech new-history with ai_agent provenance; all 21 new source projections match raw SHA-256 digests with 0 orphans and zero verbatim abstract copying; 16 new regression tests lock in scientific distinctions; and exhaustive depth-7 ChEBI/Swiss-Prot/PTM/PathwayMech/MIM sweeps confirmed zero missed admissible microbiology cofactors.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-seed-sources | data/provenance/seed_sources.json@7f80810ccbd761010f068fe6cb9079a94ea0c731; $.sources[673:694] (21 newly added projections; 694 total) | supports | Retains 694 source projections (662 corpus/database projections and 32 publication entries; 21 newly added consisting of 4 ChEBI JSONs, 3 UniProtKB/Swiss-Prot JSONs with preserved array indices and organism.lineage, 12 Europe PMC MED core JSON paraphrases, and 2 PMC full-text XML paraphrases), verified 21/21 for exact raw-byte SHA-256 parity, 23/23 JSON Pointer and source_license parity, byte-identical 0..672 prefix, and 0 orphans. |
| ev-primary-sources | https://www.ebi.ac.uk/europepmc/webservices/rest/; 14 publication projections (PMIDs 2821001, 8449924, 22419154/PMC3326194, 27334004, 34323477, 24301602, 11872709, 12719425, 221006, 10940017, 17888910, 31551329/PMC6759758, 19889098, 27040778), 4 ChEBI API payloads, and 3 UniProt entries (Q07340, Q07341, Q9L4N4) | supports | Independent line-by-line audit against cached raw API responses and full-text XMLs verified chemical structures/stereochemistry, sequence residues (Q07340 Thr-340, Q07341 Pro-188, Q9L4N4 His-698), ECO codes, author attributions, MEDLINE publication types across all 32 retained PMIDs (30 primary studies + 2 reviews), and absence of copyrighted abstract prose copying. |
| ev-provenance-readme | data/provenance/README.md@7f80810ccbd761010f068fe6cb9079a94ea0c731; sections Current corpus summary (2026-12-11) and Microbiology-domain follow-up expansion (2026-12-11) | supports | Documents verified 122-record corpus totals (82 PROSTHETIC_GROUP, 30 COENZYME, 16 METAL_ION; 192 append-only sidecars; 694 source projections; 32 publication entries = 30 primary + 2 MEDLINE-indexed reviews), depth-7 ChEBI closure (624 non-siderophore entities, 310 concrete uncovered in 296 conjugate clusters + 686 non-is_a neighbor check), Swiss-Prot microbial COFACTOR (121) / Binding_Site_Annotation (781) / MOD_RES-CROSSLNK (135) sweeps, explicit exclusions, and expanded upstream ChEBI role-gap entries. |
| ev-root-readme | README.md@7f80810ccbd761010f068fe6cb9079a94ea0c731; line 5 (corpus count summary) | supports | Synchronizes repository overview count to 122 curated cofactor entities. |
| ev-gate-checks | data/cofactors/factor-iiim-cobamide.yaml@7f80810ccbd761010f068fe6cb9079a94ea0c731; just check (122 records, 192 sidecars, 694 projections, 269 passed, 3 skipped), just check-vendored (22/22 OK), and just build-site &amp;&amp; just check-site (123 pages, 122 records) | supports | All native lint, LinkML validation, offline seed_audit, regression pytest (including 16 new scientific tests in tests/test_curated_evidence.py), governed vendored sync, and deterministic static site checks passed with exit code 0 at commit 7f80810ccbd761010f068fe6cb9079a94ea0c731. |
| ev-prior-baseline | reviews/structured/20261210T223801Z-pr24-independent-review/review.yaml; 118-record origin/main baseline (commit 98e646d) and 14 original seeds | context_only | Confirmed all 118 existing records (including all 14 initial seeds), all 184 prior history sidecars, curation/mim_candidates.tsv, all 22 governed files, and all prior immutable structured review bundles remain unchanged. |

## Limits And Additional Notes

- Upstream ChEBI role-gating boundary: 17 additional microbial cofactors (including 2'-(5''-phosphoribosyl)-3'-dephospho-CoA CHEBI:65332, 1,5-dihydrocoenzyme F420 CHEBI:15823/57530/139511, CaMn4O5 OEC CHEBI:189552, tetrahydrosarcinapterin CHEBI:59345/59924, dihydromethanophenazine CHEBI:50375, ubiquinone-8 CHEBI:61683, menaquinone-8 CHEBI:44027, plastoquinone-9 CHEBI:28377, caldariellaquinone CHEBI:73387, 2-demethylmenaquinone-8 CHEBI:48455, bacteriopheophytin a CHEBI:41213, pheophytin a CHEBI:44898, Zn-bacteriochlorophyll a CHEBI:29709, phycoerythrobilin CHEBI:15618, salinixanthin CHEBI:219950, FMN-L-serine CHEBI:156050, and (R)-lipoamide CHEBI:83094) plus FeGP cofactor (no ChEBI entity) lack required CHEBI:23357/23354/26348 roles enforced by seed_audit.py and remain documented in data/provenance/README.md until upstream ChEBI updates.
- Upstream 2-star ChEBI and non-structural caveats: CHEBI:157765 (Factor IIIm) is a 2-star ChEBI entry whose SMILES draws Co(I) base-on with C6-methoxy relative to ribose-N1, and PDB:4DJD/PMC3326194 models a 5,6-dimethylbenzimidazole lower ligand due to thermal disorder; CHEBI:189420 (divinyl chlorophyll a') relies on HAMAP rule-based/similarity UniProt annotations (Q9L4N4) and HPLC profiling (review PMID:27334004) pending atomic-resolution Prochlorococcus PSI structures. Both caveats are explicitly disclosed on the records.
- Abstract vs full-text inspection boundary: 2 open-access PMC full-text XMLs (PMC3326194 / PMID:22419154 and PMC6759758 / PMID:31551329) were inspected in full, while the remaining 12 newly added publication entries were verified from Europe PMC MED core abstracts without paywalled PDF extraction; all claims are strictly bounded to the inspected text.
- Cross-corpus link coverage: none of the 4 new cofactors have matching entries in the pinned MIM (0529fc6b), PathwayMech (9584009d), or ProteinTraitsMech (8d08b33c) snapshots; all 12 cross-corpus gaps are recorded explicitly, and all 39 existing MIM links remain PROVISIONAL pending upstream MIM: ID adoption.
- Viridiplantae/land-plant exclusion remains enforced per requested microbiology scope. Remote CI and PR merge decisions remain separate from this review.
- Pre-commit adversarial Round 1 surfaced 6 Major findings (M1 wrong first-author title Addlesee -&gt; Qian on PMID:12719425; M2 unbacked PDB:4DJE/4DJF accessions and 4DJF methylcobalamin detail vs PMC3326194 XXXX placeholders; M3 missing Q07340 /features/7 binding-site pointer and ECO:0000305 distinction; M4 PMID:221006 active-site cob(II)amide degradation-product base-on conflation; M5 PMID:31551329 Ado[Ade]Cba vs CN[Ade]Cba growth EC50 and Ec MCM Ado[2-MeAde]Cba attribution; M6 11-word verbatim copy from PMID:27040778 abstract plus missing species-specific remodeling qualifier) and 8 Minor findings (m1-m8), followed by 3 bounded Minor items in Round 2 (m9 8-token XML overlap in seed_sources.json[692]; m10 exact MEDLINE-indexed 30 primary + 2 review split across all 32 retained PMIDs including PMID:9479449; m11 provenance README wording lag behind M4). All 6 Major, 11 Minor, and Informational I1/I3 items were remediated via 4 append-only cofactormech new-history EDIT transactions and provenance/test updates prior to commit 7f80810ccbd761010f068fe6cb9079a94ea0c731 and confirmed RESOLVED with final sign-off pass (0 Blocker, 0 Major, 0 Minor).
- This immutable review assesses source.state=git_commit at exact revision 7f80810ccbd761010f068fe6cb9079a94ea0c731. The subsequent commit adding this review bundle changes repository HEAD without altering any reviewed scientific input bytes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T023830Z-microbiology-cofactor-followup-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Independent adversarial scientific and provenance review of the microbiology-domain
  cofactor follow-up expansion
started_at: '2026-12-11T01:56:00Z'
finished_at: '2026-12-11T02:38:30Z'
reviewer:
  identity: Antigravity independent read-only adversarial review subagent (Rounds
    1-3)
  kind: agent
  model: Gemini
  independence: independent
  independence_basis: An independent read-only research subagent (6f1366f5-54e2-4b9b-beed-909850d938b0)
    audited all 4 newly created microbiology cofactor records, all 8 new append-only
    history sidecars, all 21 newly added seed_sources.json projections against raw
    ChEBI/UniProt/Europe PMC/PMC XML caches, verbatim-abstract overlap checks, README.md,
    data/provenance/README.md, tests/test_curated_evidence.py, and the depth-7 ChEBI/Swiss-Prot/PTM/PathwayMech/MIM
    discovery frontiers without write access across three passes (initial review,
    remediation re-review, and final sign-off); the curator serialized and saved this
    YAML directly from the independent pass sign-off and live workspace gate outputs
    at exact commit 7f80810ccbd761010f068fe6cb9079a94ea0c731.
skill: CofactorMech docs/record-review-profile.md, .agents/skills/review-yaml-record/SKILL.md,
  and governed structured-record-review contract
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'All 4 newly added microbiology-domain cofactor records (expanding CofactorMech
  from 118 to 122 records: factor-iiim-cobamide CHEBI:157765, divinyl-chlorophyll-a-prime
  CHEBI:189420, geranylgeranyl-bacteriochlorophyll-a CHEBI:91131, and adenosylpseudocobalamin
  CHEBI:48573) carry verified ChEBI cofactor roles, exact raw-byte SHA-256 source
  projections (21 new, 694 total, 0 orphans), strictly evidence-scoped descriptions,
  and append-only curation history (8 new sidecars, 192 total) at commit 7f80810ccbd761010f068fe6cb9079a94ea0c731.
  Zero unresolved Blocker, Major, or Minor findings remain after resolving all 6 Major
  (M1-M6) and 11 Minor (m1-m11) findings raised across Rounds 1-2 and confirming clean
  sign-off across all 4 records, provenance docs, and regression tests. All 118 prior
  records (including the 14 initial seeds), 184 prior sidecars, 22 governed vendored
  artifacts, and prior structured review bundles remain untouched. This review does
  not authorize a merge or promote provisional MIM status.'
source:
  git_revision: 7f80810ccbd761010f068fe6cb9079a94ea0c731
  state: git_commit
  inputs:
  - path: README.md
    sha256: 9a93a537467d41631c9db2970ec3b7ea47ff61fbec7ca22400fe19f3e2860308
    role: context
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    sha256: b726a50933d5ca2c069018373bbe100ef4863f3fbe1793f7aa1b739698f53c1f
    role: target
  - path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
    sha256: a241be61fdf9a8e10323349b4cb805f3b5fd648cc69f8e1a16d5c93408532fde
    role: target
  - path: data/cofactors/factor-iiim-cobamide.yaml
    sha256: 3a09ef0b545c55cecbe96c621a004b6eb4a873959465e18083d22619ba4d3007
    role: target
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    sha256: 44a2b795075e21883a4aa3e2397c46920ad912d1b562580476aefce3172e8b84
    role: target
  - path: data/provenance/README.md
    sha256: 4f7ae75d8cbb89aa05359a32b827ef88ba87304675a481aa049bcf2799527ecb
    role: context
  - path: data/provenance/seed_sources.json
    sha256: a4840e9f2ccb616726f7a5b0e20aae11443b0b03fa504f3021b79443df640de1
    role: context
  - path: history/records/adenosylpseudocobalamin/2026-12-11T015405Z-antigravity-curator-38a30c.yaml
    sha256: afb1f1d6658ed9f3d183b28be7b7cd825d53d5539b1b4309a9abb3df9068528f
    role: context
  - path: history/records/adenosylpseudocobalamin/2026-12-11T022018Z-antigravity-curator-d8f772.yaml
    sha256: 3914d80b9e3000ec0e9e3eea96da954d2b2ff2371a2eee21dba81e23bd1eea27
    role: context
  - path: history/records/divinyl-chlorophyll-a-prime/2026-12-11T015345Z-antigravity-curator-0a001d.yaml
    sha256: 4127a2d02374eedbe6ca8dbe119abb710af6685b958647db017bb9f1f0b8288a
    role: context
  - path: history/records/divinyl-chlorophyll-a-prime/2026-12-11T022002Z-antigravity-curator-5fdb7f.yaml
    sha256: f505f8b4bedd3850e0f94eae241d61a7b805f2e64c061611cff25c634457e879
    role: context
  - path: history/records/factor-iiim-cobamide/2026-12-11T015333Z-antigravity-curator-8d65bf.yaml
    sha256: 44b62532876b823565f2e1bb7aef49d9a106e3d7a585321913572034dbdcd62f
    role: context
  - path: history/records/factor-iiim-cobamide/2026-12-11T021954Z-antigravity-curator-1e0006.yaml
    sha256: 9d840ec3ba916aa88afa157bc50c60d71ea0626a6f35b30704dbd77684e1eb64
    role: context
  - path: history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T015356Z-antigravity-curator-833ed9.yaml
    sha256: 693a87a13fc1943435d88ade6b876c789dba6c6c02e60688f82b6146cb869c2a
    role: context
  - path: history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T022010Z-antigravity-curator-3365fd.yaml
    sha256: 22e5c9b0fdff412bd9d09dccd43c6b28b8243616f4714e865d1d7c274de76683
    role: context
  - path: tests/test_curated_evidence.py
    sha256: 96dc151831c58e0d9ac97a3231b3040ce6b6d6dc0e66c26e152b93b518ae2e24
    role: context
scope:
  description: All 4 newly created microbiology-domain CofactorRecord files (factor-iiim-cobamide,
    divinyl-chlorophyll-a-prime, geranylgeranyl-bacteriochlorophyll-a, adenosylpseudocobalamin),
    audited alongside all 8 new append-only history sidecars (192 total), all 21 new
    seed_sources.json projections (694 total), README.md, data/provenance/README.md,
    tests/test_curated_evidence.py, exclusion and role-gap accounting across the depth-7
    ChEBI/Swiss-Prot/PTM/PathwayMech/MIM sweeps, and baseline immutability.
  selection: Every CofactorRecord created in the 2026-12-11 microbiology-domain follow-up
    expansion at exact commit 7f80810ccbd761010f068fe6cb9079a94ea0c731; no sampling.
  coverage: full
  population_size: 4
  reviewed_target_ids:
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
targets:
- target_id: CofactorMech:factor-iiim-cobamide
  path: data/cofactors/factor-iiim-cobamide.yaml
  label: 5-methoxybenzimidazolylcob(I)amide (Factor IIIm) (CHEBI:157765)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/factor-iiim-cobamide.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:divinyl-chlorophyll-a-prime
  path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
  label: divinyl chlorophyll a' (CHEBI:189420)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
  label: geranylgeranyl bacteriochlorophyll a (CHEBI:91131)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:adenosylpseudocobalamin
  path: data/cofactors/adenosylpseudocobalamin.yaml
  label: adenosylpseudocobalamin (adenosylpseudocoenzyme B12) (CHEBI:48573)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/adenosylpseudocobalamin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
checks:
- check_id: just-check
  name: Full native lint, LinkML validation, seed audit, and pytest suite
  status: passed
  required: true
  summary: Passed ruff check, cofactormech validate (122 cofactor records, 192 append-only
    history sidecars), offline seed_audit (122 records, 162 candidate rows, 39 supplier
    links, 694 source projections), and pytest (269 passed, 3 skipped).
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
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
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
- check_id: just-site-check
  name: Deterministic static catalogue build and integrity verification
  status: passed
  required: true
  summary: Built static site into build/site and verified bound file hashes and all
    local links/fragments across 123 pages and 122 cofactor records.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
  command: just build-site && just check-site
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
- check_id: independent-adversarial-review
  name: Independent read-only adversarial scientific and provenance audit (Rounds
    1-3)
  status: passed
  required: true
  summary: Independent read-only research subagent (6f1366f5-54e2-4b9b-beed-909850d938b0)
    audited all 4 new records, 8 new history sidecars, 21 new source projections,
    raw ChEBI/UniProt/Europe PMC/PMC XML sources, docs, and tests across three passes,
    signing off with final verdict pass (0 Blocker, 0 Major, 0 Minor) after confirming
    remediation of M1-M6 and m1-m11.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
  command: Read-only adversarial scientific verification (subagent 6f1366f5-54e2-4b9b-beed-909850d938b0)
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-seed-sources
  - ev-primary-sources
  - ev-provenance-readme
  - ev-prior-baseline
evidence:
- evidence_id: ev-seed-sources
  kind: database
  reference: data/provenance/seed_sources.json@7f80810ccbd761010f068fe6cb9079a94ea0c731
  locator: $.sources[673:694] (21 newly added projections; 694 total)
  accessed_at: '2026-12-11T02:27:00Z'
  support: supports
  summary: Retains 694 source projections (662 corpus/database projections and 32
    publication entries; 21 newly added consisting of 4 ChEBI JSONs, 3 UniProtKB/Swiss-Prot
    JSONs with preserved array indices and organism.lineage, 12 Europe PMC MED core
    JSON paraphrases, and 2 PMC full-text XML paraphrases), verified 21/21 for exact
    raw-byte SHA-256 parity, 23/23 JSON Pointer and source_license parity, byte-identical
    0..672 prefix, and 0 orphans.
  snapshot_sha256: a4840e9f2ccb616726f7a5b0e20aae11443b0b03fa504f3021b79443df640de1
- evidence_id: ev-primary-sources
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/
  locator: 14 publication projections (PMIDs 2821001, 8449924, 22419154/PMC3326194,
    27334004, 34323477, 24301602, 11872709, 12719425, 221006, 10940017, 17888910,
    31551329/PMC6759758, 19889098, 27040778), 4 ChEBI API payloads, and 3 UniProt
    entries (Q07340, Q07341, Q9L4N4)
  accessed_at: '2026-12-11T02:27:00Z'
  support: supports
  summary: Independent line-by-line audit against cached raw API responses and full-text
    XMLs verified chemical structures/stereochemistry, sequence residues (Q07340 Thr-340,
    Q07341 Pro-188, Q9L4N4 His-698), ECO codes, author attributions, MEDLINE publication
    types across all 32 retained PMIDs (30 primary studies + 2 reviews), and absence
    of copyrighted abstract prose copying.
- evidence_id: ev-provenance-readme
  kind: record_content
  reference: data/provenance/README.md@7f80810ccbd761010f068fe6cb9079a94ea0c731
  locator: sections Current corpus summary (2026-12-11) and Microbiology-domain follow-up
    expansion (2026-12-11)
  accessed_at: '2026-12-11T02:27:00Z'
  support: supports
  summary: Documents verified 122-record corpus totals (82 PROSTHETIC_GROUP, 30 COENZYME,
    16 METAL_ION; 192 append-only sidecars; 694 source projections; 32 publication
    entries = 30 primary + 2 MEDLINE-indexed reviews), depth-7 ChEBI closure (624
    non-siderophore entities, 310 concrete uncovered in 296 conjugate clusters + 686
    non-is_a neighbor check), Swiss-Prot microbial COFACTOR (121) / Binding_Site_Annotation
    (781) / MOD_RES-CROSSLNK (135) sweeps, explicit exclusions, and expanded upstream
    ChEBI role-gap entries.
  snapshot_sha256: 4f7ae75d8cbb89aa05359a32b827ef88ba87304675a481aa049bcf2799527ecb
  search_scope: 'Exhaustive second microbiology-domain sweep (Bacteria, Archaea, Fungi,
    non-plant microbial Eukaryotes/protists/microalgae, excluding Viridiplantae) combining:
    (1) full-depth ChEBI cofactor-role transitive closure to termination at depth
    7 (624 non-siderophore entities; 310 concrete uncovered in 296 conjugate clusters)
    plus 686 non-is_a neighbors, (2) reviewed Swiss-Prot microbial COFACTOR (121),
    Binding_Site_Annotation (781), and MOD_RES/CROSSLNK (135) SPARQL sweeps, (3) all
    287 untruncated PTM cofactor_requirement/chebi/*.yaml concepts at 8d08b33c, (4)
    all 282 PathwayMech pathways at 9584009d, (5) all 162 MIM candidates at 0529fc6b,
    and (6) a 144-term microbial cofactor literature checklist.'
- evidence_id: ev-root-readme
  kind: record_content
  reference: README.md@7f80810ccbd761010f068fe6cb9079a94ea0c731
  locator: line 5 (corpus count summary)
  accessed_at: '2026-12-11T02:27:00Z'
  support: supports
  summary: Synchronizes repository overview count to 122 curated cofactor entities.
  snapshot_sha256: 9a93a537467d41631c9db2970ec3b7ea47ff61fbec7ca22400fe19f3e2860308
- evidence_id: ev-gate-checks
  kind: validation
  reference: data/cofactors/factor-iiim-cobamide.yaml@7f80810ccbd761010f068fe6cb9079a94ea0c731
  locator: just check (122 records, 192 sidecars, 694 projections, 269 passed, 3 skipped),
    just check-vendored (22/22 OK), and just build-site && just check-site (123 pages,
    122 records)
  accessed_at: '2026-12-11T02:38:10Z'
  support: supports
  summary: All native lint, LinkML validation, offline seed_audit, regression pytest
    (including 16 new scientific tests in tests/test_curated_evidence.py), governed
    vendored sync, and deterministic static site checks passed with exit code 0 at
    commit 7f80810ccbd761010f068fe6cb9079a94ea0c731.
- evidence_id: ev-prior-baseline
  kind: prior_review
  reference: reviews/structured/20261210T223801Z-pr24-independent-review/review.yaml
  locator: 118-record origin/main baseline (commit 98e646d) and 14 original seeds
  accessed_at: '2026-12-11T02:27:00Z'
  support: context_only
  summary: Confirmed all 118 existing records (including all 14 initial seeds), all
    184 prior history sidecars, curation/mim_candidates.tsv, all 22 governed files,
    and all prior immutable structured review bundles remain unchanged.
assessments:
- assessment_id: factor-iiim-cobamide-scientific-audit
  area: evidence
  topic: Factor IIIm cobamide (CHEBI:157765) identity, UniProt binding sites, and
    crystallographic caveat
  outcome: supported
  summary: Verified 5-methoxybenzimidazolylcob(I)amide (CHEBI:157765) as the native
    corrinoid prosthetic group of Neomoorella thermoacetica CoFeSP (Q07340 FUNCTION
    /comments/0 and binding site /features/7 Thr-340 ECO:0000305/ECO:0007744; Q07341
    /features/2 Pro-188 ECO:0000269/ECO:0007744; PMIDs 2821001, 8449924, 22419154/PMC3326194),
    explicitly disclosing Co(I)/Co(II)/methyl-Co(III) cycling states, the base-on
    ChEBI sibling CHEBI:157767 and 2-star SMILES caveat, equal in vitro efficiency
    with cobalamin, and the PMC3326194 thermal-disorder cobalamin modeling caveat.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - ev-seed-sources
  - ev-primary-sources
  - ev-gate-checks
- assessment_id: divinyl-chlorophyll-a-prime-scientific-audit
  area: evidence
  topic: Divinyl chlorophyll a' (CHEBI:189420) stereochemistry and Prochlorococcus
    PSI scope
  outcome: supported
  summary: Verified C13(2)-epimer relationship to CHEBI:73113 and 8-vinyl sibling
    relationship to CHEBI:189419, UniProt Q9L4N4 His-698 HAMAP rule-based binding
    site (ECO:0000255) and similarity P700 note (ECO:0000250), HPLC review evidence
    across four Prochlorococcus strains (PMID:27334004), and honest disclosure that
    atomic-resolution Prochlorococcus PSI structural confirmation remains pending.
  target_ids:
  - CofactorMech:divinyl-chlorophyll-a-prime
  evidence_ids:
  - ev-seed-sources
  - ev-primary-sources
  - ev-gate-checks
- assessment_id: geranylgeranyl-bacteriochlorophyll-a-scientific-audit
  area: evidence
  topic: Geranylgeranyl bacteriochlorophyll a (CHEBI:91131) native R. rubrum LH1-RC
    role and bchP caveat
  outcome: supported
  summary: Verified 3-star all-trans-geranylgeranyl BChl a (CHEBI:91131) as the mature
    native photosynthetic prosthetic group of wild-type Rhodospirillum rubrum (2.76
    A cryo-EM PMID:34323477, normal-phase HPLC PMID:24301602, natural bchP variant
    PMID:11872709) while explicitly scoping heterologous Rhodobacter sphaeroides bchP
    phytyl-substitution competence (Qian et al. 2003, PMID:12719425) and upstream
    UniProt RC annotation gaps.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - ev-seed-sources
  - ev-primary-sources
  - ev-gate-checks
- assessment_id: adenosylpseudocobalamin-scientific-audit
  area: evidence
  topic: Adenosylpseudocobalamin (CHEBI:48573) N7-adeninyl structure, enzymatic catalysis,
    and ortholog selectivity
  outcome: supported
  summary: Verified 3-star alpha-N7-adeninyl cobamide coenzyme (CHEBI:48573) with
    L. leichmannii RNR coenzyme reaction and active-site cob(II)amide EPR base-on
    evidence (PMID:221006), NMR proof of native 7-adeninylcobamide scaffolds in C.
    cochlearium (PMID:10940017) and L. reuteri CRL1098 (PMID:17888910), ortholog-specific
    MCM selectivity distinguishing in vitro Ado[Ade]Cba Sm MCM binding from in vivo
    CN[Ade]Cba growth EC50 and Ec MCM Ado[2-MeAde]Cba affinity (PMID:31551329/PMC6759758),
    R. sphaeroides CbiZ remodeling initiation (PMID:19889098), and cyanobacterial/microalgal
    bioavailability contrasts (PMID:27040778).
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - ev-seed-sources
  - ev-primary-sources
  - ev-gate-checks
- assessment_id: provenance-history-and-frontier-accounting
  area: provenance
  topic: Append-only history, SHA-256 projections, copyright hygiene, regression tests,
    and frontier exhaustion
  outcome: supported
  summary: All 8 new history sidecars (4 CREATE + 4 remediation EDIT; 192 total) were
    generated via cofactormech new-history with ai_agent provenance; all 21 new source
    projections match raw SHA-256 digests with 0 orphans and zero verbatim abstract
    copying; 16 new regression tests lock in scientific distinctions; and exhaustive
    depth-7 ChEBI/Swiss-Prot/PTM/PathwayMech/MIM sweeps confirmed zero missed admissible
    microbiology cofactors.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - ev-seed-sources
  - ev-provenance-readme
  - ev-root-readme
  - ev-gate-checks
  - ev-prior-baseline
  metrics:
  - name: newly_curated_microbiology_cofactors
    value: 4.0
    unit: records
    definition: Newly curated microbiology-domain CofactorRecord files verified at
      commit 7f80810ccbd761010f068fe6cb9079a94ea0c731 (expanding corpus from 118 to
      122).
    denominator: 122
  - name: concrete_uncovered_chebi_depth7_audited
    value: 310.0
    unit: chebi_entities
    definition: Concrete uncovered ChEBI entities (296 conjugate clusters across 624
      non-siderophore entities terminating at depth 7, plus 686 non-is_a neighbors)
      audited to confirm frontier exhaustion under the native role gate.
    denominator: 310
findings: []
actions: []
limitations:
- 'Upstream ChEBI role-gating boundary: 17 additional microbial cofactors (including
  2''-(5''''-phosphoribosyl)-3''-dephospho-CoA CHEBI:65332, 1,5-dihydrocoenzyme F420
  CHEBI:15823/57530/139511, CaMn4O5 OEC CHEBI:189552, tetrahydrosarcinapterin CHEBI:59345/59924,
  dihydromethanophenazine CHEBI:50375, ubiquinone-8 CHEBI:61683, menaquinone-8 CHEBI:44027,
  plastoquinone-9 CHEBI:28377, caldariellaquinone CHEBI:73387, 2-demethylmenaquinone-8
  CHEBI:48455, bacteriopheophytin a CHEBI:41213, pheophytin a CHEBI:44898, Zn-bacteriochlorophyll
  a CHEBI:29709, phycoerythrobilin CHEBI:15618, salinixanthin CHEBI:219950, FMN-L-serine
  CHEBI:156050, and (R)-lipoamide CHEBI:83094) plus FeGP cofactor (no ChEBI entity)
  lack required CHEBI:23357/23354/26348 roles enforced by seed_audit.py and remain
  documented in data/provenance/README.md until upstream ChEBI updates.'
- 'Upstream 2-star ChEBI and non-structural caveats: CHEBI:157765 (Factor IIIm) is
  a 2-star ChEBI entry whose SMILES draws Co(I) base-on with C6-methoxy relative to
  ribose-N1, and PDB:4DJD/PMC3326194 models a 5,6-dimethylbenzimidazole lower ligand
  due to thermal disorder; CHEBI:189420 (divinyl chlorophyll a'') relies on HAMAP
  rule-based/similarity UniProt annotations (Q9L4N4) and HPLC profiling (review PMID:27334004)
  pending atomic-resolution Prochlorococcus PSI structures. Both caveats are explicitly
  disclosed on the records.'
- 'Abstract vs full-text inspection boundary: 2 open-access PMC full-text XMLs (PMC3326194
  / PMID:22419154 and PMC6759758 / PMID:31551329) were inspected in full, while the
  remaining 12 newly added publication entries were verified from Europe PMC MED core
  abstracts without paywalled PDF extraction; all claims are strictly bounded to the
  inspected text.'
- 'Cross-corpus link coverage: none of the 4 new cofactors have matching entries in
  the pinned MIM (0529fc6b), PathwayMech (9584009d), or ProteinTraitsMech (8d08b33c)
  snapshots; all 12 cross-corpus gaps are recorded explicitly, and all 39 existing
  MIM links remain PROVISIONAL pending upstream MIM: ID adoption.'
- Viridiplantae/land-plant exclusion remains enforced per requested microbiology scope.
  Remote CI and PR merge decisions remain separate from this review.
notes:
- Pre-commit adversarial Round 1 surfaced 6 Major findings (M1 wrong first-author
  title Addlesee -> Qian on PMID:12719425; M2 unbacked PDB:4DJE/4DJF accessions and
  4DJF methylcobalamin detail vs PMC3326194 XXXX placeholders; M3 missing Q07340 /features/7
  binding-site pointer and ECO:0000305 distinction; M4 PMID:221006 active-site cob(II)amide
  degradation-product base-on conflation; M5 PMID:31551329 Ado[Ade]Cba vs CN[Ade]Cba
  growth EC50 and Ec MCM Ado[2-MeAde]Cba attribution; M6 11-word verbatim copy from
  PMID:27040778 abstract plus missing species-specific remodeling qualifier) and 8
  Minor findings (m1-m8), followed by 3 bounded Minor items in Round 2 (m9 8-token
  XML overlap in seed_sources.json[692]; m10 exact MEDLINE-indexed 30 primary + 2
  review split across all 32 retained PMIDs including PMID:9479449; m11 provenance
  README wording lag behind M4). All 6 Major, 11 Minor, and Informational I1/I3 items
  were remediated via 4 append-only cofactormech new-history EDIT transactions and
  provenance/test updates prior to commit 7f80810ccbd761010f068fe6cb9079a94ea0c731
  and confirmed RESOLVED with final sign-off pass (0 Blocker, 0 Major, 0 Minor).
- This immutable review assesses source.state=git_commit at exact revision 7f80810ccbd761010f068fe6cb9079a94ea0c731.
  The subsequent commit adding this review bundle changes repository HEAD without
  altering any reviewed scientific input bytes.
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261210T070521Z-microbiology-cofactor-expansion-review
  relationship: expands_on
- repository: CultureBotAI/CofactorMech
  review_id: 20261210T223801Z-pr24-independent-review
  relationship: expands_on
tags:
- microbiology
- independent-review
- full-depth-chebi-closure
- binding-site-sweep
```
