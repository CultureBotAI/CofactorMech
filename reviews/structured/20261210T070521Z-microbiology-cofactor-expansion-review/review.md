# Independent adversarial scientific and provenance review of the 101-record microbiology-domain cofactor expansion

- Review: 20261210T070521Z-microbiology-cofactor-expansion-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T05:50:00Z
- Finished UTC: 2026-12-10T07:05:21Z
- Reviewer: Antigravity independent read-only adversarial review subagents (Rounds 1-3) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 101 newly curated microbiology-domain cofactor entities (expanding the corpus from 14 to 115 records while preserving all 14 original seed records and 15 sidecars byte-identically) and all 11 newly promoted MIM candidate dispositions have verified, bounded evidence support. Zero unresolved Blocker, Major, or Minor findings remain at commit c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2 after resolving all 15 Round-1 and 4 Round-2 adversarial findings plus adding the M1 seed_audit.py regression control and fresh-process mutation check. This review does not authorize a merge, assert exhaustive coverage beyond the bounded 5-source frontier, or promote provisional MIM status.

## Scope And Provenance

All 101 newly curated microbiology-domain CofactorRecord files plus all 11 newly promoted/updated curation/mim_candidates.tsv candidate rows (112 targets), audited alongside the complete 115-record corpus, 146 append-only history sidecars, 633 seed_sources.json projections, data/provenance/README.md, and seed_audit.py regression control.

Selection: Every CofactorRecord added and every curation/mim_candidates.tsv row promoted or updated in the 2026-12-10 microbiology expansion batch at exact commit c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; no sampling.
Coverage: full; 112 reviewed / 112 in the declared population.
Source: git_commit at Git base c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:3-hydroxyechinenone | data/cofactors/3-hydroxyechinenone.yaml | maintained | 3'-hydroxyechinenone (CHEBI:80214) |
| CofactorMech:5-10-methylenetetrahydrofolate | data/cofactors/5-10-methylenetetrahydrofolate.yaml | maintained | (6R)-5,10-methylenetetrahydrofolic acid (CHEBI:1989) |
| CofactorMech:6-hydroxy-fad | data/cofactors/6-hydroxy-fad.yaml | maintained | 6-hydroxy-FAD (CHEBI:40260) |
| CofactorMech:adenosylcobalamin | data/cofactors/adenosylcobalamin.yaml | maintained | adenosylcobalamin (cobamamide) (CHEBI:18408) |
| CofactorMech:bacillithiol | data/cofactors/bacillithiol.yaml | maintained | bacillithiol (CHEBI:61338) |
| CofactorMech:bacteriochlorophyll-a | data/cofactors/bacteriochlorophyll-a.yaml | maintained | bacteriochlorophyll a (CHEBI:30033) |
| CofactorMech:bacteriochlorophyll-b | data/cofactors/bacteriochlorophyll-b.yaml | maintained | (7R,8Z)-bacteriochlorophyll b (CHEBI:30034) |
| CofactorMech:beta-carotene | data/cofactors/beta-carotene.yaml | maintained | beta-carotene (CHEBI:17579) |
| CofactorMech:bis-molybdopterin-tungsten | data/cofactors/bis-molybdopterin-tungsten.yaml | maintained | bis(molybdopterin)tungsten cofactor (CHEBI:30402) |
| CofactorMech:cadmium | data/cofactors/cadmium.yaml | maintained | cadmium(2+) (CHEBI:48775) |
| CofactorMech:calcium | data/cofactors/calcium.yaml | maintained | calcium(2+) (CHEBI:29108) |
| CofactorMech:cerium | data/cofactors/cerium.yaml | maintained | cerium(3+) (CHEBI:48782) |
| CofactorMech:chlorophyll-a-prime | data/cofactors/chlorophyll-a-prime.yaml | maintained | chlorophyll a' (CHEBI:189419) |
| CofactorMech:chlorophyll-a | data/cofactors/chlorophyll-a.yaml | maintained | chlorophyll a (CHEBI:18230) |
| CofactorMech:chlorophyll-b | data/cofactors/chlorophyll-b.yaml | maintained | chlorophyll b (CHEBI:27888) |
| CofactorMech:chlorophyll-c1 | data/cofactors/chlorophyll-c1.yaml | maintained | chlorophyll c1 (CHEBI:38202) |
| CofactorMech:chlorophyll-c2 | data/cofactors/chlorophyll-c2.yaml | maintained | chlorophyll c2 (CHEBI:38203) |
| CofactorMech:chlorophyll-d | data/cofactors/chlorophyll-d.yaml | maintained | chlorophyll d (CHEBI:38199) |
| CofactorMech:chlorophyll-f | data/cofactors/chlorophyll-f.yaml | maintained | chlorophyll f (CHEBI:61290) |
| CofactorMech:cob-i-alamin | data/cofactors/cob-i-alamin.yaml | maintained | cob(I)alamin (CHEBI:15982) |
| CofactorMech:cob-ii-alamin | data/cofactors/cob-ii-alamin.yaml | maintained | cob(II)alamin (CHEBI:16304) |
| CofactorMech:cob-iii-alamin | data/cofactors/cob-iii-alamin.yaml | maintained | cob(III)alamin (CHEBI:28911) |
| CofactorMech:cobalt-iii | data/cofactors/cobalt-iii.yaml | maintained | cobalt(3+) (CHEBI:49415) |
| CofactorMech:coenzyme-b | data/cofactors/coenzyme-b.yaml | maintained | coenzyme B (CHEBI:28890) |
| CofactorMech:coenzyme-f420 | data/cofactors/coenzyme-f420.yaml | maintained | coenzyme F420 (CHEBI:133980) |
| CofactorMech:coenzyme-f430 | data/cofactors/coenzyme-f430.yaml | maintained | coenzyme F430 (CHEBI:28265) |
| CofactorMech:copper-i | data/cofactors/copper-i.yaml | maintained | copper(1+) (CHEBI:49552) |
| CofactorMech:copper-sulfur-4cu-s | data/cofactors/copper-sulfur-4cu-s.yaml | maintained | [4Cu-S] CuZ cluster (CHEBI:33730) |
| CofactorMech:dihydrogenvanadate | data/cofactors/dihydrogenvanadate.yaml | maintained | dihydrogenvanadate (CHEBI:35169) |
| CofactorMech:dipyrromethane-cofactor | data/cofactors/dipyrromethane-cofactor.yaml | maintained | dipyrromethane cofactor (CHEBI:42121) |
| CofactorMech:divinyl-chlorophyll-a | data/cofactors/divinyl-chlorophyll-a.yaml | maintained | divinyl chlorophyll a (CHEBI:73113) |
| CofactorMech:divinyl-chlorophyll-b | data/cofactors/divinyl-chlorophyll-b.yaml | maintained | divinyl chlorophyll b (CHEBI:73115) |
| CofactorMech:dmrl-cofactor | data/cofactors/dmrl-cofactor.yaml | maintained | 6,7-dimethyl-8-(1-D-ribityl)lumazine (DMRL) (CHEBI:17601) |
| CofactorMech:echinenone | data/cofactors/echinenone.yaml | maintained | echinenone (CHEBI:4746) |
| CofactorMech:factor-iii-cobamide | data/cofactors/factor-iii-cobamide.yaml | maintained | 5-hydroxybenzimidazolylcob(I)amide (Factor III) (CHEBI:17679) |
| CofactorMech:fadh2 | data/cofactors/fadh2.yaml | maintained | FADH2 (CHEBI:17877) |
| CofactorMech:fe-coproporphyrin-iii | data/cofactors/fe-coproporphyrin-iii.yaml | maintained | Fe-coproporphyrin III (CHEBI:60454) |
| CofactorMech:ferriheme-a | data/cofactors/ferriheme-a.yaml | maintained | ferriheme a (CHEBI:36183) |
| CofactorMech:ferriheme-b | data/cofactors/ferriheme-b.yaml | maintained | ferriheme b (CHEBI:36144) |
| CofactorMech:ferroheme-a | data/cofactors/ferroheme-a.yaml | maintained | ferroheme a (CHEBI:36163) |
| CofactorMech:ferroheme-b | data/cofactors/ferroheme-b.yaml | maintained | ferroheme b (CHEBI:17627) |
| CofactorMech:ferroheme-c | data/cofactors/ferroheme-c.yaml | maintained | ferroheme c (CHEBI:60562) |
| CofactorMech:ferroheme-d1 | data/cofactors/ferroheme-d1.yaml | maintained | ferroheme d1 (CHEBI:61147) |
| CofactorMech:ferroheme-o | data/cofactors/ferroheme-o.yaml | maintained | ferroheme o (CHEBI:36301) |
| CofactorMech:fmn-l-threonine | data/cofactors/fmn-l-threonine.yaml | maintained | FMN-L-threonine (CHEBI:74347) |
| CofactorMech:fmnh2 | data/cofactors/fmnh2.yaml | maintained | FMNH2 (CHEBI:16048) |
| CofactorMech:fo-deazariboflavin | data/cofactors/fo-deazariboflavin.yaml | maintained | 7,8-didemethyl-8-hydroxy-5-deazariboflavin (FO) (CHEBI:43034) |
| CofactorMech:glutathione | data/cofactors/glutathione.yaml | maintained | glutathione (CHEBI:16856) |
| CofactorMech:heme-d-cis-diol | data/cofactors/heme-d-cis-diol.yaml | maintained | heme d cis-diol (CHEBI:62811) |
| CofactorMech:heme-d-gamma-spirolactone | data/cofactors/heme-d-gamma-spirolactone.yaml | maintained | cis-heme d hydroxychlorin gamma-spirolactone (CHEBI:47459) |
| CofactorMech:iron-ii | data/cofactors/iron-ii.yaml | maintained | iron(2+) (CHEBI:29033) |
| CofactorMech:iron-iii | data/cofactors/iron-iii.yaml | maintained | iron(3+) (CHEBI:29034) |
| CofactorMech:iron-iron-cofactor | data/cofactors/iron-iron-cofactor.yaml | maintained | iron-iron cofactor (FeFeco) (CHEBI:60504) |
| CofactorMech:iron-molybdenum-cofactor | data/cofactors/iron-molybdenum-cofactor.yaml | maintained | iron-molybdenum cofactor (FeMoco) (CHEBI:30409) |
| CofactorMech:iron-sulfur-2fe-2s | data/cofactors/iron-sulfur-2fe-2s.yaml | maintained | [2Fe-2S] cluster (CHEBI:190135) |
| CofactorMech:iron-sulfur-3fe-4s | data/cofactors/iron-sulfur-3fe-4s.yaml | maintained | [3Fe-4S] cluster (CHEBI:21137) |
| CofactorMech:iron-sulfur-4fe-4s | data/cofactors/iron-sulfur-4fe-4s.yaml | maintained | [4Fe-4S] cluster (CHEBI:49883) |
| CofactorMech:iron-sulfur-8fe-7s | data/cofactors/iron-sulfur-8fe-7s.yaml | maintained | [8Fe-7S] P-cluster (CHEBI:21143) |
| CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml | maintained | [4Fe-2O-2S] hybrid cluster (CHEBI:60519) |
| CofactorMech:iron-vanadium-cofactor | data/cofactors/iron-vanadium-cofactor.yaml | maintained | iron-vanadium cofactor (FeVco) (CHEBI:60357) |
| CofactorMech:l-ascorbic-acid | data/cofactors/l-ascorbic-acid.yaml | maintained | L-ascorbic acid (CHEBI:29073) |
| CofactorMech:l-topaquinone | data/cofactors/l-topaquinone.yaml | maintained | L-topaquinone (TPQ) residue (CHEBI:46045) |
| CofactorMech:lanthanum | data/cofactors/lanthanum.yaml | maintained | lanthanum(3+) (CHEBI:49701) |
| CofactorMech:magnesium | data/cofactors/magnesium.yaml | maintained | magnesium(2+) (CHEBI:18420) |
| CofactorMech:menaquinone-7 | data/cofactors/menaquinone-7.yaml | maintained | menaquinone-7 (CHEBI:44245) |
| CofactorMech:methylcobalamin | data/cofactors/methylcobalamin.yaml | maintained | methylcobalamin (CHEBI:28115) |
| CofactorMech:mio-cofactor | data/cofactors/mio-cofactor.yaml | maintained | 4-methylideneimidazole-5-one (MIO) cofactor (CHEBI:155971) |
| CofactorMech:mo-bis-mgd | data/cofactors/mo-bis-mgd.yaml | maintained | Mo(=O)-bis(molybdopterin guanine dinucleotide) (CHEBI:22894) |
| CofactorMech:mo-mcd | data/cofactors/mo-mcd.yaml | maintained | Mo(VI)-molybdopterin cytosine dinucleotide (CHEBI:71353) |
| CofactorMech:mo-mgd | data/cofactors/mo-mgd.yaml | maintained | Mo(VI)-molybdopterin guanine dinucleotide (CHEBI:71343) |
| CofactorMech:mo-molybdopterin-sulfurated | data/cofactors/mo-molybdopterin-sulfurated.yaml | maintained | Mo(VI)(=O)(=S)(OH)-molybdopterin cofactor (CHEBI:83233) |
| CofactorMech:mo-molybdopterin | data/cofactors/mo-molybdopterin.yaml | maintained | Mo(VI)O2(OH)-molybdopterin cofactor (CHEBI:71306) |
| CofactorMech:mo-se-mcd | data/cofactors/mo-se-mcd.yaml | maintained | Mo(VI)-oxido Se-molybdopterin cytosine dinucleotide(4-) (CHEBI:73094) |
| CofactorMech:mycothiol | data/cofactors/mycothiol.yaml | maintained | mycothiol (CHEBI:16768) |
| CofactorMech:nadh | data/cofactors/nadh.yaml | maintained | NADH (CHEBI:16908) |
| CofactorMech:nadp | data/cofactors/nadp.yaml | maintained | NADP(+) (CHEBI:18009) |
| CofactorMech:nadph | data/cofactors/nadph.yaml | maintained | NADPH (CHEBI:16474) |
| CofactorMech:nickel-iron-sulfur-nife4s4 | data/cofactors/nickel-iron-sulfur-nife4s4.yaml | maintained | [Ni-4Fe-4S] cluster (CHEBI:47739) |
| CofactorMech:nickel-iron-sulfur-nife4s5 | data/cofactors/nickel-iron-sulfur-nife4s5.yaml | maintained | [Ni-4Fe-5S] cluster (CHEBI:177874) |
| CofactorMech:nickel-pincer-nucleotide | data/cofactors/nickel-pincer-nucleotide.yaml | maintained | nickel pincer nucleotide (NPN) (CHEBI:137399) |
| CofactorMech:pantetheine-4-phosphate | data/cofactors/pantetheine-4-phosphate.yaml | maintained | pantetheine 4'-phosphate (CHEBI:16858) |
| CofactorMech:phylloquinone | data/cofactors/phylloquinone.yaml | maintained | phylloquinone (vitamin K1) (CHEBI:18067) |
| CofactorMech:potassium | data/cofactors/potassium.yaml | maintained | potassium(1+) (CHEBI:29103) |
| CofactorMech:premycofactocin | data/cofactors/premycofactocin.yaml | maintained | premycofactocin (CHEBI:150862) |
| CofactorMech:prenyl-fmn | data/cofactors/prenyl-fmn.yaml | maintained | prenyl-FMN (CHEBI:87749) |
| CofactorMech:prenyl-fmnh2 | data/cofactors/prenyl-fmnh2.yaml | maintained | prenyl-FMNH2 (CHEBI:87531) |
| CofactorMech:pyridoxamine-5-phosphate | data/cofactors/pyridoxamine-5-phosphate.yaml | maintained | pyridoxamine 5'-phosphate (CHEBI:18335) |
| CofactorMech:pyrroloquinoline-quinol | data/cofactors/pyrroloquinoline-quinol.yaml | maintained | pyrroloquinoline quinol (CHEBI:18356) |
| CofactorMech:pyrroloquinoline-quinone | data/cofactors/pyrroloquinoline-quinone.yaml | maintained | pyrroloquinoline quinone (PQQ) (CHEBI:18315) |
| CofactorMech:pyruvoyl-cofactor | data/cofactors/pyruvoyl-cofactor.yaml | maintained | pyruvate (covalent pyruvoyl prosthetic group) (CHEBI:15361) |
| CofactorMech:r-lipoic-acid | data/cofactors/r-lipoic-acid.yaml | maintained | (R)-lipoic acid (CHEBI:30314) |
| CofactorMech:riboflavin | data/cofactors/riboflavin.yaml | maintained | riboflavin (CHEBI:17015) |
| CofactorMech:s-adenosyl-l-methionine | data/cofactors/s-adenosyl-l-methionine.yaml | maintained | S-adenosyl-L-methionine zwitterion (CHEBI:59789) |
| CofactorMech:siroheme | data/cofactors/siroheme.yaml | maintained | siroheme (CHEBI:28599) |
| CofactorMech:sodium | data/cofactors/sodium.yaml | maintained | sodium(1+) (CHEBI:29101) |
| CofactorMech:tetrahydrobiopterin | data/cofactors/tetrahydrobiopterin.yaml | maintained | sapropterin ((6R)-L-erythro-5,6,7,8-tetrahydrobiopterin) (CHEBI:59560) |
| CofactorMech:tetrahydrofolate | data/cofactors/tetrahydrofolate.yaml | maintained | (6S)-5,6,7,8-tetrahydrofolic acid (CHEBI:15635) |
| CofactorMech:tetrahydromonapterin | data/cofactors/tetrahydromonapterin.yaml | maintained | tetrahydromonapterin (CHEBI:71177) |
| CofactorMech:ttq-cofactor | data/cofactors/ttq-cofactor.yaml | maintained | tryptophan tryptophylquinone (TTQ) cofactor (CHEBI:134061) |
| CofactorMech:w-bis-mgd | data/cofactors/w-bis-mgd.yaml | maintained | oxotungsten-bis(molybdopterin guanine dinucleotide) (CHEBI:61128) |
| CofactorMech:zeaxanthin | data/cofactors/zeaxanthin.yaml | maintained | zeaxanthin (CHEBI:27547) |
| candidate-3d0d09563c316e26 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Cucl.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Cucl.yaml -&gt; CofactorMech:copper-i |
| candidate-3aed449d9b4200ac | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Diammonium_molybdate.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Diammonium_molybdate.yaml -&gt; CofactorMech:mo-molybdopterin |
| candidate-efa8f3ce848e6134 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Fe_Nh42_So42_X_7_H2o.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Fe_Nh42_So42_X_7_H2o.yaml -&gt; CofactorMech:iron-ii |
| candidate-6dfe51b0035d8b37 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/L-ascorbic_Acid.yaml | snapshot_row | MIM candidate data/ingredients/mapped/L-ascorbic_Acid.yaml -&gt; CofactorMech:l-ascorbic-acid |
| candidate-1460ff9880c39741 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Na-ascorbate.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Na-ascorbate.yaml -&gt; CofactorMech:l-ascorbic-acid |
| candidate-fa80b058812c8549 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Na2moo4.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Na2moo4.yaml -&gt; CofactorMech:mo-molybdopterin |
| candidate-37e19515a9bf6799 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Na2moo42h2o.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Na2moo42h2o.yaml -&gt; CofactorMech:mo-molybdopterin |
| candidate-80c090c120505e67 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Na2moo4_X_2_H2o.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Na2moo4_X_2_H2o.yaml -&gt; CofactorMech:mo-molybdopterin |
| candidate-d41203d614779c47 | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Na2moo4_X_7_H2o.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Na2moo4_X_7_H2o.yaml -&gt; CofactorMech:mo-molybdopterin |
| candidate-59776f859c41300d | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Riboflavin.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Riboflavin.yaml -&gt; CofactorMech:fmn&#124;CofactorMech:riboflavin |
| candidate-f9ecdfe63885336a | curation/mim_candidates.tsv # source_path=data/ingredients/mapped/Vitamin_K1.yaml | snapshot_row | MIM candidate data/ingredients/mapped/Vitamin_K1.yaml -&gt; CofactorMech:phylloquinone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full native lint, LinkML validation, seed audit, and pytest suite | passed | True | CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin, candidate-3d0d09563c316e26, candidate-3aed449d9b4200ac, candidate-efa8f3ce848e6134, candidate-6dfe51b0035d8b37, candidate-1460ff9880c39741, candidate-fa80b058812c8549, candidate-37e19515a9bf6799, candidate-80c090c120505e67, candidate-d41203d614779c47, candidate-59776f859c41300d, candidate-f9ecdfe63885336a | Passed ruff lint, LinkML schema/record/history validation (115 records, 146 sidecars), offline seed_audit (162 candidates, 39 supplier links, 633 projections), and pytest (221 passed, 3 skipped empty command-contract cases). |
| Governed vendored artifact synchronization check | passed | True | CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin, candidate-3d0d09563c316e26, candidate-3aed449d9b4200ac, candidate-efa8f3ce848e6134, candidate-6dfe51b0035d8b37, candidate-1460ff9880c39741, candidate-fa80b058812c8549, candidate-37e19515a9bf6799, candidate-80c090c120505e67, candidate-d41203d614779c47, candidate-59776f859c41300d, candidate-f9ecdfe63885336a | Confirmed all 22 governed artifacts match the immutable pinned claw revision in scripts/.vendored_canon_ref without local edits. |
| Fresh-process mutation check for M1 ChEBI database_accessions audit fix | passed | True | CofactorMech:iron-iii | Confirmed test_spurious_chebi_database_accessions_citation_on_pathway_link_rejected passes with fix, fails (DID NOT RAISE ValueError) in a fresh Python process when seed_audit.py lines 122-141 are reverted, and passes after restore. |
| Independent read-only adversarial scientific and provenance audit (Rounds 1-3) | passed | True | CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin, candidate-3d0d09563c316e26, candidate-3aed449d9b4200ac, candidate-efa8f3ce848e6134, candidate-6dfe51b0035d8b37, candidate-1460ff9880c39741, candidate-fa80b058812c8549, candidate-37e19515a9bf6799, candidate-80c090c120505e67, candidate-d41203d614779c47, candidate-59776f859c41300d, candidate-f9ecdfe63885336a | Independent read-only adversarial review subagents verified all 101 new records, 131 new sidecars, 608 corpus evidence items, 111 UniProt citations, 11 promoted MIM links, and exact README/provenance accounting, reaching pass_with_limitations with 0 open Blocker/Major/Minor findings after remediation. |

