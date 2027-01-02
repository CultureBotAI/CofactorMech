# Provenance and curation accounting

## Discovery proposals (2026-12-31)

Three proposed electron carriers bring the corpus to 128 records. The
coenzyme assignments describe experimental redox roles. The data leave
native requirements open.

- [6-Decylubiquinone](../cofactors/6-decylubiquinone.yaml) accepted electrons
  from [Escherichia coli NDH-1](https://pubmed.ncbi.nlm.nih.gov/11997136/).
  In a [separate vesicle study](https://doi.org/10.1371/journal.pone.0017420),
  50 µM decylubiquinone increased oxidase activity in wild-type vesicles
  and decreased it in three lysine variants (Table 2). Decylubiquinone
  stimulated proton translocation in wild-type vesicles and failed to
  stimulate it in the variants. Low enzyme activity may limit detection.
  For the wild-type proton assay, the abstract and Results give 50 µM,
  while the Figure 6 caption gives 100 µM. This proposal covers the
  analogue added in those assays.
- [1,4-Benzoquinone](../cofactors/1-4-benzoquinone.yaml) served as the
  [recyclable acceptor for pyranose 2-oxidase](https://pubmed.ncbi.nlm.nih.gov/18495282/).
  The graph follows a separate experiment in which a
  [Trametes versicolor reductase](https://pubmed.ncbi.nlm.nih.gov/17846587/)
  used the quinone as a substrate and preferred FAD as its cofactor.
- [Hydroquinone](../cofactors/hydroquinone.yaml) is the reduced carrier.
  [Pleurotus eryngii cultures](https://pubmed.ncbi.nlm.nih.gov/9056249/)
  showed laccase-mediated oxidation during quinone cycling. A separate
  [recombinant laccase assay](https://pubmed.ncbi.nlm.nih.gov/26867601/)
  used ABTS as mediator.

The twelve new projections cover three ChEBI compounds, six primary
abstracts and three ProteinTraitsMech classes. Each article entry identifies its original result index in the
saved Europe PMC API response and retains a short attributed excerpt.
The search covered 162 ingredient candidates, 39 retained pathway projections
and the three corresponding ProteinTraitsMech requirement classes at the
pinned revisions. Each `proteintraitsmech` identifier points to the
[ProteinTraitsMech requirement classes](https://github.com/CultureBotAI/proteintraitsmech/tree/8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f/data/traits/function/cofactor_requirement/chebi).
The three links verify the chemical identity of the concepts. The assays
leave protein-specific requirements open in all three records.

## Discovery proposals (2026-12-30)

Three proposals bring the corpus to 125 records. Each carries `PROPOSED` in
its inline CREATE summary and matching history sidecar. Earlier exclusions
below document the original search decisions. The proposals address narrower
questions about protein function in the following experiments.

- [Strontium(2+)](../cofactors/strontium.yaml) replaced calcium in
  [oxygen-evolving photosystem II](https://pubmed.ncbi.nlm.nih.gov/14990562/).
  The [structure in a second species](https://pubmed.ncbi.nlm.nih.gov/23426624/)
  supports metal placement. The two chloride ingredients supply the ion by
  composition only. Their provisional links bring the total to 41 links across
  40 paths, leaving 122 of 162 ingredient candidates deferred.
- [Geranylgeranyl-chlorophyll a](../cofactors/geranylgeranyl-chlorophyll-a.yaml)
  served as a pigment in [functional mutant photosystems](https://pubmed.ncbi.nlm.nih.gov/15694347/).
  The complexes [degraded rapidly in high light](https://pubmed.ncbi.nlm.nih.gov/23039123/).
  The proposal covers this mutant context only.
- [The R,S form of AdoMet](../cofactors/r-s-adenosyl-l-methionine.yaml)
  [donated methyl groups in yeast enzyme assays](https://pubmed.ncbi.nlm.nih.gov/17264075/).
  [Stationary-phase measurements](https://pubmed.ncbi.nlm.nih.gov/20421295/)
  support a role in clearance. The parent SAM record leaves sulfur
  stereochemistry open.

The 11 new projections cover five ChEBI entries and six primary study
abstracts. Each publication projection retains a short attributed excerpt
from the Europe PMC MED abstract, a locator and a curator summary. Full texts
were outside this assessment. The cross-corpus search covered the 162 pinned
ingredient candidates, 39 retained pathway projections and 287 pinned
cofactor concept filenames. The [strontium concept](https://github.com/CultureBotAI/proteintraitsmech/blob/8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f/data/traits/function/cofactor_requirement/chebi/strontium-2-chebi35104.yaml)
defines a general requirement. A native protein requirement for strontium
remains open.

## Corpus summary (2026-12-11)

The repository then contained **122 curated cofactor entities** covering
microbiology and non-plant eukaryotic model organisms (14 initial seed records
from 2026-11-08, 101 microbiology-domain additions on 2026-12-10, 3 eukaryotic
model-organism/cross-domain additions on 2026-12-10, and 4 microbiology-domain
follow-up additions on 2026-12-11; multi-label category counts: 81
`PROSTHETIC_GROUP`, 30 `COENZYME`, and 16 `METAL_ION`), backed by **195**
append-only history sidecars under `history/records/`. Across the pinned
upstream corpora there are **39** MediaIngredientMech supplier/precursor links
(across 38 unique candidate paths, with 124 of the 162 current-role candidates
explicitly deferred), **52** PathwayMech links (across 37 unique pathway files),
and **154** ProteinTraitsMech links (89 conceptual `COFACTOR_REQ` links and 65
named EC exemplar links). `seed_sources.json` retained **696** source projections
with the SHA-256 digests of their original responses or files. The 33
publication entries (31 primary studies and 2 MEDLINE-indexed reviews) include
bibliographic facts and curator summaries with source-specific rights
information. A supplier link documents chemical
composition or a known precursor relationship. Uptake, bioavailability and
organism-specific requirements need separate evidence.

## Initial seed baseline (2026-11-08)

The initial 2026-11-08 seed contained 14 cofactor entities: six coenzymes, three
prosthetic groups and five metal ions, with 28 ingredient supply links (134
deferred candidates), 12 pathway links, 14 PTM requirement-concept links, three
additional named enzyme-example links, and 232 selected source projections.

### Initial baseline candidate accounting (2026-11-08)

`curation/mim_candidates.tsv` inventories every record whose current
`nutritional_roles` contains COFACTOR_PROVIDER, VITAMIN_SOURCE or TRACE_ELEMENT at
MIM commit `0529fc6bc065bfa04aba0aed234f6b0cfad6a142`. It retains 162 unique paths:
four cofactor-provider records, 57 vitamin-source records and 101 trace-element
records. Calcium_Pantothenate carries two vitamin-source assertions, yielding
58 assertions. The requested eight cofactor providers were not reproduced.
Historical TRACE_ELEMENT text in Kbr, Ki, Licl, Nabr and Naf was excluded because
those records currently carry MINERAL_SOURCE. Role assignment alone was never
used to establish cofactor activity.

In the 2026-11-08 initial seed, 28 candidates had curated supplier links and 134
were explicitly deferred (30 formulations/mixtures, 38 vitamins or precursors,
53 metal/nonmetal candidates, 12 chemical identities and one cofactor chemistry
case); the 2026-12-10 microbiology expansion below promoted 10 additional unique
paths (11 links, bringing totals to 39 supplier links across 38 unique paths and
124 deferred candidates). These are research dispositions, not claims that the
candidates lack biological activity. Haemin (CHEBI:50385) remains deferred:
chloridoiron(III) chemistry is not substituted for ferroheme, ferriheme or an
unspecified heme requirement. Generic cobalamin is not substituted for
methyl/adenosylcobalamin.

MIM issue 1265 was open and main still matched the cited revision when checked
on 2026-11-08. Every MIM link is PROVISIONAL and retains the actual legacy ID plus
source path; paths distinguish duplicate chemical IDs. Adopt stable MIM IDs only
from an actual published migration, preserving this earlier provenance.

## Sources and attribution

The CultureBotAI repository authors and their cited contributors supply the
source records. Each link names the exact immutable file and commit:

| Corpus | Commit | Licence source |
| --- | --- | --- |
| MIM | `0529fc6bc065bfa04aba0aed234f6b0cfad6a142` | [MIM LICENSE](https://github.com/CultureBotAI/MediaIngredientMech/blob/0529fc6bc065bfa04aba0aed234f6b0cfad6a142/LICENSE) |
| PathwayMech | `9584009d49579267233124f4a1057b9425a007d9` | [PathwayMech LICENSE](https://github.com/CultureBotAI/PathwayMech/blob/9584009d49579267233124f4a1057b9425a007d9/LICENSE) |
| ProteinTraitsMech | `8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f` | [ProteinTraitsMech LICENSE](https://github.com/CultureBotAI/proteintraitsmech/blob/8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f/LICENSE) |

Their project-authored scientific data are CC-BY-4.0; source-specific terms remain
applicable to third-party content. Chemical facts and relations come from the
[ChEBI team at EMBL-EBI](https://www.ebi.ac.uk/chebi/about), whose data are CC-BY-4.0.
Protein annotations and the thiamine keyword come from the
[UniProt Consortium](https://rest.uniprot.org/help/license), also CC-BY-4.0.
These terms were inspected on 2026-11-08 before reuse. Our derived records,
candidate accounting and selected factual projections use CC-BY-4.0; see
[LICENSE-DATA](../../LICENSE-DATA). Source prose was paraphrased; the few retained
short definitions are identified as excerpts. No upstream corpus is republished
wholesale. MetaCyc identifiers and ordering are attributed via the cited
PathwayMech records and ChEBI cross-references. Publication excerpts retain
their original rights.

## Evidence scope

`seed_sources.json` originally retained 232 selected source projections in the
2026-11-08 seed and now retains **719** projections with original source
byte SHA-256, source URL, licence and either exact commit/path or retrieval time.
For live databases, ChEBI `modified_on` and UniProt `entryAudit` preserve their
reported versions. A projection omits fields; its original-source digest does
not purport to be a digest of the projected JSON, a signature or proof of source
authenticity. JSON Pointer locators in records resolve against each projection's
`data` object. Pathway edge indices and UniProt comment indices retain their
original positions. Omitted narrative is not silently reconstructed.

The bounded pathway search covered all 282 YAMLs under `data/pathways` at the
cited commit; the untruncated GitHub tree SHA is recorded in the source index.
The initial seed projected its linked pathways. The expanded index retains the
sources for two links moved to research gaps. The Mo-MCD endpoint in PWY-6993
is a proposed family assignment, and PWY-7545 describes its heme d endpoint
at the chemical-class level. Copper's exact Cu(2+) occurrences were not
cofactor dependencies; the broader copper-cation SOD1 annotation was not treated
as identity. No exact cobalamin pathway endpoint was asserted. Several pathways
use a different conjugate form from the ingredient and seed: those links name
`target_chemical_id` and explicit `CONJUGATE_FORM_*` relations, backed by ChEBI
conjugate edges. CoM's native MetaCyc ID uses ChEBI's explicit cross-reference.

PTM requirement concepts are conceptual coverage, not organism measurements.
Three initial seed enzyme links are restricted to a named canonical exemplar in an actual
PTM enzyme-class record, corroborated by that protein's UniProt annotation:

| Seed | Exemplar | Evidence level retained |
| --- | --- | --- |
| FAD | P00363, E. coli K-12 fumarate reductase | UniProt cofactor note cites ECO:0000269 experimental evidence and PMIDs 10373108, 24374335, 26644464 |
| FMN | P38075, S. cerevisiae pyridoxine/pyridoxamine 5'-phosphate oxidase | Issuing-database cofactor annotation without explicit experimental evidence code |
| Thiamine diphosphate | P83779, C. albicans pyruvate decarboxylase | ECO:0000250 by similarity to P06169 |

These links do not assert that every EC-class member requires that cofactor.
The cobalt pathway context is alternative in vitro Ald2 reconstitution, the
manganese SOD2 annotation is by similarity, and nickel is scoped to the retained
AllA assay. The records preserve these limitations.

## Maintenance and checks

`just audit-seed` checks retained source identifiers, commits, locators, selected
pathway edges, conjugate relationships, named enzyme cofactors and complete
candidate accounting offline. It does not assess scientific truth or rerun a
complete upstream search. CI runs this check and corruption tests through
`just check`. The authored records are maintained directly with `just new-history`;
the TSV and source index are maintained provenance inputs, not hidden generated
owners. Replacing a source projection requires rechecking every affected claim
and preserving provenance. A future source release is a new curation task.

## Microbiology-domain expansion (2026-12-10)

A bounded microbiology-domain curation sweep (combining the three pinned corpora,
reviewed Swiss-Prot cofactor annotations, direct ChEBI `has role` hierarchies,
and a recursive ChEBI `is_a` inherited-role sweep to depth 2) added **101 new
cofactor entities** (expanding the corpus from 14 to **115 curated microbial
cofactors**):

- **Metal ions (11 added; 16 total):** `magnesium`, `iron-ii`, `iron-iii`,
  `potassium`, `calcium`, `sodium`, `copper-i`, `cobalt-iii`, `lanthanum`,
  `cerium`, and `cadmium` (explicitly scoped to alternative in vitro bacterial
  substitutions and marine diatom carbonic anhydrase context).
- **Iron-sulfur, heterometallic, vanadate, and nickel-pincer clusters (13 added):**
  `iron-sulfur-4fe-4s`, `iron-sulfur-2fe-2s`, `iron-sulfur-3fe-4s`,
  `iron-sulfur-8fe-7s`, `iron-sulfur-oxygen-4fe-2o-2s`,
  `nickel-iron-sulfur-nife4s4`, `nickel-iron-sulfur-nife4s5`,
  `copper-sulfur-4cu-s`, `iron-molybdenum-cofactor`, `iron-vanadium-cofactor`,
  `iron-iron-cofactor`, `nickel-pincer-nucleotide`, and `dihydrogenvanadate`.
- **Heme, siroheme, porphinoid, and chlorophyll/bacteriochlorophyll tetrapyrroles (23 added):**
  `ferroheme-b`, `ferriheme-b`, `ferroheme-c`, `siroheme`,
  `fe-coproporphyrin-iii`, `ferriheme-a`, `ferroheme-a`, `ferroheme-o`,
  `heme-d-cis-diol`, `heme-d-gamma-spirolactone`, `ferroheme-d1`,
  `coenzyme-f430`, `chlorophyll-a`, `chlorophyll-a-prime`, `chlorophyll-b`,
  `chlorophyll-c1`, `chlorophyll-c2`, `chlorophyll-d`, `chlorophyll-f`,
  `divinyl-chlorophyll-a`, `divinyl-chlorophyll-b`, `bacteriochlorophyll-a`,
  and `bacteriochlorophyll-b`.
- **Molybdopterin and tungstopterin cofactors (8 added):** `mo-bis-mgd`,
  `mo-molybdopterin`, `mo-molybdopterin-sulfurated`, `mo-mcd`, `mo-se-mcd`,
  `mo-mgd`, `w-bis-mgd`, and `bis-molybdopterin-tungsten`.
- **Specific corrinoid and cobalamin cofactors (6 added):** `adenosylcobalamin`,
  `methylcobalamin`, `factor-iii-cobamide`, `cob-iii-alamin`, `cob-ii-alamin`,
  and `cob-i-alamin`.
- **Organic coenzymes, flavins, nicotinamides, vitamin B6, pterins, thiols, F420,
  quinones, carotenoids, and modified-residue prosthetic groups (40 added):**
  `nadp`, `nadph`, `nadh`, `fadh2`, `fmnh2`, `riboflavin` (specifically scoped
  to bacterial enzymes binding unphosphorylated riboflavin directly, such as
  *Vibrio cholerae* NqrB), `fmn-l-threonine`, `prenyl-fmn`, `prenyl-fmnh2`,
  `6-hydroxy-fad`, `pyridoxamine-5-phosphate`, `r-lipoic-acid`,
  `pantetheine-4-phosphate`, `dipyrromethane-cofactor`,
  `s-adenosyl-l-methionine`, `tetrahydrofolate`,
  `5-10-methylenetetrahydrofolate`, `tetrahydrobiopterin`,
  `tetrahydromonapterin`, `pyrroloquinoline-quinone`, `pyrroloquinoline-quinol`,
  `ttq-cofactor`, `l-topaquinone`, `mio-cofactor`, `pyruvoyl-cofactor`
  (explicitly scoped to covalently bound autocatalytic pyruvoyl prosthetic
  groups, not free cytosolic pyruvate), `coenzyme-b`, `coenzyme-f420`,
  `fo-deazariboflavin`, `dmrl-cofactor`, `glutathione`, `mycothiol`,
  `bacillithiol`, `l-ascorbic-acid` (explicitly qualifying bacterial
  Fe(II)/2-oxoglutarate-dependent dioxygenase citations as in vitro assay
  reactivation rather than endogenous bacterial biosynthesis),
  `premycofactocin`, `menaquinone-7`, `phylloquinone`, `3-hydroxyechinenone`,
  `echinenone`, `beta-carotene`, and `zeaxanthin`.

### Bounded frontier scope and exclusion accounting

The microbiology search frontier combined five bounded sources at the same
pinned commits (`MIM 0529fc6b`, `PathwayMech 9584009d`, `PTM 8d08b33c`):

1. All 287 `proteintraitsmech` `cofactor_requirement/chebi/*.yaml` concepts and
   all 5,957 `enzymatic_activity/ec/*.yaml` records (13,493 unique UniProtKB
   `canonical_examples` cross-matched against reviewed Bacteria, Archaea, and
   Fungi Swiss-Prot cofactor annotations).
2. All 282 `PathwayMech` pathways (1,073 `has_cofactor` edges plus cofactor
   biosynthesis/regeneration `produces` and `consumes` edges).
3. All 162 current-role `MediaIngredientMech` candidates in
   `curation/mim_candidates.tsv`: 11 additional supplier/precursor links were
   verified (`Fe(NH4)2(SO4)2 x 7 H2O` -> `iron-ii`; `CuCl` -> `copper-i`;
   `L-ascorbic acid` and `Na-ascorbate` -> `l-ascorbic-acid`; `Vitamin K1` ->
   `phylloquinone`; `Na2MoO4`, two dihydrate entries, heptahydrate, and
   diammonium molybdate -> `mo-molybdopterin` as `PRECURSOR_SUPPLIED_BY` via
   `MetaCyc:PWY-6823`; and `Riboflavin` -> `riboflavin` in addition to its
   existing `PRECURSOR_SUPPLIED_BY` link on `fmn`), bringing total curated
   supplier links from 28 to 39 across 38 unique candidate paths (124 deferred).
4. ChEBI direct `has role` hierarchies for `CHEBI:23357` (cofactor),
   `CHEBI:23354` (coenzyme), `CHEBI:26348` (prosthetic group), and
   `CHEBI:24430` (group transfer coenzymes) plus a recursive `is_a` descendant
   sweep (depth <= 2) over role-bearing cofactor classes (227 descendants, 138
   initially uncovered). Exclusion policy across direct and inherited-role
   ChEBI entries:
   - **Non-cofactor redox-signaling alarmones:** `coenzyme F390-A`
     (`CHEBI:62784`) and `coenzyme F390-G` (`CHEBI:62786`) are methanogenic
     archaeal oxidative-stress signaling/storage derivatives of F420 with no
     documented catalytic enzymatic coenzyme role (0 Swiss-Prot, 0 PathwayMech,
     0 PTM EC hits) and are excluded.
   - **Biosynthetic intermediates and precursors:** precorrins (`precorrin-1`
     through `precorrin-8X`, `cobalt-precorrin-4` through `8`,
     `hydrogenobyrinic acid`, `adenosylcobyric acid`, `adenosylcobinamide GDP`),
     `chlorophyllide a/b`, `bacteriochlorophyllide a/c/d/e/f/g`,
     `7(1)-hydroxychlorophyll a`, `geranylgeranyl-chlorophyll a`,
     `12,18-didecarboxysirohaem`, `pyridoxine 5'-phosphate` (PNP), `L cluster`
     (`CHEBI:85715`, NifB-co precursor), and `8-amino-/8-formyl-/8-carboxy-FMN`
     (`CHEBI:140135`/`140156`/`140157`, roseoflavin antibiotic biosynthesis
     intermediates).
   - **Siderophores (44, `CHEBI:26672`), generic/Markush classes, transient
     radicals, damaged byproducts, and isolated/synthetic salts:** generic
     `NAD`/`NADP`/`NAD(P)H`/`heme a,b,o`/`Mo-molybdopterin`/`W-molybdopterin`/
     `FeS` parent classes, Markush R-group alkyl-homologue families
     `bacteriochlorophyll c` (`CHEBI:60197`, `is_r_group: true`, which forms
     protein-free self-aggregates in chlorosomes while CsmA His-25 coordinates
     BChl *a*) and `bacteriochlorophyll e` (`CHEBI:189438`), semiquinone/flavin radicals (`FADH(.)`, `FMNH(.)`, PQQ
     semiquinone), damaged `2-hydro-/6-hydro-NAD(P)`, `hemin` (`CHEBI:50385`),
     `hematin` (`CHEBI:36161`), `sulfitocobalamin`, `fodipir` (`CHEBI:749632`),
     `W(VI)O2(OH)-molybdopterin` (`CHEBI:71307`, mono-W-MPT; native microbial
     tungstoenzymes use `W-bis-MPT` `CHEBI:30402` or `W-bis-MGD` `CHEBI:61128`),
     `NiFe3S4 cluster` (`CHEBI:61258`, in vitro reconstituted/sub-motif; reported
     CODH structures include `[Ni-4Fe-4S]` `CHEBI:47739` and `[Ni-4Fe-5S]`
     `CHEBI:177874`),
     `ferriheme a3` (`CHEBI:83281`, ChEBI `H62` saturated-tail formula artifact),
     2-star unlinked cobamides (`CHEBI:157765`/`157767`; `CHEBI:157765` was
     subsequently promoted in the 2026-12-11 follow-up below after the
     Swiss-Prot `Binding_Site_Annotation` sweep uncovered `Q07340`/`Q07341`) and
     Mo-MAD (`CHEBI:231441`/`231442`), and `4-methylideneimidazole-5-one
     cofactor`
     (`CHEBI:50997`, free-core sibling of curated `mio-cofactor`
     `CHEBI:155971`).
   - **Plant exclusion (Viridiplantae/Embryophyta):** land-plant
     `phytochromobilin` (`CHEBI:26116`, `CHEBI:15619`, `CHEBI:146182`) is
     explicitly excluded from scope.
5. All 122 distinct ChEBI cofactors annotated across all reviewed Swiss-Prot
   proteins across all domains of life (85 covered by the 118 curated records
   after the eukaryotic model-organism expansion below).

The remaining **37** uncovered Swiss-Prot cofactors across all domains of life
partition cleanly into seven exact, disjoint categories
(`14 + 7 + 2 + 3 + 1 + 1 + 9 = 37`):

- **Generic unspecified parent classes (14):** `CHEBI:60240` (divalent metal
  cation), `CHEBI:30413` (heme), `CHEBI:24875` (iron cation), `CHEBI:23378`
  (copper cation), `CHEBI:30408` (iron-sulfur cluster), `CHEBI:25516` (nickel
  cation), `CHEBI:25213` (metal cation), `CHEBI:60242` (monovalent inorganic
  cation), `CHEBI:33913` (corrinoid), `CHEBI:60400` (nickel-iron-sulfur
  cluster), `CHEBI:60531` (flavin(1-)), `CHEBI:38201` (bacteriochlorophyll),
  `CHEBI:35172` (vanadium cation), and `CHEBI:16374` (menaquinone).
- **Nonmetal anions, ammonium, and general nucleotide/allosteric effectors outside
  the schema categories (7):** `CHEBI:28938` (ammonium), `CHEBI:17996`
  (chloride), `CHEBI:30616` (ATP(4-)), `CHEBI:17544` (hydrogencarbonate),
  `CHEBI:43474` (hydrogenphosphate), `CHEBI:456215` (AMP(2-)), and `CHEBI:16189`
  (sulfate).
- **Synthetic assay quinone analogs (2):** `CHEBI:72953` (decylplastoquinone)
  and `CHEBI:52020` (6-decylubiquinone).
- **Experimental metal substitutes (3):** `CHEBI:35104` (`Sr(2+)`),
  `CHEBI:49807` (`Pb(2+)`), and `CHEBI:37136` (`Ba(2+)`). The screen
  did not establish native requirements for these metals. The strontium
  experiments include biosynthetic substitution in living cells, as detailed below.
- **Upstream ChEBI role-gap metazoan cofactor (1):** `CHEBI:20489` (LTQ,
  `5'-(N(6)-L-lysine)-L-tyrosylquinone residue`, 26 Swiss-Prot metazoan lysyl
  oxidases; lacks `CHEBI:23357`/`23354`/`26348` roles in ChEBI and is blocked
  by the `seed_audit.py` role gate).
- **Upstream ChEBI ID sibling covered via cofactor-role entry (1):**
  `CHEBI:20251` (tryptophan tryptophylquinone residue, lacking a ChEBI cofactor
  role; covered by `CofactorMech:ttq-cofactor` `CHEBI:134061` with explicit ID
  split disclosure).
- **Upstream ChEBI role-gap microbial candidates (9):** entries currently
  lacking `CHEBI:23357`/`23354`/`26348` roles required by
  `cofactormech.seed_audit` (`binuclear copper ion` `CHEBI:47357`, `cysteine
  tryptophylquinone residue` `CHEBI:20252`, `ubiquinones` `CHEBI:16389`,
  `bacteriopheophytin` `CHEBI:60411`, `Nd(3+)` `CHEBI:229785`, `Pr(3+)`
  `CHEBI:229784`, `Sm(3+)` `CHEBI:49890`, `Eu(3+)` `CHEBI:49591`, and `Mn(3+)`
  `CHEBI:29041`). Additional literature microbial cofactors currently blocked by
  the same upstream ChEBI role gap include `5,6,7,8-tetrahydromethanopterin`
  (`CHEBI:17321`), `methanofuran` (`CHEBI:17448`), `methanophenazine`
  (`CHEBI:29118`), `trypanothione` (`CHEBI:17842`), `phycocyanobilin`
  (`CHEBI:48863`), and `(6R)-5,10-methenyltetrahydrofolic acid` (MTHF,
  `CHEBI:15638`, photolyase/cryptochrome antenna cofactor).

## Eukaryotic model-organism expansion excluding plants (2026-12-10)

A follow-up sweep extending scope to **eukaryotic model organisms excluding
plants** (Metazoa including *Homo sapiens*, *Mus musculus*, *Rattus norvegicus*,
*Danio rerio*, *Drosophila melanogaster*, *Caenorhabditis elegans*, *Xenopus
tropicalis*, *Gallus gallus*, *Bos taurus*; Fungi including *Saccharomyces
cerevisiae*, *Schizosaccharomyces pombe*, *Neurospora crassa*, *Aspergillus
nidulans*; Amoebozoa including *Dictyostelium discoideum*; and non-plant
protists, strictly excluding Viridiplantae/Embryophyta) combined four exhaustive
discovery checks:

1. **UniProt Swiss-Prot Eukaryota excluding Viridiplantae (`taxon:2759`,
   `NOT taxon:33090`) `COFACTOR` and `Binding_Site_Annotation` sweeps:** 59
   distinct Swiss-Prot `COFACTOR` ChEBI entities were identified; **45** are now
   covered by the 118 curated records, and the remaining **14** consist strictly
   of 9 generic parent classes (`CHEBI:30413`, `23378`, `60240`, `24875`,
   `60242`, `25213`, `30408`, `25516`, `60531`), 4 nonmetal anions/nucleotides/
   ammonium (`CHEBI:17996` chloride, `CHEBI:30616` ATP(4-), `CHEBI:28938`
   ammonium, `CHEBI:17544` hydrogencarbonate), and 1 upstream ChEBI role-gap
   entry (`CHEBI:20489` LTQ).
2. **UniProt Swiss-Prot Eukaryota excluding Viridiplantae polypeptide-derived
   and covalently attached cofactor `MOD_RES`/`CROSSLNK` sweep:** confirmed that
   active polypeptide-derived cofactors with ChEBI roles are already covered
   (`l-topaquinone`, `mio-cofactor`, and `pyruvoyl-cofactor`), as are covalently
   attached small-molecule prosthetic groups (`biotin`,
   `r-lipoic-acid`/`r-dihydrolipoamide`, and core `fad`/`fmn`), while
   `3-oxoalanine` / formylglycine (`CHEBI:37012`, 56 sulfatases) and `lysine
   tyrosylquinone` / LTQ (`CHEBI:20489`, 26 lysyl oxidases) are blocked by
   upstream ChEBI role gaps. `Cysteinyl-selenocysteine (Cys-Sec)` involves the
   cotranslationally incorporated 21st proteinogenic amino acid
   `L-selenocysteine` (`CHEBI:16633`, which carries no ChEBI cofactor role) and
   is out of scope.
3. **Full-depth ChEBI cofactor-role transitive closure:** traversed all 6 ChEBI
   cofactor sub-roles (`CHEBI:23357`, `23354`, `24430`, `26348`, `26671`,
   `26672`) and their `is_a` descendant hierarchy to termination (depth 4,
   `next_frontier=0`, with no `>100`-child branches skipped; 632 total entities);
   after excluding already-covered entries (and conjugates) and siderophores
   (`CHEBI:26672`), all **373** remaining uncovered entities were inspected
   (254 concrete 3-star, 37 2-star, 6 Markush R-group, and 76 generic
   [no-formula or unspecified-charge] classes).
4. **80-compound classic eukaryotic cofactor check** across Metazoa, Fungi,
   Amoebozoa, and non-plant protists.

### Additions and eukaryotic enrichments

- **3 new cofactor records added (`115 -> 118`):**
  - `myo-inositol-hexakisphosphate` (`CHEBI:17401`, fully deprotonated 12-
    conjugate base `CHEBI:58130` used by UniProt/Rhea, `PROSTHETIC_GROUP`):
    the human ADAR2 structure (`P78563`) resolved buried IP6, and activity
    experiments showed an IP6 requirement for yeast TAD1 (`P53065`).
    The fly ADAT1 assignment (`Q9V3R6` in PTM `EC:3.5.4.34`) is by similarity.
    PTM also has the conceptual traits `COFACTOR_REQ_CHEBI_17401` and
    `COFACTOR_REQ_CHEBI_58130`. [Primary study](https://pubmed.ncbi.nlm.nih.gov/16141067/)
  - `tetrahydrodictyopterin` (`CHEBI:52447`, `D-threo-tetrahydrobiopterin` /
    `DH4`, `COENZYME`, specifying the `(1'R,2'R)` `D-threo` side chain with C6
    unspecified in ChEBI): the purified *Dictyostelium discoideum*
    phenylalanine-4-hydroxylase (`Q54XS1`) uses DH4 in vitro. Studies of
    *D. discoideum* Ax2 suggest that BH4 is the preferred cofactor in vivo
    and that DH4 serves mainly as an antioxidant. PTM defines the requirement
    concept `COFACTOR_REQ_CHEBI_52447`.
    [Purified enzyme](https://pubmed.ncbi.nlm.nih.gov/18835579/),
    [Ax2 study](https://pubmed.ncbi.nlm.nih.gov/21871890/).
  - `r-dihydrolipoamide` (`CHEBI:43711`, `PROSTHETIC_GROUP`): free primary-amide
    ChEBI cofactor-role anchor. In the enzyme complexes the lipoyl group
    remains attached to lysine. The reduced (`CHEBI:83100`) and oxidized
    (`CHEBI:83099`) lysyl residues constitute the physiological redox pair
    identified in the human mitochondrial DLD (`P09622`) reaction. The yeast
    PDH E2 (`P12695`) reaction also involves the reduced lysyl residue. The
    separate `r-lipoic-acid` record (`CHEBI:30314`) denotes a free carboxylic acid.
- **5 existing non-seed records enriched with verified eukaryotic model-organism
  evidence (14 initial seed records untouched):**
  - `6-hydroxy-fad` (`CHEBI:40260`): added PTM `EC:1.6.5.-` via *Homo sapiens*
    AIFM2/FSP1 (`Q9BRQ8`, `CHEBI:60470`, experimental `ECO:0000269` PMIDs
    `15958387`, `37739993`, `38414669`, `39160155`), upgrading from similarity-only
    fungal evidence and closing its PTM enzyme-exemplar research gap.
  - `l-ascorbic-acid` (`CHEBI:29073`): added physiological metazoan PTM
    `EC:1.14.11.4` via *Homo sapiens* PLOD1 (`Q02809`, `CHEBI:38290`,
    experimental `ECO:0000269` `PMID:8621606`) alongside the bacterial in vitro
    assay exemplar.
  - `tetrahydrobiopterin` (`CHEBI:59560`): added PTM `EC:1.14.13.39` via *Homo
    sapiens* NOS1 (`P29475`, experimental `ECO:0000269` `PMID:25286850`).
  - `mo-molybdopterin` (`CHEBI:71306`): added PTM `EC:1.8.3.1` via *Gallus
    gallus* sulfite oxidase (`P07850`, `CHEBI:71302`, experimental `ECO:0000269`
    `PMID:9428520`).
  - `mio-cofactor` (`CHEBI:155971`): added metazoan *Homo sapiens* HAL
    (`P42357`, `/comments/5` `PTM`, `ECO:0000250`) evidence for autocatalytic
    Ala-Ser-Gly MIO formation.

### Eukaryotic exclusion and upstream ChEBI role-gap accounting

- **Explicit non-cofactor, precursor, and misclassified exclusions from the
  full-depth 632-entity ChEBI closure:**
  - *Antioxidants, oxidized byproducts, substrates, and metabolic intermediates:*
    `dehydro-D-arabinono-1,4-lactone` / D-erythroascorbic acid (`CHEBI:17803`,
    fungal cellular antioxidant and peroxidase/oxidase substrate with 0 UniProt
    `COFACTOR`/`Binding_Site` hits and no verified physiological enzyme cofactor
    role), `L-dehydroascorbic acid` (`CHEBI:27956`, oxidized reaction byproduct
    of L-ascorbate), `riboflavin cyclic 4',5'-phosphate` / cFMN (`CHEBI:15045`,
    TKFC FAD-metabolism product, 0 UniProt `COFACTOR` hits), `acetyl-CoA`
    (`CHEBI:15351`, acyl-donor metabolite), `S-adenosyl-L-homocysteine`
    (`CHEBI:16680`, demethylated SAM byproduct/inhibitor), damaged hydrated
    `(S)/(R)-NAD(P)HX` (`CHEBI:44236`/`134125`/`64084`/`64085`), `N5-sulfo-FADH2`
    (`CHEBI:45686`, transient APS-reductase covalent intermediate),
    `(glutathione)4[2Fe(III)-2S]` (`CHEBI:167627`, 2-star mitochondrial
    Atm1/ABCB7 Fe-S export cargo), and `[3Fe-3S](0)` (`CHEBI:747783`, 2-star
    MiaB turnover intermediate).
  - *Vitamer precursors and coordination/stereochemical duplicates:*
    `aquacob(III)alamin` (`CHEBI:15852`) and `hydroxocobalamin` (`CHEBI:27786`,
    vitamin B12 vitamer precursors/resting-state forms with 0 UniProt `COFACTOR`
    hits), `L-cysteinyl sulfurated eukaryotic molybdenum cofactor(2-)`
    (`CHEBI:60103`, protein-Cys-coordinated active-site view of `mo-molybdopterin`
    `CHEBI:71306` in sulfite oxidase carrying an upstream ChEBI mislabeling as
    "sulfurated" despite its dioxo `Mo(=O)2(S-Cys)` structure and 0 UniProt/PTM/
    PathwayMech usage), `D-pantetheine 4'-phosphate` (`CHEBI:4222`,
    stereochemically defined D/(R)-enantiomer subclass (`is_a` child) of curated
    `pantetheine-4-phosphate` `CHEBI:16858`), `Co-methyl-Co-5-
    hydroxybenzimidazolylcob(III)amide` (`CHEBI:16379`, transient methylated
    turnover state of archaeal `factor-iii-cobamide` `CHEBI:17679`, 0 UniProt
    `COFACTOR` hits), `trans-heme d` epimers (`CHEBI:62808`/`62812`, non-natural
    epimers vs curated *cis*-heme *d*), `iron methylchlorin` (`CHEBI:62806`,
    synthetic reconstituted model), and defined-tail F420 oligomers
    (`CHEBI:16848`/`59536`/`59537`/`63314`, covered by `coenzyme-f420`
    `CHEBI:133980`).
  - *Divalent metal substitutes:* the screened annotations include `Sr(2+)`
    (`CHEBI:35104`, 2 bacterial/archaeal partial in vitro replacements),
    `Ba(2+)` (`CHEBI:37136`, 1 *E. coli* MobA in vitro replacement), and
    `Pb(2+)` (`CHEBI:49807`, 1 *Shigella* in vitro activation assay).
    In a separate experiment, living *Thermosynechococcus elongatus* cells
    incorporated strontium into functional photosystem II in place of calcium.
    A natural strontium requirement remains unestablished in this screen.
    [Boussac et al.](https://pubmed.ncbi.nlm.nih.gov/14990562/)
  - *Plant exclusion:* `phytochromobilin` (`CHEBI:26116`/`15619`/`146182`).
- **Major eukaryotic model-organism cofactors blocked by upstream ChEBI role
  gaps (each verified to lack `CHEBI:23357`, `CHEBI:23354`, and `CHEBI:26348`
  in ChEBI `roles_classification`, so they cannot pass `seed_audit.py` until
  upstream ChEBI assigns a cofactor role or adds the entity):**
  - `CHEBI:20489` / `CHEBI:73669` (`5'-(N(6)-L-lysine)-L-tyrosylquinone`, LTQ —
    26 Swiss-Prot metazoan lysyl oxidases `LOX`/`LOXL1`-`4`)
  - `CHEBI:37012` (`L-3-oxoalanine` / formylglycine FGly — 56 Swiss-Prot
    eukaryotic sulfatases)
  - `CHEBI:46245` (`coenzyme Q10`), `CHEBI:18160` (`ubiquinone-9`),
    `CHEBI:52971` (`ubiquinone-6`), `CHEBI:64183` (`ubiquinol-10`), and
    `CHEBI:140751` (`rhodoquinone-9`, *C. elegans*)
  - `CHEBI:28433` (`phyllohydroquinone` / `KH2`), `CHEBI:78277`
    (`menaquinone-4`), and `CHEBI:193091` (`menaquinol-4`, metazoan vitamin K
    cycle / GGCX)
  - `CHEBI:16066` (`11-cis-retinal`), `CHEBI:17898` (`all-trans-retinal`), and
    `CHEBI:15035` (`retinal`, metazoan opsins)
  - `CHEBI:17980`/`58339` (`PAPS`), `CHEBI:15637`/`195364` (`10-formyl-THF`),
    `CHEBI:15641`/`136009` (`5-methyl-THF`), `CHEBI:15640`/`63606`
    (`5-formyl-THF`), `CHEBI:168563` (`5-formimino-THF`), and `CHEBI:15633`
    (`dihydrofolic acid`)
  - `CHEBI:4828` (`ergothioneine`), `CHEBI:83318` (`ovothiol A`),
    `CHEBI:17842`/`58290` (`trypanothione`, kinetoplastids), `CHEBI:16613`
    (`glutathionylspermidine`), and `CHEBI:17033` (`biliverdin`)
  - **Substituent-group / residue ChEBI ID siblings already covered via
    cofactor-role anchors:** `CHEBI:45360` (`pyruvoyl group`, lacking a ChEBI
    cofactor role; covered via `CofactorMech:pyruvoyl-cofactor` `CHEBI:15361`)
    and `CHEBI:83100` (`N(6)-[(R)-dihydrolipoyl]-L-lysine residue`, lacking a
    ChEBI cofactor role; covered via `CofactorMech:r-dihydrolipoamide`
    `CHEBI:43711`).
  - **8-formyl-FAD** (experimentally observed in human ETF and *Aspergillus*
    formate oxidase): no ChEBI entity currently exists.

## Microbiology-domain follow-up expansion (2026-12-11)

The December 11 search used live ChEBI and reviewed UniProtKB data. The three
sibling corpora were checked at their pinned Git revisions.

1. The ChEBI search followed the cofactor role and its descendants
   (`CHEBI:23357`, `23354`, `24430`, `26348`, `26671`, `26672`). It collected
   chemicals with those roles, excluded siderophore-only seeds, and followed
   chemical `is_a` descendants through depth 7, after which no new descendants
   were found. Of 624
   entities, 164 were already covered directly or through a conjugate. Another
   56 failed the role filter. The remainder comprised 310 concrete entities in
   296 conjugate clusters, 17 Markush/R-group entries and 77 generic classes.
   A separate check of 686 neighbors through selected relations (including
   conjugacy, tautomerism and functional parentage) found 45 with a qualifying
   role, all directly conjugate to a starting entity.
2. The Swiss-Prot queries covered Bacteria, Archaea and Eukaryota outside
   Viridiplantae and Metazoa. Grouping by ligand yielded **121 distinct ChEBI
   identifiers** in structured cofactor annotations and **781** in binding-site
   annotations. A keyword filter on modified-residue and cross-link annotations
   yielded **135 distinct comment texts**. These counts describe the selected
   fields and filters in that query run.
3. The cross-corpus checks covered 287 ProteinTraitsMech cofactor concept paths
   (`8d08b33c`), 282 PathwayMech pathways (`9584009d`) and 162 MIM candidates
   (`0529fc6b`). The literature checklist supplied 144 additional search terms.

### Follow-up additions (`118 -> 122`)

- **`factor-iiim-cobamide` (`CHEBI:157765`, 2-star, `PROSTHETIC_GROUP`):**
  `5-methoxybenzimidazolylcob(I)amide (Factor IIIm)`, promoted from the earlier
  2026-12-10 unlinked 2-star exclusion after the Swiss-Prot
  `Binding_Site_Annotation` sweep uncovered *Neomoorella thermoacetica* CoFeSP
  (Q07340 Thr-340, curator inference `ECO:0000305`, and Q07341 Pro-188,
  experimental `ECO:0000269`). UniProt uses the named ChEBI Co(I) entry.
  Its drawn methoxy position differs from the native C5 isomer. Productive
  methyl transfer alternates between Co(I) and methyl-Co(III). Inactive
  Co(II) can re-enter the cycle after reduction. Cobalamin was equally
  efficient in reconstituted CoFeSP in vitro. Crystallographic models of
  native CoFeSP with recombinant MeTr use cobalamin because the disordered
  ring substituents could not be resolved. [Regioisomer study](https://pubmed.ncbi.nlm.nih.gov/32503839/),
  [spectroscopy](https://pubmed.ncbi.nlm.nih.gov/2821001/),
  [reconstitution](https://pubmed.ncbi.nlm.nih.gov/8449924/) and
  [structure and mechanism](https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/).
- **`divinyl-chlorophyll-a-prime` (`CHEBI:189420`, 2-star, `PROSTHETIC_GROUP`):**
  `divinyl chlorophyll a'`, the C13(2)-epimer of curated `divinyl-chlorophyll-a`
  (`CHEBI:73113`) and 8-vinyl analog of curated `chlorophyll-a-prime`
  (`CHEBI:189419`), discovered at depth 4 via Swiss-Prot `Binding_Site_Annotation`
  (`Prochlorococcus marinus` PsaA `Q9L4N4`, explicitly scoped as rule-based
  HAMAP `ECO:0000255` and similarity `ECO:0000250`) and HPLC detection across
  four *Prochlorococcus* strains (`PMID:27334004`).
- **`geranylgeranyl-bacteriochlorophyll-a` (`CHEBI:91131`, 3-star,
  `PROSTHETIC_GROUP`):** `geranylgeranyl bacteriochlorophyllide a` (BChl
  *a*_GG / BChl *a*_G), the mature native photosynthetic prosthetic group of
  wild-type *Rhodospirillum rubrum* due to its natural `bchP` variant
  (`PMID:11872709`), established by normal-phase HPLC (`PMID:24301602`) and
  resolved at 2.76 Å by cryo-EM in the native LH1–RC core complex
  (`PMID:34323477`), with the heterologous `bchP` phytyl-substitution caveat
  (`PMID:12719425`).
- **`adenosylpseudocobalamin` (`CHEBI:48573`, 3-star, `COENZYME`):**
  `adenosylpseudocoenzyme B12` (7-adeninylcobamide
  coenzyme), uncovered at depth 5 in ChEBI and backed by coenzyme reaction and
  radical-pair EPR studies with *Lactobacillus leichmannii* ribonucleotide
  reductase (`PMID:221006`), NMR proof of native 7-adeninylcobamide scaffolds
  in *Clostridium cochlearium* (`PMID:10940017`) and *Lactobacillus reuteri*
  CRL1098 (`PMID:17888910`), ortholog-specific MCM selectivity
  (`PMID:31551329`), *Rhodobacter sphaeroides* CbiZ remodeling
  (`PMID:19889098`), and cyanobacterial vs microalgal bioavailability contrasts
  (`PMID:27040778`).

### Follow-up exclusions and expanded upstream ChEBI role-gap accounting

- **Explicitly excluded microbiology candidates from the depth-7 sweep:**
  - **Mo–MAD.** ChEBI reports the same formula, C20H22MoN10O15P2S2, and
    charge, −4, for both complete molybdopterin adenosine dinucleotide
    complexes. The hydroxo-labeled entry encodes an unprotonated oxygen in
    its SMILES. Both entries cite a trapped *Arabidopsis* Cnx1E biosynthetic
    intermediate. The search found no corresponding microbial holoenzyme
    requirement. [Trioxo complex](https://www.ebi.ac.uk/chebi/CHEBI:231441),
    [hydroxo-labeled complex](https://www.ebi.ac.uk/chebi/CHEBI:231442) and
    [Cnx1E study](https://pubmed.ncbi.nlm.nih.gov/34183818/).
  - **(6R)-L-threo-tetrahydrobiopterin (`CHEBI:64241`).** The major pterin
    in *Tetrahymena pyriformis* strain W, originally assigned as ciliapterin,
    was reassigned to D-monapterin. In *Chlorobaculum tepidum* the L-threo
    compound is the pterin moiety of tetrahydrotepidopterin, the predominant
    cellular form of the glycoside. These
    observations leave the enzyme cofactor role of the free L-threo compound
    unresolved. [Strain W reassignment](https://pubmed.ncbi.nlm.nih.gov/1782220/)
    and [glycoside identification](https://pubmed.ncbi.nlm.nih.gov/9468332/).
  - **(R)-S-adenosyl-L-methionine zwitterion (`CHEBI:142093`).** This
    diastereomer forms through spontaneous inversion of ordinary SAM.
    *Saccharomyces cerevisiae* Mht1 and Sam4 use it as a methyl donor to
    homocysteine during metabolite salvage. A bacterial hydrolase provides
    another clearance route. The follow-up left this stereospecific salvage
    activity outside the four additions. [Yeast methyl transfer](https://pubmed.ncbi.nlm.nih.gov/17264075/),
    [cellular clearance](https://pubmed.ncbi.nlm.nih.gov/20421295/) and
    [hydrolase A4X4S2](https://www.uniprot.org/uniprotkb/A4X4S2/entry).
  - Transient methylated cobamide turnover states (`CHEBI:157767` for Factor
    IIIm; `CHEBI:16379` for Factor III), analytical cyano extraction derivative
    `cyanopseudocoenzyme B12` (`CHEBI:48568`), biosynthetic/mutant intermediates
    `8-formyl-FMN` (`CHEBI:140156`), `sirohydrochlorin` (`CHEBI:18023`),
    `geranylgeranyl-chlorophyll a` (`CHEBI:64668`), `7(1)-hydroxychlorophyll a`
    (`CHEBI:76032`), and `zinc protoporphyrin` (`CHEBI:28783`).
- **Candidates missing a required ChEBI role.** The ChEBI entries below
  lacked the roles accepted by the seed audit at the time of the survey.
  Admission also requires evidence for the specific chemical form.
  `2'-(5''-phosphoribosyl)-3'-dephospho-CoA` (`CHEBI:65332`, citrate lyase
  prosthetic group), `1,5-dihydrocoenzyme F420` (`CHEBI:15823` and its
  tetraanion `CHEBI:57530`), the variable-chain reduced F420 polyanion
  (`CHEBI:139511`),
  `CaMn4O5` PSII oxygen-evolving complex (`CHEBI:189552`),
  `5,6,7,8-tetrahydrosarcinapterin` (`CHEBI:59345`/`59924`),
  `dihydromethanophenazine` (`CHEBI:50375`), `ubiquinone-8` (`CHEBI:61683`),
  `menaquinone-8` (`CHEBI:44027`), `plastoquinone-9` (`CHEBI:28377`),
  `caldariellaquinone` (`CHEBI:73387`), `2-demethylmenaquinone-8`
  (`CHEBI:48455`), `bacteriopheophytin a` (`CHEBI:41213`), `pheophytin a`
  (`CHEBI:44898`), `Zn-bacteriochlorophyll a` (`CHEBI:29709`),
  (3Z)-phycoerythrobilin (`CHEBI:15618`), salinixanthin (`CHEBI:219950`)
  and the FMN-L-serine(2−) residue (`CHEBI:156050`).
- **Free amide and protein-bound group.** (R)-lipoamide (`CHEBI:83094`) is a
  free primary amide. The physiological oxidized group on *E. coli* E2 is
  an (R)-lipoyl-lysine residue (`CHEBI:83099`). Its role in pyruvate
  dehydrogenase leaves the free amide's cofactor activity unresolved.
  [Free amide](https://www.ebi.ac.uk/chebi/CHEBI:83094) and
  [E2 lipoyl domains](https://pubmed.ncbi.nlm.nih.gov/2121129/).
- The survey could not resolve a ChEBI entry for the FeGP
  iron-guanylylpyridinol cofactor of [Fe]-hydrogenase.

The 663 corpus and database projections preserve upstream attribution, including
`organism.lineage` in the UniProt projections. The repository retains 33
publication entries (17 primary studies and 1 MEDLINE-indexed review
`PMID:9479449` from the PR 24 review, plus 14 primary studies and 1 review
`PMID:27334004` from the 2026-12-11 microbiology follow-up). Each records its
retrieval URL, payload digest, rights information and a locator for the
curator's account of the observation. The cited publications retain their
original rights.