## Scientific And Domain Assessments

### Chemical identity, ChEBI cofactor roles, conjugate disjointness, and Markush boundary

identity: supported. Targets: CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin.

All 101 newly curated microbial cofactor records ground to unique, defined ChEBI chemical entities carrying explicit CHEBI:23357/23354/26348 roles, with zero duplicate chemical_ids, zero conjugate-cluster collisions across the 115-record corpus, and zero Markush alkyl-homologue classes after excluding CHEBI:60197 and CHEBI:189438.

### Microbial metal-ion cofactors and in vitro substitution scoping

evidence: supported. Targets: CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:cobalt-iii, CofactorMech:copper-i, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:potassium, CofactorMech:sodium.

All 11 newly added metal ions (Mg2+, Fe2+, Fe3+, K+, Ca2+, Na+, Cu+, Co3+, La3+, Ce3+, Cd2+) have verified ChEBI roles and microbial UniProt/PTM/PathwayMech evidence; cadmium (P0AF18, P51015), sodium (P04072), potassium (G3XD94), and cerium (I0JWN7) retain verbatim UniProt COFACTOR note excerpts and explicit physiological vs in vitro scope caveats, and iron-iii M1 has been fixed and regression-tested.

### Iron-sulfur, heterometallic, vanadate, and nickel-pincer clusters

evidence: supported. Targets: CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide.

All 13 cluster and metalloid cofactors carry verified ChEBI cofactor roles and microbial Swiss-Prot/PTM/PathwayMech support, with exact ECO:0000269 vs ECO:0000305 PMID separation confirmed on dihydrogenvanadate (P49053) and iron-sulfur-2fe-2s (B5ZZ34) and upstream ChEBI legacy interstitial-N formula quirks disclosed honestly on FeFeco/FeVco.

### Microbial hemes, siroheme, F430, chlorophylls, and bacteriochlorophylls

evidence: supported. Targets: CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:coenzyme-f430, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:siroheme.

All 23 newly added tetrapyrrole cofactors have verified ChEBI identity, distinct redox/isomer boundaries (ferroheme a/ferriheme a, ferroheme b/ferriheme b, heme d cis-diol vs gamma-spirolactone, Fe-coproporphyrin III dual substrate/cofactor role, ferroheme d1 P24474 /features/11, bacteriochlorophyll a Q46393 /features/2, bacteriochlorophyll b P06009 /features/13, chlorophyll a' P0A405 /features/25, chlorophyll f P0DOC9, chlorophyll c1/c2 Q39709), and explicit disclosure of upstream UniProt speciation gaps on ferriheme-b, heme-d-gamma-spirolactone, and chlorophyll-d.

### Microbial Mo- and W-molybdopterin prosthetic groups

evidence: supported. Targets: CofactorMech:bis-molybdopterin-tungsten, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:w-bis-mgd.

All 8 molybdopterin and tungstopterin records verify exact metal-pterin coordination and dinucleotide variants, including corrected Eubacterium barkeri NdhM/NdhL subunit grounding on mo-se-mcd, pointer-scoped PathwayMech claim on mo-mcd, two-step conjugate chain (CHEBI:83233 &lt;-&gt; CHEBI:60102 &lt;-&gt; CHEBI:82685) with Aspergillus nidulans Q9UV64 on mo-molybdopterin-sulfurated, and retained P77908 note excerpt on w-bis-mgd.

### Specific microbial corrinoid and cobalamin cofactors

evidence: supported. Targets: CofactorMech:adenosylcobalamin, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:factor-iii-cobamide, CofactorMech:methylcobalamin.

All 6 specific corrinoid/cobalamin records (adenosylcobalamin, methylcobalamin, factor-iii-cobamide, cob-i-alamin, cob-ii-alamin, cob-iii-alamin) maintain clear separation from generic cobalamin (CHEBI:30411), harmonized categories across redox-state and organometallic siblings, and verified microbial UniProt/PathwayMech/PTM evidence.

### Microbial organic coenzymes, flavins, nicotinamides, B6, pterins, thiols, quinones, carotenoids, and covalent residues

evidence: supported. Targets: CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:bacillithiol, CofactorMech:beta-carotene, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:dipyrromethane-cofactor, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:fadh2, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:menaquinone-7, CofactorMech:mio-cofactor, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:zeaxanthin.

All 40 organic coenzyme/prosthetic-group records verify chemical structure, microbial biology, and bounded scope: 5-10-methylenetetrahydrofolate is separated from MTHF (CHEBI:15638) with verified ThyA (P0A884 residue 51) and acetogenesis/PANTO-PWY edges; premycofactocin structure matches CHEBI:150862 (A0QSB9); 6-hydroxy-fad states human Q9BRQ8 similarity basis; l-ascorbic-acid qualifies bacterial dioxygenase reactivation as in vitro assay evidence; non-cofactor alarmones coenzyme F390-A/G are excluded; and all previously concept-only records carry verified microbial UniProt or PathwayMech evidence.

### Newly promoted MediaIngredientMech supplier and precursor candidate dispositions

grounding: supported. Targets: candidate-3d0d09563c316e26, candidate-3aed449d9b4200ac, candidate-efa8f3ce848e6134, candidate-6dfe51b0035d8b37, candidate-1460ff9880c39741, candidate-fa80b058812c8549, candidate-37e19515a9bf6799, candidate-80c090c120505e67, candidate-d41203d614779c47, candidate-59776f859c41300d, candidate-f9ecdfe63885336a.

All 11 newly promoted MIM candidate rows (10 newly linked paths plus dual-linked Riboflavin.yaml, bringing corpus totals to 39 links across 38 unique paths and 124 deferred rows) retain PROVISIONAL status, exact legacy identifiers and pinned commit 0529fc6bc065bfa04aba0aed234f6b0cfad6a142, and unbroken ChEBI composition/conjugate or MetaCyc:PWY-6823 precursor evidence chains without silently promoting unmapped/mixed/ambiguous salts.

### Append-only curation history, baseline immutability, license retention, and audit controls

provenance: supported. Targets: CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin, candidate-3d0d09563c316e26, candidate-3aed449d9b4200ac, candidate-efa8f3ce848e6134, candidate-6dfe51b0035d8b37, candidate-1460ff9880c39741, candidate-fa80b058812c8549, candidate-37e19515a9bf6799, candidate-80c090c120505e67, candidate-d41203d614779c47, candidate-59776f859c41300d, candidate-f9ecdfe63885336a.

All 131 newly authored history sidecars (101 CREATE + 30 EDIT) use native cofactormech new-history with ai_agent provenance, all 14 original seed records and 15 original sidecars remain byte-identical to the 2026-11-09 baseline, all 633 projections retain CC-BY-4.0 provenance and exact raw-byte SHA-256 digests, and seed_audit.py enforces the M1 ChEBI database_accessions alias check verified by fresh-process mutation testing.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-seed-sources | data/provenance/seed_sources.json@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; $.sources (633 retained projections) | supports | Retains 633 CC-BY-4.0 factual projections (162 MIM, 280 ChEBI, 39 PathwayMech, 57 PTM, 94 UniProtKB with organism.lineage, 1 UniProt keyword KW-0788) with exact original-source SHA-256 digests verified against raw local caches. |
| ev-provenance-readme | data/provenance/README.md@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; sections Current corpus summary and Microbiology-domain expansion (2026-12-10) | supports | Documents bounded 5-source microbiology frontier, 115-record corpus totals (14 initial seed + 101 new), 146 append-only sidecars, 633 projections, Markush/alarmone/precursor exclusion policy, and exact 122 = 84 + 38 Swiss-Prot accounting (14+8+2+3+1+1+9 = 38). |
| ev-mim-ledger | curation/mim_candidates.tsv@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; 162 current-role MIM candidate rows (11 rows promoted/updated in this batch) | supports | Verified 1:1 agreement between curation/mim_candidates.tsv (39 curated supplier/precursor links across 38 unique paths; 124 explicitly deferred) and PROVISIONAL MediaIngredientMech related_records with unbroken ChEBI composition/conjugate and MetaCyc:PWY-6823 precursor chains. |
| ev-uniprot-audit | https://rest.uniprot.org/uniprotkb/; All 111 UniProt EvidenceItems and 94 UniProtKB projections in data/provenance/seed_sources.json | supports | Independent line-by-line audit of all 111 UniProt EvidenceItems against both seed_sources.json and raw UniProt JSONs confirmed 0 ECO-to-PMID misattributions, 0 residue-position/amino-acid errors, 94/94 organism.lineage retention (93 Bacteria/Archaea/Fungi, 1 Haptophyta microalga Q39709, 0 metazoan/land-plant exemplars), and 100% raw-byte SHA-256 parity. |
| ev-chebi-audit | https://www.ebi.ac.uk/chebi/; All 115 primary chemical_ids and 280 ChEBI projections in data/provenance/seed_sources.json | supports | Verified every primary chemical_id has a valid ChEBI cofactor/coenzyme/prosthetic-group role (CHEBI:23357/23354/26348), 0 duplicate chemical_ids, 0 conjugate-cluster collisions, 0 Markush variable-alkyl R-group entries, and verified conjugate-series ontology paths for every CONJUGATE_FORM_* link. |
| ev-seed-audit-fix | src/cofactormech/seed_audit.py@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; lines 122-141 and tests/test_seed_evidence.py lines 113-129 | supports | Added ChEBI /database_accessions chemical-endpoint alias verification in seed_audit.py to prevent M1-style enzyme-complex MetaCyc xref fabrication; verified via corruption test and fresh-process mutation check showing reverting the fix makes the test fail (DID NOT RAISE ValueError). |
| ev-gate-checks | tests/test_seed_evidence.py@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; just check (221 passed, 3 skipped) and just check-vendored (22/22 governed artifacts) | supports | Full repository gate suite passed cleanly on exact reviewed tree: ruff check, cofactormech validate (115 records, 146 append-only sidecars), cofactormech.seed_audit (115 records, 162 candidates, 39 supplier links, 633 projections), pytest (221 passed, 3 skipped), and check_vendored_sync.sh (22/22 OK). |
| ev-prior-seed-baseline | reviews/structured/20261109T015221Z-cofactor-seed-independent-review/review.yaml; source.inputs SHA-256 digests for original 14 seed records and 15 sidecars | context_only | Confirmed all 14 original 2026-11-08 seed records and all 15 original history sidecars remain 100% byte-identical to their hashes recorded in the initial seed independent review. |

## Limits And Additional Notes

- Upstream ChEBI role-gating boundary: 9 Swiss-Prot microbial cofactors (CHEBI:47357, 20252, 16389, 60411, 229785, 229784, 49890, 49591, 29041) plus major literature microbial cofactors (H4MPT CHEBI:17321, methanofuran CHEBI:17448, methanophenazine CHEBI:29118, trypanothione CHEBI:17842, phycocyanobilin CHEBI:48863, and MTHF CHEBI:15638) remain excluded strictly because upstream ChEBI currently omits CHEBI:23357/23354/26348 roles enforced by seed_audit.py.
- Upstream UniProt speciation and annotation gaps: four Round-2 records (ferriheme-b, heme-d-gamma-spirolactone, chlorophyll-d, pyrroloquinoline-quinol) currently carry only ChEBI cofactor-role evidence with explicitly documented upstream UniProt/PTM/PathwayMech speciation or HAMAP propagation gaps; chlorophyll-c1 and chlorophyll-c2 share an ECO-less microalgal LHC annotation (Q39709) that does not distinguish c1 from c2; and 6-hydroxy-fad (A0A142C7A5) relies on ECO:0000250 sequence-similarity transfer from human Q9BRQ8.
- All 39 MediaIngredientMech supplier/precursor links (across 38 unique candidate paths; 124 remaining deferred) remain PROVISIONAL pending upstream publication of the stable MIM: identifier migration; supply assertions establish chemical composition or documented precursor links, not uptake, bioavailability, or universal organism requirements.
- Primary PubMed articles behind UniProt ECO:0000269 experimental citations were audited via issuing-database records and targeted biochemical verification (such as P0A884/1TYS, P09928/CsmA, A0QSB9/MftD, and Q0QLF1/NdhM) rather than exhaustive full-text reanalysis of every cited paper.
- Source projections retain selected factual fields and identified short factual excerpts rather than whole upstream documents; original-source SHA-256 digests are integrity references against retrieved bytes, not cryptographic authenticity attestations.
- The 84 untouched Round-1 records preserve their initial generic CREATE history summary as immutable append-only history; all Round-2 CREATE and all 30 remediation EDIT sidecars carry record-specific summaries.
- The 3 skipped pytest cases are empty command-contract parameter cases, not omitted scientific validations. Remote CI/merge decisions remain separate from this scientific review verdict.
- Pre-commit adversarial Rounds 1 and 2 surfaced 15 Round-1 findings (M1-M10b, m1-m5) and 4 Round-2 findings (R2-M1, R2-M2, R2-m1, R2-m2) plus README sync (R2-I3). Every finding was resolved prior to commit c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2: removing non-cofactor alarmones coenzyme-f390-a/g (M7) and Markush/superseded-grounding bacteriochlorophyll-c (R2-M2); fixing M1 iron-iii with a seed_audit.py check, corruption test, and fresh-process mutation check; separating ECO:0000269 vs ECO:0000305 PMIDs (M2); decoupling 5-10-methylenetetrahydrofolate from MTHF and correcting P0A884 position 51 (M3, R2-M1); correcting premycofactocin, mo-se-mcd, 6-hydroxy-fad, and l-ascorbic-acid descriptions/evidence (M4, M5, M6, M10a); retaining P24474 /features/11, P0AF18 /comments/2, 8 Round-1 COFACTOR note excerpts, and organism.lineage on all 94 UniProt projections (M8, m4, R2-m1); adding microbial UniProt/PathwayMech evidence to all 12 kept previously-unlinked records (M9); curating 16 verified ChEBI is_a inherited-role microbial cofactors (M10b); harmonizing categories and wording (m1, m2, R2-m2); and synchronizing README counts (m5, R2-I3). These pre-bundle rounds are documented here without inventing earlier governed finding lineage.
- This immutable review assesses source.state=git_commit at exact revision c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2. A later commit adding this review bundle changes repository HEAD but not the reviewed scientific input bytes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T070521Z-microbiology-cofactor-expansion-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Independent adversarial scientific and provenance review of the 101-record
  microbiology-domain cofactor expansion
started_at: '2026-12-10T05:50:00Z'
finished_at: '2026-12-10T07:05:21Z'
reviewer:
  identity: Antigravity independent read-only adversarial review subagents (Rounds
    1-3)
  kind: agent
  model: Gemini
  independence: independent
  independence_basis: Independent read-only research subagents (4a61c901-efc5-4c05-a126-f4c2a00a6134
    and 40a08017-3981-4fae-b2f9-612a00649b70) inspected all curated records, history
    sidecars, source projections, raw ChEBI/UniProt/PathwayMech/PTM caches, and audit
    code separately from the curator across three review rounds without write access;
    the curator formatted and saved this YAML directly from the independent Round-3
    pass_with_limitations report and live workspace gate outputs.
skill: CofactorMech docs/record-review-profile.md, .agents/skills/review-yaml-record/SKILL.md,
  and governed structured-record-review contract
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All 101 newly curated microbiology-domain cofactor entities (expanding the
  corpus from 14 to 115 records while preserving all 14 original seed records and
  15 sidecars byte-identically) and all 11 newly promoted MIM candidate dispositions
  have verified, bounded evidence support. Zero unresolved Blocker, Major, or Minor
  findings remain at commit c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2 after resolving
  all 15 Round-1 and 4 Round-2 adversarial findings plus adding the M1 seed_audit.py
  regression control and fresh-process mutation check. This review does not authorize
  a merge, assert exhaustive coverage beyond the bounded 5-source frontier, or promote
  provisional MIM status.
source:
  git_revision: c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  state: git_commit
  inputs:
  - path: README.md
    sha256: 9de6c0c064e6541049e3ffd473b10da7583a5e67b13d1478f5504590539ac660
    role: context
  - path: curation/mim_candidates.tsv
    sha256: 3bcb98cd905e366c61cb8e2d4bb757a30549254a1b192eb5fd978b52ad5c8158
    role: target
  - path: data/cofactors/3-hydroxyechinenone.yaml
    sha256: c2bf4ee7c13946d8e3dfb091e021c4a96a9c55cdd61572005d9c289f43b1b4fc
    role: target
  - path: data/cofactors/5-10-methylenetetrahydrofolate.yaml
    sha256: b67cea147665eefdacf6962aed47cec21b099625ee7ac60de302ff4da51cef40
    role: target
  - path: data/cofactors/6-hydroxy-fad.yaml
    sha256: 0f00165d7ca3c8cdfdc1726ba686ae927b06c1d52c940079918262c3dc384696
    role: target
  - path: data/cofactors/adenosylcobalamin.yaml
    sha256: da1271e277b0caf97903ec4c240e311a0a438b960b7b23599118df072ff2d5e6
    role: target
  - path: data/cofactors/bacillithiol.yaml
    sha256: a04b41c3a911ceda3102b81accfc14762f5b3cd06bbb6fd32906848ca0066cfd
    role: target
  - path: data/cofactors/bacteriochlorophyll-a.yaml
    sha256: 793da402604f56e618eb18dcaf61010e12a8540aaa1a9de1013b482f96231180
    role: target
  - path: data/cofactors/bacteriochlorophyll-b.yaml
    sha256: 922d423d3b51c86ce603ec51533c42be491067f315b559dc005a2eaed088198e
    role: target
  - path: data/cofactors/beta-carotene.yaml
    sha256: 203ec408bcb36a4a2799e92fb53c810012ec8d666d8452a02a82ea8e5988a6f7
    role: target
  - path: data/cofactors/bis-molybdopterin-tungsten.yaml
    sha256: b7db547fb755ec7de3adaaaa0bb41cfca7bb80b9f22729abce63c43951c9ffe2
    role: target
  - path: data/cofactors/cadmium.yaml
    sha256: e7b971f4de0df2073aa3a0167a01f58dbfd891aa0b1048c80a6aee5a2e3e1aca
    role: target
  - path: data/cofactors/calcium.yaml
    sha256: 361c65623e2b1df233ce620587f0600346b4e0df65b6cea41ff94b0fc49aed3a
    role: target
  - path: data/cofactors/cerium.yaml
    sha256: 8e06bef7b284893c7169c2f6af53de519b9e1a933145e51cb920b093a0fde887
    role: target
  - path: data/cofactors/chlorophyll-a-prime.yaml
    sha256: 491a5377690035066363cbda033f9c12364049d180f667fcb8f402343fd4ec86
    role: target
  - path: data/cofactors/chlorophyll-a.yaml
    sha256: 302aa63eb10fd180358c9c4be6125e4b588bc3ce2f605ef7bdfea820692d14cc
    role: target
  - path: data/cofactors/chlorophyll-b.yaml
    sha256: 86c85543f8f5f8f3998c969b5bd7181c8ddc2c263dd804755f6a1fdd04ce3bb1
    role: target
  - path: data/cofactors/chlorophyll-c1.yaml
    sha256: 77127dc1014a38c80d51d76711b613c5d9da700e90ae3828002f00b6e8095be1
    role: target
  - path: data/cofactors/chlorophyll-c2.yaml
    sha256: a36f6d20ab20fff23acbef3f48b9dc2919f573f82defaa22688a256385703aad
    role: target
  - path: data/cofactors/chlorophyll-d.yaml
    sha256: ddb031ed16a5d2c11709d0f7b23819c58cb06c46d867bee3388e0959d44032d4
    role: target
  - path: data/cofactors/chlorophyll-f.yaml
    sha256: eba7e77120ecabfc8a0919aba5cb52a71bd067ee48407b4696bcc1b2ed2021d5
    role: target
  - path: data/cofactors/cob-i-alamin.yaml
    sha256: d2f20bebb4cf0fa9424d6e2d5c9ad8ef9a4a45f86fbebe0b8382364f07f05a27
    role: target
  - path: data/cofactors/cob-ii-alamin.yaml
    sha256: dcaf65194b0d3625e65b392f6ada04f8344afef80af35afa2775dbbf88d23640
    role: target
  - path: data/cofactors/cob-iii-alamin.yaml
    sha256: 76ea3cd4436f3e8169af5ddfdb244a19d56cc7d249fe1a9c9f389d0907d37e78
    role: target
  - path: data/cofactors/cobalt-iii.yaml
    sha256: aedc3496ce2f910d6d90107a4f3257a61909b3b82efedd54f6847929f78c2fa7
    role: target
  - path: data/cofactors/coenzyme-b.yaml
    sha256: f00aa08b9bcfd3a67eead8b4a9201f150491181828b5f6dc07596aeb14f22095
    role: target
  - path: data/cofactors/coenzyme-f420.yaml
    sha256: ebad324d0aaee217ecc3fcd222e930d9dc2745e0226abfd30a6440cbdfddaf9e
    role: target
  - path: data/cofactors/coenzyme-f430.yaml
    sha256: cf33dc29469662721ef45c138bc7df1d59fb8d16a04109d1f5efef6952d97850
    role: target
  - path: data/cofactors/copper-i.yaml
    sha256: 19ce85830a66476bc857e73e2118f01d04b7ccf4c6839a969b42f349febb39ef
    role: target
  - path: data/cofactors/copper-sulfur-4cu-s.yaml
    sha256: 663376ad66f30c2287fc32d30e361ea42fe430536488d2af9849c275efdd9ef6
    role: target
  - path: data/cofactors/dihydrogenvanadate.yaml
    sha256: dfee68549f069da18ca5268074791154acb7b93bad1c2b0ce7758b2871f46a44
    role: target
  - path: data/cofactors/dipyrromethane-cofactor.yaml
    sha256: 4ffdf14241a3ebbcaa11c6c7bc05a8c65d5d84953dc3e53fc4f4b5054d7ae8f0
    role: target
  - path: data/cofactors/divinyl-chlorophyll-a.yaml
    sha256: 78717222aeb224ec85bb35afcf015ef3c3e5ce285104d301763870abe4d4a508
    role: target
  - path: data/cofactors/divinyl-chlorophyll-b.yaml
    sha256: 3134ffb63e8ca33f8bbe8c44ff002f5e183d2f835c7058a0fb5453763fc80608
    role: target
  - path: data/cofactors/dmrl-cofactor.yaml
    sha256: 55c3a342eee8fd634c0f13383dbdac2331371cb1e43c5d6e1edd2a0cfeb3e75d
    role: target
  - path: data/cofactors/echinenone.yaml
    sha256: 8899896b4e0a33c5c3712a6437e24e2e2cb3f99cd835769e3fab2610e6f071c8
    role: target
  - path: data/cofactors/factor-iii-cobamide.yaml
    sha256: 6cab9cd08704a48e06691a948c8d2afe549086ca605bcd947193fd8b15dd9a8e
    role: target
  - path: data/cofactors/fadh2.yaml
    sha256: c41602246e35255377219118aaa982b50f8ff1f2da241aaebc0bc6bc36978dd3
    role: target
  - path: data/cofactors/fe-coproporphyrin-iii.yaml
    sha256: 6765b58d9665fed91a634c0de386c25237e83c0d2db9ceafed46df1988ee8699
    role: target
  - path: data/cofactors/ferriheme-a.yaml
    sha256: c584f26b665ee27f621e32bef526087c6161079b4fbea75e752200835566b38c
    role: target
  - path: data/cofactors/ferriheme-b.yaml
    sha256: 4b38702ecef980e291a40b30ec6d0fa99e2578cf07b5ecbf7bad68762725e4e6
    role: target
  - path: data/cofactors/ferroheme-a.yaml
    sha256: dc28b4ca392997cef263a51d7dbcf4e4426db8ba97286e12546d2349ba92d5fa
    role: target
  - path: data/cofactors/ferroheme-b.yaml
    sha256: 1f672ee95d90bc1047f1513e8f39edf8236441e237155d6b68953fadbcc571a3
    role: target
  - path: data/cofactors/ferroheme-c.yaml
    sha256: 808ed48b2c37b5940b7e61e804ba79459c6ca749faf7b0a6af0bea5099542dea
    role: target
  - path: data/cofactors/ferroheme-d1.yaml
    sha256: d80cfb921d3524d0732e0e94ece2456e727dbabb9acc0821320641fea1f2f89c
    role: target
  - path: data/cofactors/ferroheme-o.yaml
    sha256: ef56339d26238a3e2032843eb982302e3f0e8acb1bb440fc386e50ca71d66a59
    role: target
  - path: data/cofactors/fmn-l-threonine.yaml
    sha256: b458c7bc33c93fc203b992fd141565cd9e0145dd5c620e3628b8a434c0e4845f
    role: target
  - path: data/cofactors/fmnh2.yaml
    sha256: 7dcb66e55a101f603e39dab6b9860623e124aa27d2f7c5f64cca9d88b9bc78df
    role: target
  - path: data/cofactors/fo-deazariboflavin.yaml
    sha256: 23d1f6c4e4951272ed8f3bce42422bcb7d7177e701136b1b350fcc1fb5a63335
    role: target
  - path: data/cofactors/glutathione.yaml
    sha256: a05f758e354cc6ffea4a92ed8e951588aa08bbfd90587a2bbea753557cb15cd1
    role: target
  - path: data/cofactors/heme-d-cis-diol.yaml
    sha256: ff1c9cca31aacc4e08c6aa72baadf76a07507d3350b596b9d8c1a055e94a09d1
    role: target
  - path: data/cofactors/heme-d-gamma-spirolactone.yaml
    sha256: 0b5cdab9574d22fc0c3bebaa8754a20878598307530d339fc4b7a3255f27caef
    role: target
  - path: data/cofactors/iron-ii.yaml
    sha256: 3edf625f68e83ae4946bbe0a85f30496e8644a461ae2c37c560dbcd80aba09ef
    role: target
  - path: data/cofactors/iron-iii.yaml
    sha256: 5b3d156e1f95a9521dcdbbd7223b210391d4e6754999508850c3529ccfd36fab
    role: target
  - path: data/cofactors/iron-iron-cofactor.yaml
    sha256: 9a2e073ba03e88130466c048144a85fa2c77bd88b782da24e7eae075bd1817cc
    role: target
  - path: data/cofactors/iron-molybdenum-cofactor.yaml
    sha256: 267882b05264dfb90f1924328bcdeccc1a0e586d01d598a1983d94d705d5c535
    role: target
  - path: data/cofactors/iron-sulfur-2fe-2s.yaml
    sha256: 252fd8ed08d4e63e1aa6070bec2904809964225d0cdf442ae82531bffa6fc6b7
    role: target
  - path: data/cofactors/iron-sulfur-3fe-4s.yaml
    sha256: 601fc76849a526054f658f7e2956038abc791e38ac3f698c1573798e5aef11e1
    role: target
  - path: data/cofactors/iron-sulfur-4fe-4s.yaml
    sha256: d4e9cd75371a8d1e933be93a063bb23933022717979470a6a0df2c28864bbf62
    role: target
  - path: data/cofactors/iron-sulfur-8fe-7s.yaml
    sha256: c827c7406cb79ed09b5b45fef816b6f1231685f3cdce1d4ad40b648cce1074f4
    role: target
  - path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
    sha256: 5eaecdfa7831b278af18fc266f878f0d8a0c27cb1212633d8ff10baf0bc7195a
    role: target
  - path: data/cofactors/iron-vanadium-cofactor.yaml
    sha256: e6e5f317d9f8027448478aab050dd3afcc4192983e92a3f2e524216e647f850a
    role: target
  - path: data/cofactors/l-ascorbic-acid.yaml
    sha256: dba760f1eafdebb7fb389fb8bf499645df11e91c6a46dcdb2f21001ece3a58fe
    role: target
  - path: data/cofactors/l-topaquinone.yaml
    sha256: 5182716b6f5512a386fcb00e8a74c1956ad527039883173089c80d96a1873055
    role: target
  - path: data/cofactors/lanthanum.yaml
    sha256: bdd9f20e6dda747e3c1f63ad4a0d1bb2fb85e5a8e40148e07d4177a1d29bb6d2
    role: target
  - path: data/cofactors/magnesium.yaml
    sha256: 41eec3f611e241825922db97a0085304dc3be35a4c3c6d9395c2dcbc477b0844
    role: target
  - path: data/cofactors/menaquinone-7.yaml
    sha256: e11515be14af125d91d2c841a1f8203a9867090b5fb1be767a3383540a5b602d
    role: target
  - path: data/cofactors/methylcobalamin.yaml
    sha256: 7a54ff22b85e81a2121ae545792888f02e3a06af614b868d1be4a0ad2b50abe2
    role: target
  - path: data/cofactors/mio-cofactor.yaml
    sha256: 4dd20cd6b056f8a9f6bd0d0f7d8ffbc6f713c4f34a792035c292d8cbcd762b51
    role: target
  - path: data/cofactors/mo-bis-mgd.yaml
    sha256: badcab0e8be9aa444d3b4f45140a609465a9856135e8267c3336b1366c89a889
    role: target
  - path: data/cofactors/mo-mcd.yaml
    sha256: f68a7731f5653e7ba18bef9334971c3a6c24cfa5b1fadb45912a5cb8773c1ba7
    role: target
  - path: data/cofactors/mo-mgd.yaml
    sha256: 318e726bd28a1f5d331e79de521c090c1f195580990c34a378b6297fa8b4c8f5
    role: target
  - path: data/cofactors/mo-molybdopterin-sulfurated.yaml
    sha256: 4136339aa03ad931dc7d6096aa42f96941fdd5a5b710108697da5336a7261126
    role: target
  - path: data/cofactors/mo-molybdopterin.yaml
    sha256: e0939c425ad06ca6db02f686e2ea552d72b62b1fc225dcb0f3b4a5cd42e5486c
    role: target
  - path: data/cofactors/mo-se-mcd.yaml
    sha256: 39e22737e4ce13266ccb53d500844ddf2fc4836f5263f4fc21d81982aa8e21ec
    role: target
  - path: data/cofactors/mycothiol.yaml
    sha256: 2676b4f5374a19a54642bb82fd125ccf2f7d98507e448ebeee9788ed9930a0c2
    role: target
  - path: data/cofactors/nadh.yaml
    sha256: 364ce8b5c322cbc32fcb3ab24f3666250f1e9e6d27809f9aac62af7d609f7503
    role: target
  - path: data/cofactors/nadp.yaml
    sha256: bf08d52b1ea41139e9df108374c33ce99c0e37cd4ed96d5cebee788209f76443
    role: target
  - path: data/cofactors/nadph.yaml
    sha256: f24f96dd489c59ff6b749826bd369120b8fc8abe242afcd2e6114be03bced985
    role: target
  - path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
    sha256: 9bcd2f9319bc6b3f98dd7c9a8b6bd6c18f0f61795f5357ac98850a69d6992ee0
    role: target
  - path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
    sha256: 5218e97d90dcfe096ea1a4fc0c615967dce12e1ecd45498aa961b076c3f9be58
    role: target
  - path: data/cofactors/nickel-pincer-nucleotide.yaml
    sha256: 93a90dbbd9f78b7ab89163e85f404e993cd62bb35b68a2f9e1708a0cac652fe6
    role: target
  - path: data/cofactors/pantetheine-4-phosphate.yaml
    sha256: 64e8fa1ec43dde285c7fc5419af0bbecd08a3919508fee1142a8e34e4269bcd6
    role: target
  - path: data/cofactors/phylloquinone.yaml
    sha256: 4fe1218a1df8c9854c79b3f0253712e7707eb7b785bd5d7bf7aed530540bef66
    role: target
  - path: data/cofactors/potassium.yaml
    sha256: cd1986851f9fa0c8616a5c9b4cdaa2214662e90be5a7c3c00f374ac38a84ede4
    role: target
  - path: data/cofactors/premycofactocin.yaml
    sha256: 5d55693b499c6e38f5ff833e77a282bb3110744a25d106b71af13ce1ea571451
    role: target
  - path: data/cofactors/prenyl-fmn.yaml
    sha256: cdc8870578532e3899d686c8a03178a452affd73fd38195be957cd39c54cd082
    role: target
  - path: data/cofactors/prenyl-fmnh2.yaml
    sha256: ce711372e1004300c351facc04295c8b10531e6028de7359a83ad4dffe87ff39
    role: target
  - path: data/cofactors/pyridoxamine-5-phosphate.yaml
    sha256: 582e591439dae7085e0653a5cd637dde7a62f3edcb3467bc77cc8b657a078098
    role: target
  - path: data/cofactors/pyrroloquinoline-quinol.yaml
    sha256: a0a5ef9dbb1b2b8f8604e1da94e23874a71220981d1974f5aa490af2381b5c3f
    role: target
  - path: data/cofactors/pyrroloquinoline-quinone.yaml
    sha256: bc2c11baa282410c0e7cce3833406b763f87c8d0a112e9f3d2305aefa4d039c6
    role: target
  - path: data/cofactors/pyruvoyl-cofactor.yaml
    sha256: 0376262d4a53cb0701b494baf904347421b40834f5360f8c8b2576d22ddb7b14
    role: target
  - path: data/cofactors/r-lipoic-acid.yaml
    sha256: 6398b9a61e053d5fbdb71a3404dbc51d8ed3eced6a61b8027ce319f80d354cbe
    role: target
  - path: data/cofactors/riboflavin.yaml
    sha256: 4d62b5155e6fcf761c4ecc399bd1a39690f483d3daa49762819630e8e98eb698
    role: target
  - path: data/cofactors/s-adenosyl-l-methionine.yaml
    sha256: 6048f6adcbf0873e7cb48782e498455fa668d2881532be40213726940a472862
    role: target
  - path: data/cofactors/siroheme.yaml
    sha256: e1c161343ba297501500c58058304f221d9f33d38da28576e38c219c52753912
    role: target
  - path: data/cofactors/sodium.yaml
    sha256: fa108629c4dbc2b3ed0814a9b39623bcab5f08552c43675b860f4fd77d3d3a58
    role: target
  - path: data/cofactors/tetrahydrobiopterin.yaml
    sha256: aa734c925ca4ea0bb92db64c70cea9e7c7d2a9a6b07d5a3af48eb647c21af1ff
    role: target
  - path: data/cofactors/tetrahydrofolate.yaml
    sha256: fc84f6fa6139b8c271b4c517ba33c688bcb59a3d8962b23dafcb4a901da3f396
    role: target
  - path: data/cofactors/tetrahydromonapterin.yaml
    sha256: 3673f823f25da383179a90d0f72dd482e37199d5f668803b0a6c53ba11b7b16e
    role: target
  - path: data/cofactors/ttq-cofactor.yaml
    sha256: 7415f74d69e747bf90cca7445315866af6779c456bad9ca5b5f7dcd2e8e1d737
    role: target
  - path: data/cofactors/w-bis-mgd.yaml
    sha256: 1c4c9b9fcca38be92f75ea260a634a83e07f6a79510ce54e4392faf1aeea6ede
    role: target
  - path: data/cofactors/zeaxanthin.yaml
    sha256: 1cba74aab623bbc3918fa4618c4c826f5f97dc34b66376897535bf28c7631dd0
    role: target
  - path: data/provenance/README.md
    sha256: a9e94b24a5465fdc258ad32dc649bec2488b2e022ade3d5d0dcaee9d84b56d3a
    role: context
  - path: data/provenance/seed_sources.json
    sha256: 3c103ff422eaf21729d263dc28557bc74aefc82e4695fc58abbebe25bf75ed16
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/3-hydroxyechinenone/2026-12-10T053742Z-antigravity-curator-4facc5.yaml
    sha256: 1d112b3e196119db9fa543cc5f0d51c58bc74eb7b498a943446ece03da5e9ce4
    role: context
  - path: history/records/5-10-methylenetetrahydrofolate/2026-12-10T053554Z-antigravity-curator-4fe22a.yaml
    sha256: df1ac559d9c49caf103520c137f4a15b428b1c297b95895ee5e47805f3ca72c3
    role: context
  - path: history/records/5-10-methylenetetrahydrofolate/2026-12-10T063010Z-antigravity-curator-5a6e0a.yaml
    sha256: d3ae346c5f8d14f6bc2a726e9487ddd0fe66ac126d848e507ccbfbfef600a48b
    role: context
  - path: history/records/5-10-methylenetetrahydrofolate/2026-12-10T065508Z-antigravity-curator-a52444.yaml
    sha256: e6c7b1e92dc526f89723fd340d85e159558f8fa4b89fcca68da7152fc3e78c06
    role: context
  - path: history/records/6-hydroxy-fad/2026-12-10T053522Z-antigravity-curator-f32e87.yaml
    sha256: 38a6950d776e55e3bed0ae3f3c903022b5eadb5702b843efd188f6f92474a11a
    role: context
  - path: history/records/6-hydroxy-fad/2026-12-10T063026Z-antigravity-curator-f30461.yaml
    sha256: f1efc023c5106ada1caf1c5af793914457665d10ac83d46a2cad43b94190edbe
    role: context
  - path: history/records/adenosylcobalamin/2026-12-10T053427Z-antigravity-curator-c8f69b.yaml
    sha256: a7f7fc22d28c51886324b3b67c804e2a90fdbe154d1b486a58a211dcd5b4db3a
    role: context
  - path: history/records/adenosylcobalamin/2026-12-10T063208Z-antigravity-curator-f1efbc.yaml
    sha256: c85cf7eebac001c0831f2b1e23243fc07bf986b061f0be91651f68978f4cba71
    role: context
  - path: history/records/bacillithiol/2026-12-10T053717Z-antigravity-curator-c542db.yaml
    sha256: 705c20346a737da401eec55f660514a1d18199c8a5d17aebffd67d0856e466bc
    role: context
  - path: history/records/bacillithiol/2026-12-10T063130Z-antigravity-curator-0e36f6.yaml
    sha256: 5ed0de9a0568e9fb71a88434c751033e97fad69510e8039e726df9c48f51604d
    role: context
  - path: history/records/bacteriochlorophyll-a/2026-12-10T053342Z-antigravity-curator-b4b211.yaml
    sha256: e082ec53c6641c0e5f8f68350a78782c26767bb3bd5a9cf223aac664d151e39a
    role: context
  - path: history/records/bacteriochlorophyll-a/2026-12-10T063047Z-antigravity-curator-239c36.yaml
    sha256: 498b976bec4736129af52171c5ceb640544c7ea063cd38516a43a72bcb164f12
    role: context
  - path: history/records/bacteriochlorophyll-b/2026-12-10T062856Z-antigravity-curator-d49d9f.yaml
    sha256: acb56ec1aec3ca78092b7aaad5ac58fd6b68d829976a3910fd181cc8587a9d21
    role: context
  - path: history/records/beta-carotene/2026-12-10T053752Z-antigravity-curator-0d9642.yaml
    sha256: 7e9f93e02d93e263a1b6605ba2036de484fbfca13eaa9934a953a4a252a6621d
    role: context
  - path: history/records/bis-molybdopterin-tungsten/2026-12-10T053421Z-antigravity-curator-4ddf0c.yaml
    sha256: d81a9ad413adfc79e18f7595eb31455e75cd27393393995ac6835253b0435c99
    role: context
  - path: history/records/cadmium/2026-12-10T053113Z-antigravity-curator-b25549.yaml
    sha256: 95db3fa09974e63d12bacc66f821652cafd4b7045edfadb6978d24ae998ed76b
    role: context
  - path: history/records/cadmium/2026-12-10T063036Z-antigravity-curator-637d10.yaml
    sha256: 93a8f5233ca9ef82be635d4966d3d1b9854231810e14307c2ad006602def77a4
    role: context
  - path: history/records/calcium/2026-12-10T053040Z-antigravity-curator-a55bde.yaml
    sha256: 19b6db02b003b2725d7e461f9a40dabad7e1a1a12414287b59383207663e1132
    role: context
  - path: history/records/cerium/2026-12-10T053108Z-antigravity-curator-8c65b6.yaml
    sha256: b2d34b0763e5b48ab0f5853713d4cf9c94c2383cb981085dd746e2240ba2a73b
    role: context
  - path: history/records/chlorophyll-a-prime/2026-12-10T062906Z-antigravity-curator-515456.yaml
    sha256: 45aaacb88424bc89310e1c0bae5416af7a9113b5150958e07e2d4237406e7cda
    role: context
  - path: history/records/chlorophyll-a/2026-12-10T053320Z-antigravity-curator-53404d.yaml
    sha256: 325700dfd448a888b2611f3dadcafc9d245a81b6540b9f4e0472d38b9c6fcd1d
    role: context
  - path: history/records/chlorophyll-b/2026-12-10T053326Z-antigravity-curator-d32909.yaml
    sha256: db34ac8e63bcb07e0e2f125cb4ac688715b977d6985abbfd372c2b98c1095487
    role: context
  - path: history/records/chlorophyll-c1/2026-12-10T062922Z-antigravity-curator-25aa50.yaml
    sha256: 80f1672a243cfabb3a760f37b5bf8451602ddfdd1afaf133bb813e36ef90fdf1
    role: context
  - path: history/records/chlorophyll-c2/2026-12-10T062927Z-antigravity-curator-3c98f9.yaml
    sha256: 291a4f38bd988cdea66f0283b2516101f14084331d8c3837e8ae22ac37ca81c5
    role: context
  - path: history/records/chlorophyll-d/2026-12-10T062911Z-antigravity-curator-c5f2b7.yaml
    sha256: 1759d91af20981dd5e7b34c24315ea8eb1c8c13da21ccf20ab8cfab1577691cf
    role: context
  - path: history/records/chlorophyll-f/2026-12-10T062917Z-antigravity-curator-2839eb.yaml
    sha256: d80464c377ec3b85395af1d0d8ba437ca95bd42088c596f72600dd4075509b86
    role: context
  - path: history/records/cob-i-alamin/2026-12-10T053449Z-antigravity-curator-492f83.yaml
    sha256: e8b79c7cbf75f8e7ef66fb5ef20ea5e1eefc52df92f4d033627f720e3b113b26
    role: context
  - path: history/records/cob-ii-alamin/2026-12-10T053443Z-antigravity-curator-c50031.yaml
    sha256: 2ec5f74dc4bced0ca40394e693bf8ac4f6cb55f2e87e9809e01695f943d79e59
    role: context
  - path: history/records/cob-iii-alamin/2026-12-10T062942Z-antigravity-curator-34a93f.yaml
    sha256: f79fffe47795ac4b840ac3bd9ce4096fd27acb79cc713bc760432ef0d5687772
    role: context
  - path: history/records/cob-iii-alamin/2026-12-10T065519Z-antigravity-curator-12469f.yaml
    sha256: 406a194de340eed279a7cfdfd0151624d3a49517c7ef342562f35b48b5bc620b
    role: context
  - path: history/records/cobalt-iii/2026-12-10T053056Z-antigravity-curator-9eabe8.yaml
    sha256: e0e6321105be5f7e459314dda4ce09b3181e3f06a649ab4be223c49321498f07
    role: context
  - path: history/records/coenzyme-b/2026-12-10T053636Z-antigravity-curator-da3433.yaml
    sha256: 1704c9bc12bd8982674ff090ef9835c96953c970ec8348bb4a59588fcb695a5d
    role: context
  - path: history/records/coenzyme-b/2026-12-10T063103Z-antigravity-curator-f8794a.yaml
    sha256: f90324d6e964f95c7f5251bbd7e23a2cea651e8f7a00cb07207f617813130175
    role: context
  - path: history/records/coenzyme-f420/2026-12-10T053641Z-antigravity-curator-274a18.yaml
    sha256: 35b53aea8b3236602dd1fd2f7343578d1048c5334abebfd6eae581001ae2722b
    role: context
  - path: history/records/coenzyme-f430/2026-12-10T053315Z-antigravity-curator-bc1852.yaml
    sha256: 1dc4d8ebdc330859e965f7b4c827625e1b49a5ac69fb8dc1dff241c7f262cb5a
    role: context
  - path: history/records/copper-i/2026-12-10T053051Z-antigravity-curator-bb9dcc.yaml
    sha256: 2ad2877f10bdf2b0d515b7d1cae43b7df3f0bf17d16dd4b58a655fdc779738f1
    role: context
  - path: history/records/copper-sulfur-4cu-s/2026-12-10T053157Z-antigravity-curator-547eb3.yaml
    sha256: 30795014532a7a1ca0c6810ce5dea6e32e91141fb65c63595b108c1812f7a66c
    role: context
  - path: history/records/dihydrogenvanadate/2026-12-10T053225Z-antigravity-curator-c50dfe.yaml
    sha256: 8ab8f5030b91993a21ace61b268008e00ecab2d9885666db5e26bcc99e3914ed
    role: context
  - path: history/records/dihydrogenvanadate/2026-12-10T062953Z-antigravity-curator-5c289c.yaml
    sha256: 5159a37a6a8986faf024b5d0f995b8df2ae361a1f72dda3f425b863c8f0dc50f
    role: context
  - path: history/records/dipyrromethane-cofactor/2026-12-10T053538Z-antigravity-curator-12c3b1.yaml
    sha256: 2be119187b54b11973ffa6e137587d20377839a26828d9bc8b82ac082248d247
    role: context
  - path: history/records/divinyl-chlorophyll-a/2026-12-10T053331Z-antigravity-curator-836e05.yaml
    sha256: 334c524a8be1c85ca6f0d3b1cc3414717e4c0c137ed3037acb6261a03b942f46
    role: context
  - path: history/records/divinyl-chlorophyll-b/2026-12-10T053337Z-antigravity-curator-8204dd.yaml
    sha256: b2ebb66d5fe1c8f1a5b81e6d24663ca6602cefa6609d4099f92f25d3e493c820
    role: context
  - path: history/records/dmrl-cofactor/2026-12-10T053701Z-antigravity-curator-353a51.yaml
    sha256: ddd9a703e772fe0c8fb29c85dc612ce798c6c64a59514442a011942815597c58
    role: context
  - path: history/records/echinenone/2026-12-10T053747Z-antigravity-curator-5f9ec8.yaml
    sha256: 70a9bcaba81ae17c790438e0d72764736afe07e17f944bca3d860c8ebc009197
    role: context
  - path: history/records/factor-iii-cobamide/2026-12-10T053438Z-antigravity-curator-796e9e.yaml
    sha256: 323994fe49f3a20c6b9df161169747613d980515144ca33c8986e6bcf6ff39a1
    role: context
  - path: history/records/fadh2/2026-12-10T062825Z-antigravity-curator-d38d11.yaml
    sha256: e8018a406d6f80bbedc18216161a66228d93143103de0588dde8cfa86b8c53b5
    role: context
  - path: history/records/fe-coproporphyrin-iii/2026-12-10T053247Z-antigravity-curator-f2f7b1.yaml
    sha256: 94cb2fcaa6f7f0c0edf9cdb8171c7a1c9c9cb41a32793fe6ed84b41f33a69ee9
    role: context
  - path: history/records/fe-coproporphyrin-iii/2026-12-10T063157Z-antigravity-curator-abde76.yaml
    sha256: b823bb68dc223e498c041cec069ad72ad54edadb860ee5fe3c80327a4b820e4c
    role: context
  - path: history/records/ferriheme-a/2026-12-10T053252Z-antigravity-curator-1423cd.yaml
    sha256: e3a395451121985b5237f0dbf0b010fa61380905474313dca610fa704e09a134
    role: context
  - path: history/records/ferriheme-b/2026-12-10T062846Z-antigravity-curator-c6db70.yaml
    sha256: 7db5ebd549794e21bab30c3b3a5f7262c6de33178c1d1f9a4b05903e1e9324e0
    role: context
  - path: history/records/ferroheme-a/2026-12-10T062841Z-antigravity-curator-4e85d6.yaml
    sha256: dc26d22d651e4de32a9e4812ee2bed9e7062a0d562cd40eb334de5514d842959
    role: context
  - path: history/records/ferroheme-b/2026-12-10T053231Z-antigravity-curator-cb541d.yaml
    sha256: fe82092d9a5593fc99b67c3bfec460a5c2a81fc107f75c934d4aa2cb0d5addfb
    role: context
  - path: history/records/ferroheme-c/2026-12-10T053236Z-antigravity-curator-d8d090.yaml
    sha256: 9aaf2aa55c813f19fc6f11cc27cbdc7c85b747af3d2f0ba4afca373a6066a14e
    role: context
  - path: history/records/ferroheme-c/2026-12-10T063004Z-antigravity-curator-a160b3.yaml
    sha256: dd59efb5a699ebdff44e393b23dcd842bbb2161c0a2ca66c25d6ac647bee13e7
    role: context
  - path: history/records/ferroheme-d1/2026-12-10T053309Z-antigravity-curator-6e39d6.yaml
    sha256: 6ff882a563c72169145a0e7b9abffad32d1fcb52517fb050855c25652b63f75e
    role: context
  - path: history/records/ferroheme-d1/2026-12-10T063031Z-antigravity-curator-89436b.yaml
    sha256: 10bf4bd38a4fd7bf3548ea46115a5e2b28f564cf655afb3286c28cc90327ea30
    role: context
  - path: history/records/ferroheme-o/2026-12-10T053258Z-antigravity-curator-2fe3f2.yaml
    sha256: 1fbc1b89aaa9884d7a403aa07c921fff15e66d9086fb7c0fcd18dfba458847e8
    role: context
  - path: history/records/fmn-l-threonine/2026-12-10T062835Z-antigravity-curator-cad6de.yaml
    sha256: 019868b5ec5f4467d04afd367f0f0705f8b46ba546234913b434d822a28a60a0
    role: context
  - path: history/records/fmnh2/2026-12-10T053511Z-antigravity-curator-84afe9.yaml
    sha256: 136482b6c880fa5c16c7dacd2d34425cc60e855566cf24efadaa58193fc06c3f
    role: context
  - path: history/records/fo-deazariboflavin/2026-12-10T053646Z-antigravity-curator-c29187.yaml
    sha256: d68db833db9789bcc084d2167fe33fa752f62dca03e33116446fada50abfca1d
    role: context
  - path: history/records/fo-deazariboflavin/2026-12-10T063108Z-antigravity-curator-e1a35c.yaml
    sha256: fb27ff85c991c6ea10692adc3784b8e51bb2eb9d1d3b35da8958052dd0310df1
    role: context
  - path: history/records/glutathione/2026-12-10T053707Z-antigravity-curator-460d87.yaml
    sha256: 5c15ad12ef1be3cf14510fff555fbc99658d189fafecb60c7a03bd64c9c4c372
    role: context
  - path: history/records/heme-d-cis-diol/2026-12-10T053304Z-antigravity-curator-2b2c96.yaml
    sha256: 3460138447a168ce55e9435e04404d8e3a711371618e79ccb69be17495ae8622
    role: context
  - path: history/records/heme-d-cis-diol/2026-12-10T063203Z-antigravity-curator-a551ac.yaml
    sha256: 732c2c591c81aa9b811dfafc1be9a5e106167482ba0da38805db410a0b11bade
    role: context
  - path: history/records/heme-d-gamma-spirolactone/2026-12-10T062851Z-antigravity-curator-672c89.yaml
    sha256: 3509c25f5e608943a284c9caf5d5ba42cead43d24eaa58880475c28ce5bae492
    role: context
  - path: history/records/iron-ii/2026-12-10T053024Z-antigravity-curator-8c70c4.yaml
    sha256: a34ee3f91474864414d360bed3ddbdcf4ad6b8086b4ce6878add4f284736d30a
    role: context
  - path: history/records/iron-iii/2026-12-10T053029Z-antigravity-curator-2fe1d1.yaml
    sha256: 6f1b4fb9a240bc2854b1bcf68f563ef33d55052f3bc6b7fa35f26bda69e6080d
    role: context
  - path: history/records/iron-iii/2026-12-10T062948Z-antigravity-curator-518fd6.yaml
    sha256: f34d3981442c58372af90f19929a3fe8252c1b28817e0f25d38b1c7808f75970
    role: context
  - path: history/records/iron-iron-cofactor/2026-12-10T053214Z-antigravity-curator-63050b.yaml
    sha256: 2869489203f3af6b3c1a55a0b82f6cca504e843fd6afc9e65eaf15f5faad90cf
    role: context
  - path: history/records/iron-molybdenum-cofactor/2026-12-10T053203Z-antigravity-curator-477815.yaml
    sha256: a8655ad09ec708db51a77288a6822b24811a95b7c28ddc6eb6d9ccde894c4aa6
    role: context
  - path: history/records/iron-sulfur-2fe-2s/2026-12-10T053124Z-antigravity-curator-d3ff2c.yaml
    sha256: 0bfd535043af70bfc548b7273780c9ecec727f0e83b561d865f11e317aafca86
    role: context
  - path: history/records/iron-sulfur-2fe-2s/2026-12-10T062959Z-antigravity-curator-605b4d.yaml
    sha256: 713326fa0e7e98e8c587e68a115a9a4c0e2922adcde6f756c08ed043df59205c
    role: context
  - path: history/records/iron-sulfur-3fe-4s/2026-12-10T053129Z-antigravity-curator-a90d10.yaml
    sha256: 69164b8e471e4026628ed7eda56e008c1c66dbaaa2eff18baa343bc18b9bf721
    role: context
  - path: history/records/iron-sulfur-4fe-4s/2026-12-10T053118Z-antigravity-curator-39ce25.yaml
    sha256: 82a61bde6b44f2614bf909f9725284ce65ea0755dd8e37ccffbc6baec7bfe086
    role: context
  - path: history/records/iron-sulfur-8fe-7s/2026-12-10T053135Z-antigravity-curator-e1a1e3.yaml
    sha256: ffdc94aa589762eb44224fc788dc920e8c879bc5de22e008b726f2733ee80338
    role: context
  - path: history/records/iron-sulfur-oxygen-4fe-2o-2s/2026-12-10T053140Z-antigravity-curator-607434.yaml
    sha256: c8f1adcb8e0e13acf791d83250da59d119bc30d4c2749a4e09e6bbe73e731234
    role: context
  - path: history/records/iron-vanadium-cofactor/2026-12-10T053208Z-antigravity-curator-4d3d06.yaml
    sha256: 3e025375ca04ddcbc6e391bfea71ab366139062c92dcf61b9ab7a8c7ff33c3a1
    role: context
  - path: history/records/l-ascorbic-acid/2026-12-10T053722Z-antigravity-curator-525445.yaml
    sha256: 3e8761dd366797f9f2c3ea560330b7fcb4ac29a2b825ea66bce89d9ff22cca2d
    role: context
  - path: history/records/l-ascorbic-acid/2026-12-10T063141Z-antigravity-curator-8713c3.yaml
    sha256: 0e85439116177a3836e2dc7be44784028911ce464f76d15784e516a3c8f4a525
    role: context
  - path: history/records/l-topaquinone/2026-12-10T053621Z-antigravity-curator-7f12ee.yaml
    sha256: 0394dad5b5b33a0bc0144fd36e3f7baa0cb6477a683e4e9b333b759e8e570cd8
    role: context
  - path: history/records/lanthanum/2026-12-10T053102Z-antigravity-curator-526a9a.yaml
    sha256: 55f2d065be32dae1c5fbe0634ea36747202e4ca91c358e6ebaea9c664c9e7346
    role: context
  - path: history/records/magnesium/2026-12-10T053018Z-antigravity-curator-ef9f29.yaml
    sha256: 03868bd5ae52728cc8888684f8301af2812e88ef807e00425e1f2909464ad97f
    role: context
  - path: history/records/menaquinone-7/2026-12-10T053732Z-antigravity-curator-6e0c23.yaml
    sha256: 915445574b387658cdf4cb047161d04a5b38d61abb6a1c8c9d45aab915781c28
    role: context
  - path: history/records/menaquinone-7/2026-12-10T063119Z-antigravity-curator-59ee84.yaml
    sha256: 92faad7ce5e359999d3a32196ed143db66b663c8e66884f0423f0f34438756c5
    role: context
  - path: history/records/methylcobalamin/2026-12-10T053432Z-antigravity-curator-e49167.yaml
    sha256: 785c01e23fbe5cb0473f706352b6f65cdf327c4b0730dbd62736521fd28010fa
    role: context
  - path: history/records/mio-cofactor/2026-12-10T053626Z-antigravity-curator-e1aad1.yaml
    sha256: ec9b4c8b6525004e73de557dff541ba048100bb5bc8329274949026b7119dc49
    role: context
  - path: history/records/mio-cofactor/2026-12-10T063058Z-antigravity-curator-40f0ab.yaml
    sha256: e70748c67b74c3b4797c2d2f29e675b8a0a07491ce4ff6b4da56410e9c8f4cd1
    role: context
  - path: history/records/mo-bis-mgd/2026-12-10T053347Z-antigravity-curator-7dcaf2.yaml
    sha256: ababda6b254cefecd89279b5e512150fcdf27062a7f615f6a5f571662d3070bb
    role: context
  - path: history/records/mo-mcd/2026-12-10T053359Z-antigravity-curator-1f19c7.yaml
    sha256: b13a748444e698078ce95c6f2a5638417ffb91ddc9f67399b714430f9b464941
    role: context
  - path: history/records/mo-mcd/2026-12-10T063042Z-antigravity-curator-cc0026.yaml
    sha256: d1f6ef200a3d21c05facf2cff40fa81b9b229b0f387a1cc97d33793856c189af
    role: context
  - path: history/records/mo-mgd/2026-12-10T053410Z-antigravity-curator-c73f37.yaml
    sha256: 817ce1cfaa15be52d8815c0ee132899d75e96e5be5aee5d3c88d73ad636f9eb5
    role: context
  - path: history/records/mo-molybdopterin-sulfurated/2026-12-10T062932Z-antigravity-curator-09243b.yaml
    sha256: 0e010dcae034217f131ada9163ced66c9116be5b154a7c193391ac30d9dc6dac
    role: context
  - path: history/records/mo-molybdopterin/2026-12-10T053353Z-antigravity-curator-40e3b7.yaml
    sha256: 140610c634c955645f925213c1e1ec8398d3fde8bff63af63428ff98dea040f6
    role: context
  - path: history/records/mo-se-mcd/2026-12-10T053404Z-antigravity-curator-b52c8f.yaml
    sha256: 2a0645b76a44e06f74821d6aefc130b6b2770e094ceef8a1bf1773a20212ddc4
    role: context
  - path: history/records/mo-se-mcd/2026-12-10T063020Z-antigravity-curator-1061f7.yaml
    sha256: 90111ae30ec1427eec529d484d25939d4ba388a221b65853d1f691fd5f5547e9
    role: context
  - path: history/records/mycothiol/2026-12-10T053712Z-antigravity-curator-a7aeaa.yaml
    sha256: aef1aa4628bf1e5b4bd3a6d46effa9e33597511bec77e5623fa92b633ca12755
    role: context
  - path: history/records/mycothiol/2026-12-10T063124Z-antigravity-curator-b4b728.yaml
    sha256: 48bbf86aecf7ddfcc11bf0e371dc4889f5e2284ba0b4b40e6870ce97014fe40e
    role: context
  - path: history/records/nadh/2026-12-10T053505Z-antigravity-curator-7660a9.yaml
    sha256: c79b88e7044230cc20449066e1ab49a21a01b8c6ccf2d5fbc95436bc91a6ce24
    role: context
  - path: history/records/nadp/2026-12-10T053454Z-antigravity-curator-da6053.yaml
    sha256: 0c11529ab8167fa3f0976f614eec91cfbfcb968cb0dc9533cd1bffcfa640c63b
    role: context
  - path: history/records/nadp/2026-12-10T063146Z-antigravity-curator-926e29.yaml
    sha256: 9dbabe5b7d095d4ab9b436415add9e29ab4ad0b79c3bfe72db2e284f1dd9d389
    role: context
  - path: history/records/nadph/2026-12-10T053500Z-antigravity-curator-3788d7.yaml
    sha256: 0e7bfc4ae5a1382b883ee37cb025a78c9fb27a4a83a73e4d069526bc81533e5d
    role: context
  - path: history/records/nadph/2026-12-10T063152Z-antigravity-curator-e2e589.yaml
    sha256: f109d87ec61126c463caed3acec0c75edbe3f996cfb2810420d616f53454d26f
    role: context
  - path: history/records/nickel-iron-sulfur-nife4s4/2026-12-10T053146Z-antigravity-curator-d649a7.yaml
    sha256: a05e469d4b4ea61658f7d75c207f5e5222de72d9941fd6f01f3ed45bb625a97d
    role: context
  - path: history/records/nickel-iron-sulfur-nife4s5/2026-12-10T053151Z-antigravity-curator-68422f.yaml
    sha256: b10535c4ef260b4367be043c20cfdf135100ff10c6b508209344ec31a0c04ea6
    role: context
  - path: history/records/nickel-pincer-nucleotide/2026-12-10T053219Z-antigravity-curator-cfbe86.yaml
    sha256: 011123be17150f0c9cb2dca65e4189187f70bc1102b9e0004599ef9499498af9
    role: context
  - path: history/records/pantetheine-4-phosphate/2026-12-10T053533Z-antigravity-curator-3c8f53.yaml
    sha256: 0026fb3ac3c71d8273f986aab0699368351cbe6596b801f353a88a2120d51c2c
    role: context
  - path: history/records/phylloquinone/2026-12-10T053737Z-antigravity-curator-46acfa.yaml
    sha256: 994ce8c5ffd1c70d36c40f6d3b287b7c03c2d7463d396c1f4573587a9e76a029
    role: context
  - path: history/records/phylloquinone/2026-12-10T063114Z-antigravity-curator-cb253c.yaml
    sha256: b7d349bd6c249a44b69e67167d18437755f0e60f574c37a6291b9b8683757813
    role: context
  - path: history/records/potassium/2026-12-10T053035Z-antigravity-curator-3e5642.yaml
    sha256: a74d004ec3d86a242e5dbdd856f93836c8dda4f52f4ec5be95b219dd7d3b0ea6
    role: context
  - path: history/records/premycofactocin/2026-12-10T053727Z-antigravity-curator-adf441.yaml
    sha256: 9606446d7f6ee9a465a630d93377f823c1629458f04f20f6f06802c510b8c062
    role: context
  - path: history/records/premycofactocin/2026-12-10T063015Z-antigravity-curator-2bdbc7.yaml
    sha256: 87a82e8d523d07dc30e16b3c39c710ab8c9918dc88b10d492137e3a897d31bd8
    role: context
  - path: history/records/prenyl-fmn/2026-12-10T053516Z-antigravity-curator-03fe0b.yaml
    sha256: 9fb043ec70a97322fa3b7ab3a3581d5609d4f4640acfcbb354da57bf095723c2
    role: context
  - path: history/records/prenyl-fmnh2/2026-12-10T062830Z-antigravity-curator-48e096.yaml
    sha256: 61aa68a2840ed1419ea42c8b390fa60e92444040821e820e3931f652d2da9470
    role: context
  - path: history/records/pyridoxamine-5-phosphate/2026-12-10T062820Z-antigravity-curator-1a76dc.yaml
    sha256: 4d05513889bee6acee893207c63d7c1b56d123fbd688f9682545d80a0d98b640
    role: context
  - path: history/records/pyrroloquinoline-quinol/2026-12-10T062937Z-antigravity-curator-aad9bc.yaml
    sha256: 920ee5aa9c764b8d3b541860b7d87dc0b6b3a9036a9a01abbccd75d163906e75
    role: context
  - path: history/records/pyrroloquinoline-quinol/2026-12-10T065513Z-antigravity-curator-97a5fa.yaml
    sha256: 82331663718db66441c1cb908382d26f3abc9b3559e459983f3a9ded04641d9a
    role: context
  - path: history/records/pyrroloquinoline-quinone/2026-12-10T053611Z-antigravity-curator-802eab.yaml
    sha256: 59b551b1a8bceae933c531fd52683271754a81952cb947988b5f518d3d825806
    role: context
  - path: history/records/pyruvoyl-cofactor/2026-12-10T053631Z-antigravity-curator-f78f90.yaml
    sha256: 4b8ac1bfe14304f1089d699dedaaf6d56c741d2cfbddf536c2b50382295b377a
    role: context
  - path: history/records/r-lipoic-acid/2026-12-10T053527Z-antigravity-curator-97335f.yaml
    sha256: e45ed90f72a1b9faed1c1418f56795e5a3451584987b093e7d1824983d2f5b74
    role: context
  - path: history/records/riboflavin/2026-12-10T054042Z-antigravity-curator-ca5717.yaml
    sha256: 5145575fa0bd0d0046fbf7b85b92d3df674d30c347e268d0daf9ac12b6f2d7b8
    role: context
  - path: history/records/s-adenosyl-l-methionine/2026-12-10T053544Z-antigravity-curator-b8fbfc.yaml
    sha256: d4c5267455acbc7a483738611886841a5b17e5814098c0175ee05dfd463f20f0
    role: context
  - path: history/records/siroheme/2026-12-10T053242Z-antigravity-curator-9709e4.yaml
    sha256: 604bc4ef50d6ad8977a66bf0686382bcfc7e056298375298b9d08420366edbfb
    role: context
  - path: history/records/sodium/2026-12-10T053045Z-antigravity-curator-9eab16.yaml
    sha256: e48a565d7bfd23fd915bfff8a6ebc8436fc1dc365710a2d835da7a39a7ea6ade
    role: context
  - path: history/records/tetrahydrobiopterin/2026-12-10T053600Z-antigravity-curator-10b0fd.yaml
    sha256: f904e943872a355122d58fa512d66dfa2f5e98a82ca07e0cd81fe2b4659ce31f
    role: context
  - path: history/records/tetrahydrofolate/2026-12-10T053549Z-antigravity-curator-0466b4.yaml
    sha256: 47cb2b755488488ef89b3b767ba55e98ba3ed4178aff7bd5ffee516f43b1414c
    role: context
  - path: history/records/tetrahydromonapterin/2026-12-10T053605Z-antigravity-curator-96f879.yaml
    sha256: 955fc154fa728d2acbc07a0f111ad9f38c0ada25059b037a327760ce9d6d4d52
    role: context
  - path: history/records/tetrahydromonapterin/2026-12-10T063136Z-antigravity-curator-cffb12.yaml
    sha256: 18c3b6eb1132a0a625ead664323f0baed4e42cce3db993d0e402ed37f907bc65
    role: context
  - path: history/records/ttq-cofactor/2026-12-10T053616Z-antigravity-curator-d12a09.yaml
    sha256: c19a93527e1316b20f832d5c1f40d552cb741e6149125da1ae270bc67ffb3418
    role: context
  - path: history/records/ttq-cofactor/2026-12-10T063052Z-antigravity-curator-f709e5.yaml
    sha256: 3178af2533a15ed02ad7bb5af01b4aac69873d3c60cde095da7c9b01c25763d1
    role: context
  - path: history/records/w-bis-mgd/2026-12-10T053416Z-antigravity-curator-9888a7.yaml
    sha256: beb92d8fb989cbc5e5f4598c37495ae9c030d3fc3b54bc4939f814c8940cd483
    role: context
  - path: history/records/zeaxanthin/2026-12-10T053757Z-antigravity-curator-65f0c0.yaml
    sha256: 398f09cd9543f3b028a49ee0e80bafbf59c9051530b3c1b46be98e40166816d0
    role: context
  - path: justfile
    sha256: e07f38ae249dcc6043ea62727a594916d4534da28df9565aece7d3f315a7e761
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: 0714d6d23acda08f70e4292799be5ec65946c92fc1ca786dc4d89053e17f9ceb
    role: context
  - path: src/cofactormech/seed_audit.py
    sha256: d33a364c324599f1979210d2ad9033658509b9822e5cf32ae283874be983d747
    role: context
  - path: src/cofactormech/validate.py
    sha256: 03d3e0431647fbadda026eb6d7cd61343a26d4ca787cd465f180e1a576946500
    role: context
  - path: tests/test_seed_evidence.py
    sha256: a8600223a635e4400f8d43c9a02dd12ac91b66bc994fe6c346cd0f81a74b76af
    role: context
scope:
  description: All 101 newly curated microbiology-domain CofactorRecord files plus
    all 11 newly promoted/updated curation/mim_candidates.tsv candidate rows (112
    targets), audited alongside the complete 115-record corpus, 146 append-only history
    sidecars, 633 seed_sources.json projections, data/provenance/README.md, and seed_audit.py
    regression control.
  selection: Every CofactorRecord added and every curation/mim_candidates.tsv row
    promoted or updated in the 2026-12-10 microbiology expansion batch at exact commit
    c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2; no sampling.
  coverage: full
  population_size: 112
  reviewed_target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
targets:
- target_id: CofactorMech:3-hydroxyechinenone
  path: data/cofactors/3-hydroxyechinenone.yaml
  label: 3'-hydroxyechinenone (CHEBI:80214)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/3-hydroxyechinenone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:5-10-methylenetetrahydrofolate
  path: data/cofactors/5-10-methylenetetrahydrofolate.yaml
  label: (6R)-5,10-methylenetetrahydrofolic acid (CHEBI:1989)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/5-10-methylenetetrahydrofolate.yaml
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
- target_id: CofactorMech:adenosylcobalamin
  path: data/cofactors/adenosylcobalamin.yaml
  label: adenosylcobalamin (cobamamide) (CHEBI:18408)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/adenosylcobalamin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:bacillithiol
  path: data/cofactors/bacillithiol.yaml
  label: bacillithiol (CHEBI:61338)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bacillithiol.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:bacteriochlorophyll-a
  path: data/cofactors/bacteriochlorophyll-a.yaml
  label: bacteriochlorophyll a (CHEBI:30033)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bacteriochlorophyll-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:bacteriochlorophyll-b
  path: data/cofactors/bacteriochlorophyll-b.yaml
  label: (7R,8Z)-bacteriochlorophyll b (CHEBI:30034)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bacteriochlorophyll-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:beta-carotene
  path: data/cofactors/beta-carotene.yaml
  label: beta-carotene (CHEBI:17579)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/beta-carotene.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:bis-molybdopterin-tungsten
  path: data/cofactors/bis-molybdopterin-tungsten.yaml
  label: bis(molybdopterin)tungsten cofactor (CHEBI:30402)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/bis-molybdopterin-tungsten.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cadmium
  path: data/cofactors/cadmium.yaml
  label: cadmium(2+) (CHEBI:48775)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cadmium.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:calcium
  path: data/cofactors/calcium.yaml
  label: calcium(2+) (CHEBI:29108)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/calcium.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cerium
  path: data/cofactors/cerium.yaml
  label: cerium(3+) (CHEBI:48782)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cerium.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-a-prime
  path: data/cofactors/chlorophyll-a-prime.yaml
  label: chlorophyll a' (CHEBI:189419)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-a-prime.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-a
  path: data/cofactors/chlorophyll-a.yaml
  label: chlorophyll a (CHEBI:18230)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-b
  path: data/cofactors/chlorophyll-b.yaml
  label: chlorophyll b (CHEBI:27888)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-c1
  path: data/cofactors/chlorophyll-c1.yaml
  label: chlorophyll c1 (CHEBI:38202)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-c1.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-c2
  path: data/cofactors/chlorophyll-c2.yaml
  label: chlorophyll c2 (CHEBI:38203)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-c2.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-d
  path: data/cofactors/chlorophyll-d.yaml
  label: chlorophyll d (CHEBI:38199)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-d.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:chlorophyll-f
  path: data/cofactors/chlorophyll-f.yaml
  label: chlorophyll f (CHEBI:61290)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/chlorophyll-f.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cob-i-alamin
  path: data/cofactors/cob-i-alamin.yaml
  label: cob(I)alamin (CHEBI:15982)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cob-i-alamin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cob-ii-alamin
  path: data/cofactors/cob-ii-alamin.yaml
  label: cob(II)alamin (CHEBI:16304)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cob-ii-alamin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cob-iii-alamin
  path: data/cofactors/cob-iii-alamin.yaml
  label: cob(III)alamin (CHEBI:28911)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cob-iii-alamin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:cobalt-iii
  path: data/cofactors/cobalt-iii.yaml
  label: cobalt(3+) (CHEBI:49415)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cobalt-iii.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:coenzyme-b
  path: data/cofactors/coenzyme-b.yaml
  label: coenzyme B (CHEBI:28890)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/coenzyme-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:coenzyme-f420
  path: data/cofactors/coenzyme-f420.yaml
  label: coenzyme F420 (CHEBI:133980)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/coenzyme-f420.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:coenzyme-f430
  path: data/cofactors/coenzyme-f430.yaml
  label: coenzyme F430 (CHEBI:28265)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/coenzyme-f430.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:copper-i
  path: data/cofactors/copper-i.yaml
  label: copper(1+) (CHEBI:49552)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/copper-i.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:copper-sulfur-4cu-s
  path: data/cofactors/copper-sulfur-4cu-s.yaml
  label: '[4Cu-S] CuZ cluster (CHEBI:33730)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/copper-sulfur-4cu-s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:dihydrogenvanadate
  path: data/cofactors/dihydrogenvanadate.yaml
  label: dihydrogenvanadate (CHEBI:35169)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/dihydrogenvanadate.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:dipyrromethane-cofactor
  path: data/cofactors/dipyrromethane-cofactor.yaml
  label: dipyrromethane cofactor (CHEBI:42121)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/dipyrromethane-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:divinyl-chlorophyll-a
  path: data/cofactors/divinyl-chlorophyll-a.yaml
  label: divinyl chlorophyll a (CHEBI:73113)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/divinyl-chlorophyll-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:divinyl-chlorophyll-b
  path: data/cofactors/divinyl-chlorophyll-b.yaml
  label: divinyl chlorophyll b (CHEBI:73115)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/divinyl-chlorophyll-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:dmrl-cofactor
  path: data/cofactors/dmrl-cofactor.yaml
  label: 6,7-dimethyl-8-(1-D-ribityl)lumazine (DMRL) (CHEBI:17601)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/dmrl-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:echinenone
  path: data/cofactors/echinenone.yaml
  label: echinenone (CHEBI:4746)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/echinenone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:factor-iii-cobamide
  path: data/cofactors/factor-iii-cobamide.yaml
  label: 5-hydroxybenzimidazolylcob(I)amide (Factor III) (CHEBI:17679)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/factor-iii-cobamide.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:fadh2
  path: data/cofactors/fadh2.yaml
  label: FADH2 (CHEBI:17877)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fadh2.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:fe-coproporphyrin-iii
  path: data/cofactors/fe-coproporphyrin-iii.yaml
  label: Fe-coproporphyrin III (CHEBI:60454)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fe-coproporphyrin-iii.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferriheme-a
  path: data/cofactors/ferriheme-a.yaml
  label: ferriheme a (CHEBI:36183)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferriheme-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferriheme-b
  path: data/cofactors/ferriheme-b.yaml
  label: ferriheme b (CHEBI:36144)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferriheme-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferroheme-a
  path: data/cofactors/ferroheme-a.yaml
  label: ferroheme a (CHEBI:36163)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-a.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferroheme-b
  path: data/cofactors/ferroheme-b.yaml
  label: ferroheme b (CHEBI:17627)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-b.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferroheme-c
  path: data/cofactors/ferroheme-c.yaml
  label: ferroheme c (CHEBI:60562)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-c.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferroheme-d1
  path: data/cofactors/ferroheme-d1.yaml
  label: ferroheme d1 (CHEBI:61147)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-d1.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ferroheme-o
  path: data/cofactors/ferroheme-o.yaml
  label: ferroheme o (CHEBI:36301)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-o.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:fmn-l-threonine
  path: data/cofactors/fmn-l-threonine.yaml
  label: FMN-L-threonine (CHEBI:74347)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fmn-l-threonine.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:fmnh2
  path: data/cofactors/fmnh2.yaml
  label: FMNH2 (CHEBI:16048)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fmnh2.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:fo-deazariboflavin
  path: data/cofactors/fo-deazariboflavin.yaml
  label: 7,8-didemethyl-8-hydroxy-5-deazariboflavin (FO) (CHEBI:43034)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fo-deazariboflavin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:glutathione
  path: data/cofactors/glutathione.yaml
  label: glutathione (CHEBI:16856)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/glutathione.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:heme-d-cis-diol
  path: data/cofactors/heme-d-cis-diol.yaml
  label: heme d cis-diol (CHEBI:62811)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/heme-d-cis-diol.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:heme-d-gamma-spirolactone
  path: data/cofactors/heme-d-gamma-spirolactone.yaml
  label: cis-heme d hydroxychlorin gamma-spirolactone (CHEBI:47459)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/heme-d-gamma-spirolactone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-ii
  path: data/cofactors/iron-ii.yaml
  label: iron(2+) (CHEBI:29033)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-ii.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-iii
  path: data/cofactors/iron-iii.yaml
  label: iron(3+) (CHEBI:29034)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-iii.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-iron-cofactor
  path: data/cofactors/iron-iron-cofactor.yaml
  label: iron-iron cofactor (FeFeco) (CHEBI:60504)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-iron-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-molybdenum-cofactor
  path: data/cofactors/iron-molybdenum-cofactor.yaml
  label: iron-molybdenum cofactor (FeMoco) (CHEBI:30409)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-molybdenum-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-sulfur-2fe-2s
  path: data/cofactors/iron-sulfur-2fe-2s.yaml
  label: '[2Fe-2S] cluster (CHEBI:190135)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-2fe-2s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-sulfur-3fe-4s
  path: data/cofactors/iron-sulfur-3fe-4s.yaml
  label: '[3Fe-4S] cluster (CHEBI:21137)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-3fe-4s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-sulfur-4fe-4s
  path: data/cofactors/iron-sulfur-4fe-4s.yaml
  label: '[4Fe-4S] cluster (CHEBI:49883)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-4fe-4s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-sulfur-8fe-7s
  path: data/cofactors/iron-sulfur-8fe-7s.yaml
  label: '[8Fe-7S] P-cluster (CHEBI:21143)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-8fe-7s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  label: '[4Fe-2O-2S] hybrid cluster (CHEBI:60519)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:iron-vanadium-cofactor
  path: data/cofactors/iron-vanadium-cofactor.yaml
  label: iron-vanadium cofactor (FeVco) (CHEBI:60357)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-vanadium-cofactor.yaml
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
- target_id: CofactorMech:l-topaquinone
  path: data/cofactors/l-topaquinone.yaml
  label: L-topaquinone (TPQ) residue (CHEBI:46045)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/l-topaquinone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:lanthanum
  path: data/cofactors/lanthanum.yaml
  label: lanthanum(3+) (CHEBI:49701)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/lanthanum.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:magnesium
  path: data/cofactors/magnesium.yaml
  label: magnesium(2+) (CHEBI:18420)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/magnesium.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:menaquinone-7
  path: data/cofactors/menaquinone-7.yaml
  label: menaquinone-7 (CHEBI:44245)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/menaquinone-7.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:methylcobalamin
  path: data/cofactors/methylcobalamin.yaml
  label: methylcobalamin (CHEBI:28115)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/methylcobalamin.yaml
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
- target_id: CofactorMech:mo-bis-mgd
  path: data/cofactors/mo-bis-mgd.yaml
  label: Mo(=O)-bis(molybdopterin guanine dinucleotide) (CHEBI:22894)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-bis-mgd.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mo-mcd
  path: data/cofactors/mo-mcd.yaml
  label: Mo(VI)-molybdopterin cytosine dinucleotide (CHEBI:71353)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-mcd.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mo-mgd
  path: data/cofactors/mo-mgd.yaml
  label: Mo(VI)-molybdopterin guanine dinucleotide (CHEBI:71343)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-mgd.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mo-molybdopterin-sulfurated
  path: data/cofactors/mo-molybdopterin-sulfurated.yaml
  label: Mo(VI)(=O)(=S)(OH)-molybdopterin cofactor (CHEBI:83233)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-molybdopterin-sulfurated.yaml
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
- target_id: CofactorMech:mo-se-mcd
  path: data/cofactors/mo-se-mcd.yaml
  label: Mo(VI)-oxido Se-molybdopterin cytosine dinucleotide(4-) (CHEBI:73094)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-se-mcd.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:mycothiol
  path: data/cofactors/mycothiol.yaml
  label: mycothiol (CHEBI:16768)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mycothiol.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nadh
  path: data/cofactors/nadh.yaml
  label: NADH (CHEBI:16908)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nadh.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nadp
  path: data/cofactors/nadp.yaml
  label: NADP(+) (CHEBI:18009)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nadp.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nadph
  path: data/cofactors/nadph.yaml
  label: NADPH (CHEBI:16474)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nadph.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nickel-iron-sulfur-nife4s4
  path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
  label: '[Ni-4Fe-4S] cluster (CHEBI:47739)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nickel-iron-sulfur-nife4s5
  path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
  label: '[Ni-4Fe-5S] cluster (CHEBI:177874)'
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:nickel-pincer-nucleotide
  path: data/cofactors/nickel-pincer-nucleotide.yaml
  label: nickel pincer nucleotide (NPN) (CHEBI:137399)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel-pincer-nucleotide.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:pantetheine-4-phosphate
  path: data/cofactors/pantetheine-4-phosphate.yaml
  label: pantetheine 4'-phosphate (CHEBI:16858)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pantetheine-4-phosphate.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:phylloquinone
  path: data/cofactors/phylloquinone.yaml
  label: phylloquinone (vitamin K1) (CHEBI:18067)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/phylloquinone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:potassium
  path: data/cofactors/potassium.yaml
  label: potassium(1+) (CHEBI:29103)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/potassium.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:premycofactocin
  path: data/cofactors/premycofactocin.yaml
  label: premycofactocin (CHEBI:150862)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/premycofactocin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:prenyl-fmn
  path: data/cofactors/prenyl-fmn.yaml
  label: prenyl-FMN (CHEBI:87749)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/prenyl-fmn.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:prenyl-fmnh2
  path: data/cofactors/prenyl-fmnh2.yaml
  label: prenyl-FMNH2 (CHEBI:87531)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/prenyl-fmnh2.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:pyridoxamine-5-phosphate
  path: data/cofactors/pyridoxamine-5-phosphate.yaml
  label: pyridoxamine 5'-phosphate (CHEBI:18335)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyridoxamine-5-phosphate.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:pyrroloquinoline-quinol
  path: data/cofactors/pyrroloquinoline-quinol.yaml
  label: pyrroloquinoline quinol (CHEBI:18356)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyrroloquinoline-quinol.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:pyrroloquinoline-quinone
  path: data/cofactors/pyrroloquinoline-quinone.yaml
  label: pyrroloquinoline quinone (PQQ) (CHEBI:18315)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyrroloquinoline-quinone.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:pyruvoyl-cofactor
  path: data/cofactors/pyruvoyl-cofactor.yaml
  label: pyruvate (covalent pyruvoyl prosthetic group) (CHEBI:15361)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyruvoyl-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:r-lipoic-acid
  path: data/cofactors/r-lipoic-acid.yaml
  label: (R)-lipoic acid (CHEBI:30314)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/r-lipoic-acid.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:riboflavin
  path: data/cofactors/riboflavin.yaml
  label: riboflavin (CHEBI:17015)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/riboflavin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:s-adenosyl-l-methionine
  path: data/cofactors/s-adenosyl-l-methionine.yaml
  label: S-adenosyl-L-methionine zwitterion (CHEBI:59789)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/s-adenosyl-l-methionine.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:siroheme
  path: data/cofactors/siroheme.yaml
  label: siroheme (CHEBI:28599)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/siroheme.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:sodium
  path: data/cofactors/sodium.yaml
  label: sodium(1+) (CHEBI:29101)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/sodium.yaml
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
- target_id: CofactorMech:tetrahydrofolate
  path: data/cofactors/tetrahydrofolate.yaml
  label: (6S)-5,6,7,8-tetrahydrofolic acid (CHEBI:15635)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydrofolate.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:tetrahydromonapterin
  path: data/cofactors/tetrahydromonapterin.yaml
  label: tetrahydromonapterin (CHEBI:71177)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/tetrahydromonapterin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:ttq-cofactor
  path: data/cofactors/ttq-cofactor.yaml
  label: tryptophan tryptophylquinone (TTQ) cofactor (CHEBI:134061)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ttq-cofactor.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:w-bis-mgd
  path: data/cofactors/w-bis-mgd.yaml
  label: oxotungsten-bis(molybdopterin guanine dinucleotide) (CHEBI:61128)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/w-bis-mgd.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: CofactorMech:zeaxanthin
  path: data/cofactors/zeaxanthin.yaml
  label: zeaxanthin (CHEBI:27547)
  record_class: CofactorRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/zeaxanthin.yaml
    role: authored_record
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-3d0d09563c316e26
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Cucl.yaml
  label: MIM candidate data/ingredients/mapped/Cucl.yaml -> CofactorMech:copper-i
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-3aed449d9b4200ac
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Diammonium_molybdate.yaml
  label: MIM candidate data/ingredients/mapped/Diammonium_molybdate.yaml -> CofactorMech:mo-molybdopterin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-efa8f3ce848e6134
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Fe_Nh42_So42_X_7_H2o.yaml
  label: MIM candidate data/ingredients/mapped/Fe_Nh42_So42_X_7_H2o.yaml -> CofactorMech:iron-ii
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-6dfe51b0035d8b37
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/L-ascorbic_Acid.yaml
  label: MIM candidate data/ingredients/mapped/L-ascorbic_Acid.yaml -> CofactorMech:l-ascorbic-acid
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-1460ff9880c39741
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Na-ascorbate.yaml
  label: MIM candidate data/ingredients/mapped/Na-ascorbate.yaml -> CofactorMech:l-ascorbic-acid
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-fa80b058812c8549
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Na2moo4.yaml
  label: MIM candidate data/ingredients/mapped/Na2moo4.yaml -> CofactorMech:mo-molybdopterin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-37e19515a9bf6799
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Na2moo42h2o.yaml
  label: MIM candidate data/ingredients/mapped/Na2moo42h2o.yaml -> CofactorMech:mo-molybdopterin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-80c090c120505e67
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Na2moo4_X_2_H2o.yaml
  label: MIM candidate data/ingredients/mapped/Na2moo4_X_2_H2o.yaml -> CofactorMech:mo-molybdopterin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-d41203d614779c47
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Na2moo4_X_7_H2o.yaml
  label: MIM candidate data/ingredients/mapped/Na2moo4_X_7_H2o.yaml -> CofactorMech:mo-molybdopterin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-59776f859c41300d
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Riboflavin.yaml
  label: MIM candidate data/ingredients/mapped/Riboflavin.yaml -> CofactorMech:fmn|CofactorMech:riboflavin
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
- target_id: candidate-f9ecdfe63885336a
  path: curation/mim_candidates.tsv
  selector: source_path=data/ingredients/mapped/Vitamin_K1.yaml
  label: MIM candidate data/ingredients/mapped/Vitamin_K1.yaml -> CofactorMech:phylloquinone
  record_class: MimCandidateRow
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: curation/mim_candidates.tsv
    role: maintained_candidate_ledger
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: provenance_projection_index
checks:
- check_id: just-check
  name: Full native lint, LinkML validation, seed audit, and pytest suite
  status: passed
  required: true
  summary: Passed ruff lint, LinkML schema/record/history validation (115 records,
    146 sidecars), offline seed_audit (162 candidates, 39 supplier links, 633 projections),
    and pytest (221 passed, 3 skipped empty command-contract cases).
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
  command: just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
  - ev-seed-sources
  - ev-mim-ledger
- check_id: just-check-vendored
  name: Governed vendored artifact synchronization check
  status: passed
  required: true
  summary: Confirmed all 22 governed artifacts match the immutable pinned claw revision
    in scripts/.vendored_canon_ref without local edits.
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-gate-checks
- check_id: m1-mutation-check
  name: Fresh-process mutation check for M1 ChEBI database_accessions audit fix
  status: passed
  required: true
  summary: Confirmed test_spurious_chebi_database_accessions_citation_on_pathway_link_rejected
    passes with fix, fails (DID NOT RAISE ValueError) in a fresh Python process when
    seed_audit.py lines 122-141 are reverted, and passes after restore.
  target_ids:
  - CofactorMech:iron-iii
  command: uv run --locked python .temp/microbio-cofactors-20261210/run_mutation_check.py
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-seed-audit-fix
- check_id: independent-adversarial-rereview
  name: Independent read-only adversarial scientific and provenance audit (Rounds
    1-3)
  status: passed
  required: true
  summary: Independent read-only adversarial review subagents verified all 101 new
    records, 131 new sidecars, 608 corpus evidence items, 111 UniProt citations, 11
    promoted MIM links, and exact README/provenance accounting, reaching pass_with_limitations
    with 0 open Blocker/Major/Minor findings after remediation.
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
  command: Read-only adversarial scientific verification (subagents 4a61c901-efc5-4c05-a126-f4c2a00a6134
    and 40a08017-3981-4fae-b2f9-612a00649b70)
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-provenance-readme
  - ev-prior-seed-baseline
evidence:
- evidence_id: ev-seed-sources
  kind: database
  reference: data/provenance/seed_sources.json@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  locator: $.sources (633 retained projections)
  accessed_at: '2026-12-10T07:05:21Z'
  support: supports
  summary: Retains 633 CC-BY-4.0 factual projections (162 MIM, 280 ChEBI, 39 PathwayMech,
    57 PTM, 94 UniProtKB with organism.lineage, 1 UniProt keyword KW-0788) with exact
    original-source SHA-256 digests verified against raw local caches.
  snapshot_sha256: 3c103ff422eaf21729d263dc28557bc74aefc82e4695fc58abbebe25bf75ed16
- evidence_id: ev-provenance-readme
  kind: record_content
  reference: data/provenance/README.md@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  locator: sections Current corpus summary and Microbiology-domain expansion (2026-12-10)
  accessed_at: '2026-12-10T07:05:21Z'
  support: supports
  summary: Documents bounded 5-source microbiology frontier, 115-record corpus totals
    (14 initial seed + 101 new), 146 append-only sidecars, 633 projections, Markush/alarmone/precursor
    exclusion policy, and exact 122 = 84 + 38 Swiss-Prot accounting (14+8+2+3+1+1+9
    = 38).
  snapshot_sha256: a9e94b24a5465fdc258ad32dc649bec2488b2e022ade3d5d0dcaee9d84b56d3a
  search_scope: Bounded across MIM commit 0529fc6bc065bfa04aba0aed234f6b0cfad6a142
    (162 current-role rows), PathwayMech commit 9584009d49579267233124f4a1057b9425a007d9
    (282 pathways), ProteinTraitsMech commit 8d08b33cfbee1e9d1c2fdb2211b82b49dd0c8b1f
    (287 cofactor_requirement + 5,957 EC records), ChEBI direct has_role (23357/23354/26348/24430)
    + recursive is_a depth <= 2 sweep (227 descendants, 138 initially uncovered),
    and all 122 reviewed Swiss-Prot cofactors across all life. Ignored/hidden files
    included in absence searches.
- evidence_id: ev-mim-ledger
  kind: record_content
  reference: curation/mim_candidates.tsv@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  locator: 162 current-role MIM candidate rows (11 rows promoted/updated in this batch)
  accessed_at: '2026-12-10T07:05:21Z'
  support: supports
  summary: Verified 1:1 agreement between curation/mim_candidates.tsv (39 curated
    supplier/precursor links across 38 unique paths; 124 explicitly deferred) and
    PROVISIONAL MediaIngredientMech related_records with unbroken ChEBI composition/conjugate
    and MetaCyc:PWY-6823 precursor chains.
  snapshot_sha256: 3bcb98cd905e366c61cb8e2d4bb757a30549254a1b192eb5fd978b52ad5c8158
- evidence_id: ev-uniprot-audit
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/
  locator: All 111 UniProt EvidenceItems and 94 UniProtKB projections in data/provenance/seed_sources.json
  accessed_at: '2026-12-10T06:58:00Z'
  support: supports
  summary: Independent line-by-line audit of all 111 UniProt EvidenceItems against
    both seed_sources.json and raw UniProt JSONs confirmed 0 ECO-to-PMID misattributions,
    0 residue-position/amino-acid errors, 94/94 organism.lineage retention (93 Bacteria/Archaea/Fungi,
    1 Haptophyta microalga Q39709, 0 metazoan/land-plant exemplars), and 100% raw-byte
    SHA-256 parity.
- evidence_id: ev-chebi-audit
  kind: database
  reference: https://www.ebi.ac.uk/chebi/
  locator: All 115 primary chemical_ids and 280 ChEBI projections in data/provenance/seed_sources.json
  accessed_at: '2026-12-10T06:58:00Z'
  support: supports
  summary: Verified every primary chemical_id has a valid ChEBI cofactor/coenzyme/prosthetic-group
    role (CHEBI:23357/23354/26348), 0 duplicate chemical_ids, 0 conjugate-cluster
    collisions, 0 Markush variable-alkyl R-group entries, and verified conjugate-series
    ontology paths for every CONJUGATE_FORM_* link.
- evidence_id: ev-seed-audit-fix
  kind: validation
  reference: src/cofactormech/seed_audit.py@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  locator: lines 122-141 and tests/test_seed_evidence.py lines 113-129
  accessed_at: '2026-12-10T07:05:21Z'
  support: supports
  summary: Added ChEBI /database_accessions chemical-endpoint alias verification in
    seed_audit.py to prevent M1-style enzyme-complex MetaCyc xref fabrication; verified
    via corruption test and fresh-process mutation check showing reverting the fix
    makes the test fail (DID NOT RAISE ValueError).
  snapshot_sha256: d33a364c324599f1979210d2ad9033658509b9822e5cf32ae283874be983d747
- evidence_id: ev-gate-checks
  kind: validation
  reference: tests/test_seed_evidence.py@c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2
  locator: just check (221 passed, 3 skipped) and just check-vendored (22/22 governed
    artifacts)
  accessed_at: '2026-12-10T07:05:21Z'
  support: supports
  summary: 'Full repository gate suite passed cleanly on exact reviewed tree: ruff
    check, cofactormech validate (115 records, 146 append-only sidecars), cofactormech.seed_audit
    (115 records, 162 candidates, 39 supplier links, 633 projections), pytest (221
    passed, 3 skipped), and check_vendored_sync.sh (22/22 OK).'
  snapshot_sha256: a8600223a635e4400f8d43c9a02dd12ac91b66bc994fe6c346cd0f81a74b76af
- evidence_id: ev-prior-seed-baseline
  kind: prior_review
  reference: reviews/structured/20261109T015221Z-cofactor-seed-independent-review/review.yaml
  locator: source.inputs SHA-256 digests for original 14 seed records and 15 sidecars
  accessed_at: '2026-12-10T06:58:00Z'
  support: context_only
  summary: Confirmed all 14 original 2026-11-08 seed records and all 15 original history
    sidecars remain 100% byte-identical to their hashes recorded in the initial seed
    independent review.
assessments:
- assessment_id: identity-and-speciation-all-101
  area: identity
  topic: Chemical identity, ChEBI cofactor roles, conjugate disjointness, and Markush
    boundary
  outcome: supported
  summary: All 101 newly curated microbial cofactor records ground to unique, defined
    ChEBI chemical entities carrying explicit CHEBI:23357/23354/26348 roles, with
    zero duplicate chemical_ids, zero conjugate-cluster collisions across the 115-record
    corpus, and zero Markush alkyl-homologue classes after excluding CHEBI:60197 and
    CHEBI:189438.
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  evidence_ids:
  - ev-chebi-audit
  - ev-seed-sources
  - ev-provenance-readme
  metrics:
  - name: newly_curated_microbial_cofactors
    value: 101.0
    unit: records
    definition: Newly added microbiology-domain CofactorRecord files verified at this
      commit (expanding corpus from 14 to 115).
    denominator: 115
  - name: swissprot_cofactor_coverage
    value: 84.0
    unit: chebi_entities
    definition: Distinct Swiss-Prot cofactors across all life covered by the 115 curated
      CofactorMech records and their verified ChEBI conjugate series; remaining 38
      are explicitly partitioned in data/provenance/README.md.
    denominator: 122
- assessment_id: metal-ion-cohort
  area: evidence
  topic: Microbial metal-ion cofactors and in vitro substitution scoping
  outcome: supported
  summary: All 11 newly added metal ions (Mg2+, Fe2+, Fe3+, K+, Ca2+, Na+, Cu+, Co3+,
    La3+, Ce3+, Cd2+) have verified ChEBI roles and microbial UniProt/PTM/PathwayMech
    evidence; cadmium (P0AF18, P51015), sodium (P04072), potassium (G3XD94), and cerium
    (I0JWN7) retain verbatim UniProt COFACTOR note excerpts and explicit physiological
    vs in vitro scope caveats, and iron-iii M1 has been fixed and regression-tested.
  target_ids:
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:cobalt-iii
  - CofactorMech:copper-i
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:potassium
  - CofactorMech:sodium
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-audit-fix
  - ev-seed-sources
- assessment_id: cluster-and-metalloid-cohort
  area: evidence
  topic: Iron-sulfur, heterometallic, vanadate, and nickel-pincer clusters
  outcome: supported
  summary: All 13 cluster and metalloid cofactors carry verified ChEBI cofactor roles
    and microbial Swiss-Prot/PTM/PathwayMech support, with exact ECO:0000269 vs ECO:0000305
    PMID separation confirmed on dihydrogenvanadate (P49053) and iron-sulfur-2fe-2s
    (B5ZZ34) and upstream ChEBI legacy interstitial-N formula quirks disclosed honestly
    on FeFeco/FeVco.
  target_ids:
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-sources
- assessment_id: tetrapyrrole-cohort
  area: evidence
  topic: Microbial hemes, siroheme, F430, chlorophylls, and bacteriochlorophylls
  outcome: supported
  summary: All 23 newly added tetrapyrrole cofactors have verified ChEBI identity,
    distinct redox/isomer boundaries (ferroheme a/ferriheme a, ferroheme b/ferriheme
    b, heme d cis-diol vs gamma-spirolactone, Fe-coproporphyrin III dual substrate/cofactor
    role, ferroheme d1 P24474 /features/11, bacteriochlorophyll a Q46393 /features/2,
    bacteriochlorophyll b P06009 /features/13, chlorophyll a' P0A405 /features/25,
    chlorophyll f P0DOC9, chlorophyll c1/c2 Q39709), and explicit disclosure of upstream
    UniProt speciation gaps on ferriheme-b, heme-d-gamma-spirolactone, and chlorophyll-d.
  target_ids:
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:coenzyme-f430
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:siroheme
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-sources
- assessment_id: molybdopterin-and-tungstopterin-cohort
  area: evidence
  topic: Microbial Mo- and W-molybdopterin prosthetic groups
  outcome: supported
  summary: All 8 molybdopterin and tungstopterin records verify exact metal-pterin
    coordination and dinucleotide variants, including corrected Eubacterium barkeri
    NdhM/NdhL subunit grounding on mo-se-mcd, pointer-scoped PathwayMech claim on
    mo-mcd, two-step conjugate chain (CHEBI:83233 <-> CHEBI:60102 <-> CHEBI:82685)
    with Aspergillus nidulans Q9UV64 on mo-molybdopterin-sulfurated, and retained
    P77908 note excerpt on w-bis-mgd.
  target_ids:
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:w-bis-mgd
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-sources
- assessment_id: corrinoid-cohort
  area: evidence
  topic: Specific microbial corrinoid and cobalamin cofactors
  outcome: supported
  summary: All 6 specific corrinoid/cobalamin records (adenosylcobalamin, methylcobalamin,
    factor-iii-cobamide, cob-i-alamin, cob-ii-alamin, cob-iii-alamin) maintain clear
    separation from generic cobalamin (CHEBI:30411), harmonized categories across
    redox-state and organometallic siblings, and verified microbial UniProt/PathwayMech/PTM
    evidence.
  target_ids:
  - CofactorMech:adenosylcobalamin
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:methylcobalamin
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-sources
- assessment_id: organic-coenzyme-and-prosthetic-cohort
  area: evidence
  topic: Microbial organic coenzymes, flavins, nicotinamides, B6, pterins, thiols,
    quinones, carotenoids, and covalent residues
  outcome: supported
  summary: 'All 40 organic coenzyme/prosthetic-group records verify chemical structure,
    microbial biology, and bounded scope: 5-10-methylenetetrahydrofolate is separated
    from MTHF (CHEBI:15638) with verified ThyA (P0A884 residue 51) and acetogenesis/PANTO-PWY
    edges; premycofactocin structure matches CHEBI:150862 (A0QSB9); 6-hydroxy-fad
    states human Q9BRQ8 similarity basis; l-ascorbic-acid qualifies bacterial dioxygenase
    reactivation as in vitro assay evidence; non-cofactor alarmones coenzyme F390-A/G
    are excluded; and all previously concept-only records carry verified microbial
    UniProt or PathwayMech evidence.'
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:bacillithiol
  - CofactorMech:beta-carotene
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:fadh2
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:menaquinone-7
  - CofactorMech:mio-cofactor
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:zeaxanthin
  evidence_ids:
  - ev-chebi-audit
  - ev-uniprot-audit
  - ev-seed-sources
  - ev-provenance-readme
- assessment_id: mim-supplier-and-precursor-promotions
  area: grounding
  topic: Newly promoted MediaIngredientMech supplier and precursor candidate dispositions
  outcome: supported
  summary: All 11 newly promoted MIM candidate rows (10 newly linked paths plus dual-linked
    Riboflavin.yaml, bringing corpus totals to 39 links across 38 unique paths and
    124 deferred rows) retain PROVISIONAL status, exact legacy identifiers and pinned
    commit 0529fc6bc065bfa04aba0aed234f6b0cfad6a142, and unbroken ChEBI composition/conjugate
    or MetaCyc:PWY-6823 precursor evidence chains without silently promoting unmapped/mixed/ambiguous
    salts.
  target_ids:
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
  evidence_ids:
  - ev-mim-ledger
  - ev-seed-sources
  - ev-gate-checks
- assessment_id: provenance-history-and-immutability
  area: provenance
  topic: Append-only curation history, baseline immutability, license retention, and
    audit controls
  outcome: supported
  summary: All 131 newly authored history sidecars (101 CREATE + 30 EDIT) use native
    cofactormech new-history with ai_agent provenance, all 14 original seed records
    and 15 original sidecars remain byte-identical to the 2026-11-09 baseline, all
    633 projections retain CC-BY-4.0 provenance and exact raw-byte SHA-256 digests,
    and seed_audit.py enforces the M1 ChEBI database_accessions alias check verified
    by fresh-process mutation testing.
  target_ids:
  - CofactorMech:3-hydroxyechinenone
  - CofactorMech:5-10-methylenetetrahydrofolate
  - CofactorMech:6-hydroxy-fad
  - CofactorMech:adenosylcobalamin
  - CofactorMech:bacillithiol
  - CofactorMech:bacteriochlorophyll-a
  - CofactorMech:bacteriochlorophyll-b
  - CofactorMech:beta-carotene
  - CofactorMech:bis-molybdopterin-tungsten
  - CofactorMech:cadmium
  - CofactorMech:calcium
  - CofactorMech:cerium
  - CofactorMech:chlorophyll-a-prime
  - CofactorMech:chlorophyll-a
  - CofactorMech:chlorophyll-b
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  - CofactorMech:chlorophyll-f
  - CofactorMech:cob-i-alamin
  - CofactorMech:cob-ii-alamin
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalt-iii
  - CofactorMech:coenzyme-b
  - CofactorMech:coenzyme-f420
  - CofactorMech:coenzyme-f430
  - CofactorMech:copper-i
  - CofactorMech:copper-sulfur-4cu-s
  - CofactorMech:dihydrogenvanadate
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:divinyl-chlorophyll-a
  - CofactorMech:divinyl-chlorophyll-b
  - CofactorMech:dmrl-cofactor
  - CofactorMech:echinenone
  - CofactorMech:factor-iii-cobamide
  - CofactorMech:fadh2
  - CofactorMech:fe-coproporphyrin-iii
  - CofactorMech:ferriheme-a
  - CofactorMech:ferriheme-b
  - CofactorMech:ferroheme-a
  - CofactorMech:ferroheme-b
  - CofactorMech:ferroheme-c
  - CofactorMech:ferroheme-d1
  - CofactorMech:ferroheme-o
  - CofactorMech:fmn-l-threonine
  - CofactorMech:fmnh2
  - CofactorMech:fo-deazariboflavin
  - CofactorMech:glutathione
  - CofactorMech:heme-d-cis-diol
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:iron-ii
  - CofactorMech:iron-iii
  - CofactorMech:iron-iron-cofactor
  - CofactorMech:iron-molybdenum-cofactor
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:iron-vanadium-cofactor
  - CofactorMech:l-ascorbic-acid
  - CofactorMech:l-topaquinone
  - CofactorMech:lanthanum
  - CofactorMech:magnesium
  - CofactorMech:menaquinone-7
  - CofactorMech:methylcobalamin
  - CofactorMech:mio-cofactor
  - CofactorMech:mo-bis-mgd
  - CofactorMech:mo-mcd
  - CofactorMech:mo-mgd
  - CofactorMech:mo-molybdopterin-sulfurated
  - CofactorMech:mo-molybdopterin
  - CofactorMech:mo-se-mcd
  - CofactorMech:mycothiol
  - CofactorMech:nadh
  - CofactorMech:nadp
  - CofactorMech:nadph
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:nickel-pincer-nucleotide
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:phylloquinone
  - CofactorMech:potassium
  - CofactorMech:premycofactocin
  - CofactorMech:prenyl-fmn
  - CofactorMech:prenyl-fmnh2
  - CofactorMech:pyridoxamine-5-phosphate
  - CofactorMech:pyrroloquinoline-quinol
  - CofactorMech:pyrroloquinoline-quinone
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - candidate-3d0d09563c316e26
  - candidate-3aed449d9b4200ac
  - candidate-efa8f3ce848e6134
  - candidate-6dfe51b0035d8b37
  - candidate-1460ff9880c39741
  - candidate-fa80b058812c8549
  - candidate-37e19515a9bf6799
  - candidate-80c090c120505e67
  - candidate-d41203d614779c47
  - candidate-59776f859c41300d
  - candidate-f9ecdfe63885336a
  evidence_ids:
  - ev-seed-sources
  - ev-gate-checks
  - ev-seed-audit-fix
  - ev-prior-seed-baseline
findings: []
actions: []
limitations:
- 'Upstream ChEBI role-gating boundary: 9 Swiss-Prot microbial cofactors (CHEBI:47357,
  20252, 16389, 60411, 229785, 229784, 49890, 49591, 29041) plus major literature
  microbial cofactors (H4MPT CHEBI:17321, methanofuran CHEBI:17448, methanophenazine
  CHEBI:29118, trypanothione CHEBI:17842, phycocyanobilin CHEBI:48863, and MTHF CHEBI:15638)
  remain excluded strictly because upstream ChEBI currently omits CHEBI:23357/23354/26348
  roles enforced by seed_audit.py.'
- 'Upstream UniProt speciation and annotation gaps: four Round-2 records (ferriheme-b,
  heme-d-gamma-spirolactone, chlorophyll-d, pyrroloquinoline-quinol) currently carry
  only ChEBI cofactor-role evidence with explicitly documented upstream UniProt/PTM/PathwayMech
  speciation or HAMAP propagation gaps; chlorophyll-c1 and chlorophyll-c2 share an
  ECO-less microalgal LHC annotation (Q39709) that does not distinguish c1 from c2;
  and 6-hydroxy-fad (A0A142C7A5) relies on ECO:0000250 sequence-similarity transfer
  from human Q9BRQ8.'
- 'All 39 MediaIngredientMech supplier/precursor links (across 38 unique candidate
  paths; 124 remaining deferred) remain PROVISIONAL pending upstream publication of
  the stable MIM: identifier migration; supply assertions establish chemical composition
  or documented precursor links, not uptake, bioavailability, or universal organism
  requirements.'
- Primary PubMed articles behind UniProt ECO:0000269 experimental citations were audited
  via issuing-database records and targeted biochemical verification (such as P0A884/1TYS,
  P09928/CsmA, A0QSB9/MftD, and Q0QLF1/NdhM) rather than exhaustive full-text reanalysis
  of every cited paper.
- Source projections retain selected factual fields and identified short factual excerpts
  rather than whole upstream documents; original-source SHA-256 digests are integrity
  references against retrieved bytes, not cryptographic authenticity attestations.
- The 84 untouched Round-1 records preserve their initial generic CREATE history summary
  as immutable append-only history; all Round-2 CREATE and all 30 remediation EDIT
  sidecars carry record-specific summaries.
- The 3 skipped pytest cases are empty command-contract parameter cases, not omitted
  scientific validations. Remote CI/merge decisions remain separate from this scientific
  review verdict.
notes:
- 'Pre-commit adversarial Rounds 1 and 2 surfaced 15 Round-1 findings (M1-M10b, m1-m5)
  and 4 Round-2 findings (R2-M1, R2-M2, R2-m1, R2-m2) plus README sync (R2-I3). Every
  finding was resolved prior to commit c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2: removing
  non-cofactor alarmones coenzyme-f390-a/g (M7) and Markush/superseded-grounding bacteriochlorophyll-c
  (R2-M2); fixing M1 iron-iii with a seed_audit.py check, corruption test, and fresh-process
  mutation check; separating ECO:0000269 vs ECO:0000305 PMIDs (M2); decoupling 5-10-methylenetetrahydrofolate
  from MTHF and correcting P0A884 position 51 (M3, R2-M1); correcting premycofactocin,
  mo-se-mcd, 6-hydroxy-fad, and l-ascorbic-acid descriptions/evidence (M4, M5, M6,
  M10a); retaining P24474 /features/11, P0AF18 /comments/2, 8 Round-1 COFACTOR note
  excerpts, and organism.lineage on all 94 UniProt projections (M8, m4, R2-m1); adding
  microbial UniProt/PathwayMech evidence to all 12 kept previously-unlinked records
  (M9); curating 16 verified ChEBI is_a inherited-role microbial cofactors (M10b);
  harmonizing categories and wording (m1, m2, R2-m2); and synchronizing README counts
  (m5, R2-I3). These pre-bundle rounds are documented here without inventing earlier
  governed finding lineage.'
- This immutable review assesses source.state=git_commit at exact revision c946cdcaa86e3021e8bb974f58ede8e1fe3bb9c2.
  A later commit adding this review bundle changes repository HEAD but not the reviewed
  scientific input bytes.
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261109T015221Z-cofactor-seed-independent-review
  relationship: expands_on
tags:
- microbiology-expansion
- independent-review
- chemical-speciation
- recursive-chebi-sweep
```
