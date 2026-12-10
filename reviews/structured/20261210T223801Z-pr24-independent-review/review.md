# Independent review of PR 24 at its submitted revision

- Review: 20261210T223801Z-pr24-independent-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-10T22:05:14Z
- Finished UTC: 2026-12-10T22:38:01Z
- Reviewer: Codex PR review team (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The review covers all 104 changed cofactor records. It identifies 19 scientific curation findings, one cross-corpus representation question and two native validation defects.

## Scope And Provenance

All changed cofactor records, with provenance documentation, the citation audit and historical-review verification.

Selection: Full PR diff against 1af737829b74a619610a7ee81972357d7fe178fd.
Coverage: full; 107 reviewed / 107 in the declared population.
Source: git_commit at Git base a740c7407a771da4df6e376180412104c05cadc0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:3-hydroxyechinenone | data/cofactors/3-hydroxyechinenone.yaml | maintained | 3'-hydroxyechinenone |
| CofactorMech:5-10-methylenetetrahydrofolate | data/cofactors/5-10-methylenetetrahydrofolate.yaml | maintained | (6R)-5,10-methylenetetrahydrofolic acid |
| CofactorMech:6-hydroxy-fad | data/cofactors/6-hydroxy-fad.yaml | maintained | 6-hydroxy-FAD |
| CofactorMech:adenosylcobalamin | data/cofactors/adenosylcobalamin.yaml | maintained | adenosylcobalamin (cobamamide) |
| CofactorMech:bacillithiol | data/cofactors/bacillithiol.yaml | maintained | bacillithiol |
| CofactorMech:bacteriochlorophyll-a | data/cofactors/bacteriochlorophyll-a.yaml | maintained | bacteriochlorophyll a |
| CofactorMech:bacteriochlorophyll-b | data/cofactors/bacteriochlorophyll-b.yaml | maintained | (7R,8Z)-bacteriochlorophyll b |
| CofactorMech:beta-carotene | data/cofactors/beta-carotene.yaml | maintained | beta-carotene |
| CofactorMech:bis-molybdopterin-tungsten | data/cofactors/bis-molybdopterin-tungsten.yaml | maintained | bis(molybdopterin)tungsten cofactor |
| CofactorMech:cadmium | data/cofactors/cadmium.yaml | maintained | cadmium(2+) |
| CofactorMech:calcium | data/cofactors/calcium.yaml | maintained | calcium(2+) |
| CofactorMech:cerium | data/cofactors/cerium.yaml | maintained | cerium(3+) |
| CofactorMech:chlorophyll-a-prime | data/cofactors/chlorophyll-a-prime.yaml | maintained | chlorophyll a' |
| CofactorMech:chlorophyll-a | data/cofactors/chlorophyll-a.yaml | maintained | chlorophyll a |
| CofactorMech:chlorophyll-b | data/cofactors/chlorophyll-b.yaml | maintained | chlorophyll b |
| CofactorMech:chlorophyll-c1 | data/cofactors/chlorophyll-c1.yaml | maintained | chlorophyll c1 |
| CofactorMech:chlorophyll-c2 | data/cofactors/chlorophyll-c2.yaml | maintained | chlorophyll c2 |
| CofactorMech:chlorophyll-d | data/cofactors/chlorophyll-d.yaml | maintained | chlorophyll d |
| CofactorMech:chlorophyll-f | data/cofactors/chlorophyll-f.yaml | maintained | chlorophyll f |
| CofactorMech:cob-i-alamin | data/cofactors/cob-i-alamin.yaml | maintained | cob(I)alamin |
| CofactorMech:cob-ii-alamin | data/cofactors/cob-ii-alamin.yaml | maintained | cob(II)alamin |
| CofactorMech:cob-iii-alamin | data/cofactors/cob-iii-alamin.yaml | maintained | cob(III)alamin |
| CofactorMech:cobalt-iii | data/cofactors/cobalt-iii.yaml | maintained | cobalt(3+) |
| CofactorMech:coenzyme-b | data/cofactors/coenzyme-b.yaml | maintained | coenzyme B |
| CofactorMech:coenzyme-f420 | data/cofactors/coenzyme-f420.yaml | maintained | coenzyme F420 |
| CofactorMech:coenzyme-f430 | data/cofactors/coenzyme-f430.yaml | maintained | coenzyme F430 |
| CofactorMech:copper-i | data/cofactors/copper-i.yaml | maintained | copper(1+) |
| CofactorMech:copper-sulfur-4cu-s | data/cofactors/copper-sulfur-4cu-s.yaml | maintained | [4Cu-S] CuZ cluster |
| CofactorMech:dihydrogenvanadate | data/cofactors/dihydrogenvanadate.yaml | maintained | dihydrogenvanadate |
| CofactorMech:dipyrromethane-cofactor | data/cofactors/dipyrromethane-cofactor.yaml | maintained | dipyrromethane cofactor |
| CofactorMech:divinyl-chlorophyll-a | data/cofactors/divinyl-chlorophyll-a.yaml | maintained | divinyl chlorophyll a |
| CofactorMech:divinyl-chlorophyll-b | data/cofactors/divinyl-chlorophyll-b.yaml | maintained | divinyl chlorophyll b |
| CofactorMech:dmrl-cofactor | data/cofactors/dmrl-cofactor.yaml | maintained | 6,7-dimethyl-8-(1-D-ribityl)lumazine (DMRL) |
| CofactorMech:echinenone | data/cofactors/echinenone.yaml | maintained | echinenone |
| CofactorMech:factor-iii-cobamide | data/cofactors/factor-iii-cobamide.yaml | maintained | 5-hydroxybenzimidazolylcob(I)amide (Factor III) |
| CofactorMech:fadh2 | data/cofactors/fadh2.yaml | maintained | FADH2 |
| CofactorMech:fe-coproporphyrin-iii | data/cofactors/fe-coproporphyrin-iii.yaml | maintained | Fe-coproporphyrin III |
| CofactorMech:ferriheme-a | data/cofactors/ferriheme-a.yaml | maintained | ferriheme a |
| CofactorMech:ferriheme-b | data/cofactors/ferriheme-b.yaml | maintained | ferriheme b |
| CofactorMech:ferroheme-a | data/cofactors/ferroheme-a.yaml | maintained | ferroheme a |
| CofactorMech:ferroheme-b | data/cofactors/ferroheme-b.yaml | maintained | ferroheme b |
| CofactorMech:ferroheme-c | data/cofactors/ferroheme-c.yaml | maintained | ferroheme c |
| CofactorMech:ferroheme-d1 | data/cofactors/ferroheme-d1.yaml | maintained | ferroheme d1 |
| CofactorMech:ferroheme-o | data/cofactors/ferroheme-o.yaml | maintained | ferroheme o |
| CofactorMech:fmn-l-threonine | data/cofactors/fmn-l-threonine.yaml | maintained | FMN-L-threonine |
| CofactorMech:fmnh2 | data/cofactors/fmnh2.yaml | maintained | FMNH2 |
| CofactorMech:fo-deazariboflavin | data/cofactors/fo-deazariboflavin.yaml | maintained | 7,8-didemethyl-8-hydroxy-5-deazariboflavin (FO) |
| CofactorMech:glutathione | data/cofactors/glutathione.yaml | maintained | glutathione |
| CofactorMech:heme-d-cis-diol | data/cofactors/heme-d-cis-diol.yaml | maintained | heme d cis-diol |
| CofactorMech:heme-d-gamma-spirolactone | data/cofactors/heme-d-gamma-spirolactone.yaml | maintained | cis-heme d hydroxychlorin gamma-spirolactone |
| CofactorMech:iron-ii | data/cofactors/iron-ii.yaml | maintained | iron(2+) |
| CofactorMech:iron-iii | data/cofactors/iron-iii.yaml | maintained | iron(3+) |
| CofactorMech:iron-iron-cofactor | data/cofactors/iron-iron-cofactor.yaml | maintained | iron-iron cofactor (FeFeco) |
| CofactorMech:iron-molybdenum-cofactor | data/cofactors/iron-molybdenum-cofactor.yaml | maintained | iron-molybdenum cofactor (FeMoco) |
| CofactorMech:iron-sulfur-2fe-2s | data/cofactors/iron-sulfur-2fe-2s.yaml | maintained | [2Fe-2S] cluster |
| CofactorMech:iron-sulfur-3fe-4s | data/cofactors/iron-sulfur-3fe-4s.yaml | maintained | [3Fe-4S] cluster |
| CofactorMech:iron-sulfur-4fe-4s | data/cofactors/iron-sulfur-4fe-4s.yaml | maintained | [4Fe-4S] cluster |
| CofactorMech:iron-sulfur-8fe-7s | data/cofactors/iron-sulfur-8fe-7s.yaml | maintained | [8Fe-7S] P-cluster |
| CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml | maintained | [4Fe-2O-2S] hybrid cluster |
| CofactorMech:iron-vanadium-cofactor | data/cofactors/iron-vanadium-cofactor.yaml | maintained | iron-vanadium cofactor (FeVco) |
| CofactorMech:l-ascorbic-acid | data/cofactors/l-ascorbic-acid.yaml | maintained | L-ascorbic acid |
| CofactorMech:l-topaquinone | data/cofactors/l-topaquinone.yaml | maintained | L-topaquinone (TPQ) residue |
| CofactorMech:lanthanum | data/cofactors/lanthanum.yaml | maintained | lanthanum(3+) |
| CofactorMech:magnesium | data/cofactors/magnesium.yaml | maintained | magnesium(2+) |
| CofactorMech:menaquinone-7 | data/cofactors/menaquinone-7.yaml | maintained | menaquinone-7 |
| CofactorMech:methylcobalamin | data/cofactors/methylcobalamin.yaml | maintained | methylcobalamin |
| CofactorMech:mio-cofactor | data/cofactors/mio-cofactor.yaml | maintained | 4-methylideneimidazole-5-one (MIO) cofactor |
| CofactorMech:mo-bis-mgd | data/cofactors/mo-bis-mgd.yaml | maintained | Mo(=O)-bis(molybdopterin guanine dinucleotide) |
| CofactorMech:mo-mcd | data/cofactors/mo-mcd.yaml | maintained | Mo(VI)-molybdopterin cytosine dinucleotide |
| CofactorMech:mo-mgd | data/cofactors/mo-mgd.yaml | maintained | Mo(VI)-molybdopterin guanine dinucleotide |
| CofactorMech:mo-molybdopterin-sulfurated | data/cofactors/mo-molybdopterin-sulfurated.yaml | maintained | Mo(VI)(=O)(=S)(OH)-molybdopterin cofactor |
| CofactorMech:mo-molybdopterin | data/cofactors/mo-molybdopterin.yaml | maintained | Mo(VI)O2(OH)-molybdopterin cofactor |
| CofactorMech:mo-se-mcd | data/cofactors/mo-se-mcd.yaml | maintained | Mo(VI)-oxido Se-molybdopterin cytosine dinucleotide(4-) |
| CofactorMech:mycothiol | data/cofactors/mycothiol.yaml | maintained | mycothiol |
| CofactorMech:myo-inositol-hexakisphosphate | data/cofactors/myo-inositol-hexakisphosphate.yaml | maintained | myo-inositol hexakisphosphate (IP6) |
| CofactorMech:nadh | data/cofactors/nadh.yaml | maintained | NADH |
| CofactorMech:nadp | data/cofactors/nadp.yaml | maintained | NADP(+) |
| CofactorMech:nadph | data/cofactors/nadph.yaml | maintained | NADPH |
| CofactorMech:nickel-iron-sulfur-nife4s4 | data/cofactors/nickel-iron-sulfur-nife4s4.yaml | maintained | [Ni-4Fe-4S] cluster |
| CofactorMech:nickel-iron-sulfur-nife4s5 | data/cofactors/nickel-iron-sulfur-nife4s5.yaml | maintained | [Ni-4Fe-5S] cluster |
| CofactorMech:nickel-pincer-nucleotide | data/cofactors/nickel-pincer-nucleotide.yaml | maintained | nickel pincer nucleotide (NPN) |
| CofactorMech:pantetheine-4-phosphate | data/cofactors/pantetheine-4-phosphate.yaml | maintained | pantetheine 4'-phosphate |
| CofactorMech:phylloquinone | data/cofactors/phylloquinone.yaml | maintained | phylloquinone (vitamin K1) |
| CofactorMech:potassium | data/cofactors/potassium.yaml | maintained | potassium(1+) |
| CofactorMech:premycofactocin | data/cofactors/premycofactocin.yaml | maintained | premycofactocin |
| CofactorMech:prenyl-fmn | data/cofactors/prenyl-fmn.yaml | maintained | prenyl-FMN |
| CofactorMech:prenyl-fmnh2 | data/cofactors/prenyl-fmnh2.yaml | maintained | prenyl-FMNH2 |
| CofactorMech:pyridoxamine-5-phosphate | data/cofactors/pyridoxamine-5-phosphate.yaml | maintained | pyridoxamine 5'-phosphate |
| CofactorMech:pyrroloquinoline-quinol | data/cofactors/pyrroloquinoline-quinol.yaml | maintained | pyrroloquinoline quinol |
| CofactorMech:pyrroloquinoline-quinone | data/cofactors/pyrroloquinoline-quinone.yaml | maintained | pyrroloquinoline quinone (PQQ) |
| CofactorMech:pyruvoyl-cofactor | data/cofactors/pyruvoyl-cofactor.yaml | maintained | pyruvate (covalent pyruvoyl prosthetic group) |
| CofactorMech:r-dihydrolipoamide | data/cofactors/r-dihydrolipoamide.yaml | maintained | (R)-dihydrolipoamide |
| CofactorMech:r-lipoic-acid | data/cofactors/r-lipoic-acid.yaml | maintained | (R)-lipoic acid |
| CofactorMech:riboflavin | data/cofactors/riboflavin.yaml | maintained | riboflavin |
| CofactorMech:s-adenosyl-l-methionine | data/cofactors/s-adenosyl-l-methionine.yaml | maintained | S-adenosyl-L-methionine zwitterion |
| CofactorMech:siroheme | data/cofactors/siroheme.yaml | maintained | siroheme |
| CofactorMech:sodium | data/cofactors/sodium.yaml | maintained | sodium(1+) |
| CofactorMech:tetrahydrobiopterin | data/cofactors/tetrahydrobiopterin.yaml | maintained | sapropterin ((6R)-L-erythro-5,6,7,8-tetrahydrobiopterin) |
| CofactorMech:tetrahydrodictyopterin | data/cofactors/tetrahydrodictyopterin.yaml | maintained | tetrahydrodictyopterin |
| CofactorMech:tetrahydrofolate | data/cofactors/tetrahydrofolate.yaml | maintained | (6S)-5,6,7,8-tetrahydrofolic acid |
| CofactorMech:tetrahydromonapterin | data/cofactors/tetrahydromonapterin.yaml | maintained | tetrahydromonapterin |
| CofactorMech:ttq-cofactor | data/cofactors/ttq-cofactor.yaml | maintained | tryptophan tryptophylquinone (TTQ) cofactor |
| CofactorMech:w-bis-mgd | data/cofactors/w-bis-mgd.yaml | maintained | oxotungsten-bis(molybdopterin guanine dinucleotide) |
| CofactorMech:zeaxanthin | data/cofactors/zeaxanthin.yaml | maintained | zeaxanthin |
| provenance-accounting | data/provenance/README.md | maintained | provenance accounting |
| citation-audit | src/cofactormech/seed_audit.py | maintained | citation audit |
| historical-review | reviews/structured/20261210T084455Z-eukaryotic-model-organism-cofactor-expansion-review/review.yaml | maintained | historical review |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Submitted revision CI | passed | True | CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-dihydrolipoamide, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrodictyopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin, provenance-accounting, citation-audit, historical-review | GitHub reported validate-strict success; the catalogue and template validation were also green. |
| Pinned source and record identity comparison | passed | True | CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-dihydrolipoamide, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrodictyopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin | All 352 pinned target digests matched. All 118 local chemical IDs were distinct. |

## Scientific And Domain Assessments

### Record IDs, original blobs and source locators

provenance: supported. Targets: CofactorMech:3-hydroxyechinenone, CofactorMech:5-10-methylenetetrahydrofolate, CofactorMech:6-hydroxy-fad, CofactorMech:adenosylcobalamin, CofactorMech:bacillithiol, CofactorMech:bacteriochlorophyll-a, CofactorMech:bacteriochlorophyll-b, CofactorMech:beta-carotene, CofactorMech:bis-molybdopterin-tungsten, CofactorMech:cadmium, CofactorMech:calcium, CofactorMech:cerium, CofactorMech:chlorophyll-a-prime, CofactorMech:chlorophyll-a, CofactorMech:chlorophyll-b, CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d, CofactorMech:chlorophyll-f, CofactorMech:cob-i-alamin, CofactorMech:cob-ii-alamin, CofactorMech:cob-iii-alamin, CofactorMech:cobalt-iii, CofactorMech:coenzyme-b, CofactorMech:coenzyme-f420, CofactorMech:coenzyme-f430, CofactorMech:copper-i, CofactorMech:copper-sulfur-4cu-s, CofactorMech:dihydrogenvanadate, CofactorMech:dipyrromethane-cofactor, CofactorMech:divinyl-chlorophyll-a, CofactorMech:divinyl-chlorophyll-b, CofactorMech:dmrl-cofactor, CofactorMech:echinenone, CofactorMech:factor-iii-cobamide, CofactorMech:fadh2, CofactorMech:fe-coproporphyrin-iii, CofactorMech:ferriheme-a, CofactorMech:ferriheme-b, CofactorMech:ferroheme-a, CofactorMech:ferroheme-b, CofactorMech:ferroheme-c, CofactorMech:ferroheme-d1, CofactorMech:ferroheme-o, CofactorMech:fmn-l-threonine, CofactorMech:fmnh2, CofactorMech:fo-deazariboflavin, CofactorMech:glutathione, CofactorMech:heme-d-cis-diol, CofactorMech:heme-d-gamma-spirolactone, CofactorMech:iron-ii, CofactorMech:iron-iii, CofactorMech:iron-iron-cofactor, CofactorMech:iron-molybdenum-cofactor, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:iron-vanadium-cofactor, CofactorMech:l-ascorbic-acid, CofactorMech:l-topaquinone, CofactorMech:lanthanum, CofactorMech:magnesium, CofactorMech:menaquinone-7, CofactorMech:methylcobalamin, CofactorMech:mio-cofactor, CofactorMech:mo-bis-mgd, CofactorMech:mo-mcd, CofactorMech:mo-mgd, CofactorMech:mo-molybdopterin-sulfurated, CofactorMech:mo-molybdopterin, CofactorMech:mo-se-mcd, CofactorMech:mycothiol, CofactorMech:myo-inositol-hexakisphosphate, CofactorMech:nadh, CofactorMech:nadp, CofactorMech:nadph, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:nickel-pincer-nucleotide, CofactorMech:pantetheine-4-phosphate, CofactorMech:phylloquinone, CofactorMech:potassium, CofactorMech:premycofactocin, CofactorMech:prenyl-fmn, CofactorMech:prenyl-fmnh2, CofactorMech:pyridoxamine-5-phosphate, CofactorMech:pyrroloquinoline-quinol, CofactorMech:pyrroloquinoline-quinone, CofactorMech:pyruvoyl-cofactor, CofactorMech:r-dihydrolipoamide, CofactorMech:r-lipoic-acid, CofactorMech:riboflavin, CofactorMech:s-adenosyl-l-methionine, CofactorMech:siroheme, CofactorMech:sodium, CofactorMech:tetrahydrobiopterin, CofactorMech:tetrahydrodictyopterin, CofactorMech:tetrahydrofolate, CofactorMech:tetrahydromonapterin, CofactorMech:ttq-cofactor, CofactorMech:w-bis-mgd, CofactorMech:zeaxanthin.

Local identifiers match distinct filenames and chemical IDs. The pinned cross-repository file digests match. Scientific exceptions are detailed by issue.

### Distinguish the four-copper one-sulfide CuZ* center from CuZ

nomenclature: concern. Targets: CofactorMech:copper-sulfur-4cu-s.

The name and description of copper-sulfur-4cu-s label the one-sulfide species CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct the name and scope while keeping CHEBI:33730.

### Correct the PhrA antenna assignment in the F420 and Fo records

evidence: concern. Targets: CofactorMech:coenzyme-f420, CofactorMech:fo-deazariboflavin.

The F420 record attributes a two-electron-transfer role in cyanobacterial PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy, and use an archaeal enzyme to support F420-dependent hydride transfer.

### Support the Chl c1, c2 and d assignments with pigment-resolved evidence

evidence: concern. Targets: CofactorMech:chlorophyll-c1, CofactorMech:chlorophyll-c2, CofactorMech:chlorophyll-d.

The source pointers for these pigments do not establish each isomer-specific organism and protein context in the descriptions. Attach primary evidence from pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem I, and limit the descriptions to the observations.

### Correct the reaction direction for F430 in methane oxidation

evidence: concern. Targets: CofactorMech:coenzyme-f430.

The F430 description treats anaerobic methane oxidation as ending in methane formation. Describe methane activation at the start of the reverse reaction and cite the primary enzymology, or restrict the example to methanogenesis.

### Separate heme-b iron states from the catalytic cycle of catalase

evidence: concern. Targets: CofactorMech:ferroheme-b, CofactorMech:ferriheme-b.

The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III) pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate. Cite defined states in specific examples, including evidence for ferriheme-b beyond the generic ontology role.

### Correct the ring count in prenyl-FMN

evidence: concern. Targets: CofactorMech:prenyl-fmn.

The description calls prFMN tricyclic. UbiX forms a fourth ring, and the issuing ChEBI record classifies the molecule as heterotetracyclic. Correct the description and attach the chemical evidence.

### Correct the phosphopantetheine exemplar list

evidence: concern. Targets: CofactorMech:pantetheine-4-phosphate.

The phosphopantetheine description includes citrate lyase among enzymes carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA. Remove the incorrect example and keep evidence-supported carrier proteins.

### Separate NADPH reductant from the bound cofactor of IDI-2

evidence: concern. Targets: CofactorMech:nadph.

The NADPH record describes NADPH as a tightly bound catalytic cofactor in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor. NADPH is one possible reductant. Correct or remove this example.

### Scope IP6 binding and activity evidence by enzyme and organism

evidence: concern. Targets: CofactorMech:myo-inositol-hexakisphosphate.

The IP6 record extends a buried structural and catalytic role across human ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity was tested separately, and the fly assignment is by similarity. Distinguish these observations and the limits of evidence for direct catalysis.

### Cite enzyme-specific evidence for HPII heme d and reduced PQQ

evidence: concern. Targets: CofactorMech:heme-d-gamma-spirolactone, CofactorMech:pyrroloquinoline-quinol.

The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure and the reduced PQQ glucose dehydrogenase structure and narrow the language to their observations.

### Withdraw two exact-species pathway links unsupported by their native endpoints

grounding: concern. Targets: CofactorMech:mo-mcd, CofactorMech:heme-d-cis-diol.

The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence in research gaps and correct the published totals.

### Limit the five-sulfur CODH cluster claim to its structural evidence

evidence: concern. Targets: CofactorMech:nickel-iron-sulfur-nife4s5.

The NiFe4S5 description implies a required five-sulfur catalytic state in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures show variable bridging sulfide. Identify the experimentally observed enzyme and qualify the state.

### Distinguish DH4 utilization in vitro from the physiological PAH cofactor

evidence: concern. Targets: CofactorMech:tetrahydrodictyopterin, provenance-accounting.

The record and provenance summary identify DH4 as the Dictyostelium PAH coenzyme without distinguishing the purified recombinant enzyme assay from later Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions and cite both experiments.

### Distinguish IsiA-associated zeaxanthin from the assigned quenching pigment

evidence: concern. Targets: CofactorMech:zeaxanthin.

Zeaxanthin occurs in dissipative IsiA aggregates, but identification among several pigments and aggregate spectroscopy do not establish zeaxanthin as the dissipative species. Scope the record to pigment association and describe the individual role as unresolved.

### Distinguish SAM from the decarboxylated aminopropyl donor

evidence: concern. Targets: CofactorMech:s-adenosyl-l-methionine.

The SAM record describes CHEBI:59789 as directly donating an aminopropyl group. Decarboxylated SAM supplies that group in canonical polyamine synthesis. Remove or qualify the attribution.

### Correct the chemical redox pair in the dihydrolipoamide record and accounting

identity: concern. Targets: CofactorMech:r-dihydrolipoamide, provenance-accounting.

The reduced free amide CHEBI:43711 is described as the redox partner of free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured protein-bound lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free molecules.

### Limit the sodium thermitase claim to conditional structural occupancy

evidence: concern. Targets: CofactorMech:sodium.

Thermitase structures support sodium or potassium occupancy under low-calcium conditions and calcium occupancy at higher calcium. The cited structural evidence does not demonstrate sodium-specific functional activation. Correct the record description and the enzyme link.

### Correct the in-vitro-only characterization of strontium substitution

scope: concern. Targets: provenance-accounting.

The exclusion inventory states all strontium substitutions are in vitro and claims an absolute absence of physiological roles. Strontium was biosynthetically incorporated into functional cyanobacterial photosystem II under experimental conditions. Qualify the exclusion and its search scope in both passages.

### Identify the experimental strain underlying the SAM exemplar annotation

evidence: concern. Targets: CofactorMech:s-adenosyl-l-methionine.

UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of the cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt attribution from the experimental strain in the link basis and evidence.

### Represent the distinction between free chemical anchors and covalent residues in exports

representation: concern. Targets: CofactorMech:pyruvoyl-cofactor, CofactorMech:r-dihydrolipoamide.

The pyruvoyl and dihydrolipoyl records distinguish the bound group from the free role-bearing chemical in prose. Structured chemical_id alone preserves only the free species, making these distinctions unavailable to consumers of identifiers. Evaluate a corpus-wide representation and migration for bound groups, retaining exact role anchors and link meanings.

### Accept a precise ChEBI MetaCyc accession locator in pathway evidence

consistency: concern. Targets: citation-audit.

At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4 selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects a collection even when the pointer selects one entry. Support precise valid locators while continuing to reject unrelated endpoints and citations from the wrong chemical.

### Keep historical review sources verifiable after squash and branch deletion

provenance: concern. Targets: historical-review.

The new immutable review bundles pin c946cdc and c3b393b, reachable only through the PR branch in an ordinary clone. The governed reader requires both commits and checks the original blobs. A squash followed by branch deletion removes those revisions from a fresh main-only clone. Make the documented gates retrieve and verify declared source revisions from origin when absent, preserving immutable reviews and failing closed on unavailable revisions.

## Findings

### issue-25: Distinguish the four-copper one-sulfide CuZ* center from CuZ

major / open / confirmed; issue key: cofactormech-25.

The name and description of copper-sulfur-4cu-s label the one-sulfide species CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct the name and scope while keeping CHEBI:33730.

### issue-26: Correct the PhrA antenna assignment in the F420 and Fo records

major / open / confirmed; issue key: cofactormech-26.

The F420 record attributes a two-electron-transfer role in cyanobacterial PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy, and use an archaeal enzyme to support F420-dependent hydride transfer.

### issue-27: Support the Chl c1, c2 and d assignments with pigment-resolved evidence

major / open / confirmed; issue key: cofactormech-27.

The source pointers for these pigments do not establish each isomer-specific organism and protein context in the descriptions. Attach primary evidence from pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem I, and limit the descriptions to the observations.

### issue-28: Correct the reaction direction for F430 in methane oxidation

major / open / confirmed; issue key: cofactormech-28.

The F430 description treats anaerobic methane oxidation as ending in methane formation. Describe methane activation at the start of the reverse reaction and cite the primary enzymology, or restrict the example to methanogenesis.

### issue-29: Separate heme-b iron states from the catalytic cycle of catalase

major / open / confirmed; issue key: cofactormech-29.

The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III) pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate. Cite defined states in specific examples, including evidence for ferriheme-b beyond the generic ontology role.

### issue-30: Correct the ring count in prenyl-FMN

major / open / confirmed; issue key: cofactormech-30.

The description calls prFMN tricyclic. UbiX forms a fourth ring, and the issuing ChEBI record classifies the molecule as heterotetracyclic. Correct the description and attach the chemical evidence.

### issue-31: Correct the phosphopantetheine exemplar list

major / open / confirmed; issue key: cofactormech-31.

The phosphopantetheine description includes citrate lyase among enzymes carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA. Remove the incorrect example and keep evidence-supported carrier proteins.

### issue-32: Separate NADPH reductant from the bound cofactor of IDI-2

major / open / confirmed; issue key: cofactormech-32.

The NADPH record describes NADPH as a tightly bound catalytic cofactor in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor. NADPH is one possible reductant. Correct or remove this example.

### issue-33: Scope IP6 binding and activity evidence by enzyme and organism

major / open / confirmed; issue key: cofactormech-33.

The IP6 record extends a buried structural and catalytic role across human ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity was tested separately, and the fly assignment is by similarity. Distinguish these observations and the limits of evidence for direct catalysis.

### issue-34: Cite enzyme-specific evidence for HPII heme d and reduced PQQ

major / open / confirmed; issue key: cofactormech-34.

The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure and the reduced PQQ glucose dehydrogenase structure and narrow the language to their observations.

### issue-35: Withdraw two exact-species pathway links unsupported by their native endpoints

major / open / confirmed; issue key: cofactormech-35.

The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence in research gaps and correct the published totals.

### issue-36: Limit the five-sulfur CODH cluster claim to its structural evidence

major / open / confirmed; issue key: cofactormech-36.

The NiFe4S5 description implies a required five-sulfur catalytic state in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures show variable bridging sulfide. Identify the experimentally observed enzyme and qualify the state.

### issue-37: Distinguish DH4 utilization in vitro from the physiological PAH cofactor

major / open / confirmed; issue key: cofactormech-37.

The record and provenance summary identify DH4 as the Dictyostelium PAH coenzyme without distinguishing the purified recombinant enzyme assay from later Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions and cite both experiments.

### issue-38: Distinguish IsiA-associated zeaxanthin from the assigned quenching pigment

major / open / confirmed; issue key: cofactormech-38.

Zeaxanthin occurs in dissipative IsiA aggregates, but identification among several pigments and aggregate spectroscopy do not establish zeaxanthin as the dissipative species. Scope the record to pigment association and describe the individual role as unresolved.

### issue-39: Distinguish SAM from the decarboxylated aminopropyl donor

major / open / confirmed; issue key: cofactormech-39.

The SAM record describes CHEBI:59789 as directly donating an aminopropyl group. Decarboxylated SAM supplies that group in canonical polyamine synthesis. Remove or qualify the attribution.

### issue-40: Correct the chemical redox pair in the dihydrolipoamide record and accounting

major / open / confirmed; issue key: cofactormech-40.

The reduced free amide CHEBI:43711 is described as the redox partner of free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured protein-bound lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free molecules.

### issue-41: Limit the sodium thermitase claim to conditional structural occupancy

major / open / confirmed; issue key: cofactormech-41.

Thermitase structures support sodium or potassium occupancy under low-calcium conditions and calcium occupancy at higher calcium. The cited structural evidence does not demonstrate sodium-specific functional activation. Correct the record description and the enzyme link.

### issue-42: Correct the in-vitro-only characterization of strontium substitution

minor / open / confirmed; issue key: cofactormech-42.

The exclusion inventory states all strontium substitutions are in vitro and claims an absolute absence of physiological roles. Strontium was biosynthetically incorporated into functional cyanobacterial photosystem II under experimental conditions. Qualify the exclusion and its search scope in both passages.

### issue-43: Identify the experimental strain underlying the SAM exemplar annotation

major / open / confirmed; issue key: cofactormech-43.

UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of the cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt attribution from the experimental strain in the link basis and evidence.

### issue-44: Represent the distinction between free chemical anchors and covalent residues in exports

minor / deferred / confirmed; issue key: cofactormech-44.

The pyruvoyl and dihydrolipoyl records distinguish the bound group from the free role-bearing chemical in prose. Structured chemical_id alone preserves only the free species, making these distinctions unavailable to consumers of identifiers. Evaluate a corpus-wide representation and migration for bound groups, retaining exact role anchors and link meanings.

Disposition: A structured distinction for covalent groups requires a corpus-wide schema and identifier decision.

### issue-45: Accept a precise ChEBI MetaCyc accession locator in pathway evidence

major / open / confirmed; issue key: cofactormech-45.

At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4 selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects a collection even when the pointer selects one entry. Support precise valid locators while continuing to reject unrelated endpoints and citations from the wrong chemical.

### issue-46: Keep historical review sources verifiable after squash and branch deletion

major / open / confirmed; issue key: cofactormech-46.

The new immutable review bundles pin c946cdc and c3b393b, reachable only through the PR branch in an ordinary clone. The governed reader requires both commits and checks the original blobs. A squash followed by branch deletion removes those revisions from a fresh main-only clone. Make the documented gates retrieve and verify declared source revisions from origin when absent, preserving immutable reviews and failing closed on unavailable revisions.

## Recommended Actions And Acceptance Checks

### action-25

Distinguish the four-copper one-sulfide CuZ* center from CuZ

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-26

Correct the PhrA antenna assignment in the F420 and Fo records

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-27

Support the Chl c1, c2 and d assignments with pigment-resolved evidence

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-28

Correct the reaction direction for F430 in methane oxidation

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-29

Separate heme-b iron states from the catalytic cycle of catalase

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-30

Correct the ring count in prenyl-FMN

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-31

Correct the phosphopantetheine exemplar list

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-32

Separate NADPH reductant from the bound cofactor of IDI-2

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-33

Scope IP6 binding and activity evidence by enzyme and organism

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-34

Cite enzyme-specific evidence for HPII heme d and reduced PQQ

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-35

Withdraw two exact-species pathway links unsupported by their native endpoints

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-36

Limit the five-sulfur CODH cluster claim to its structural evidence

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-37

Distinguish DH4 utilization in vitro from the physiological PAH cofactor

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-38

Distinguish IsiA-associated zeaxanthin from the assigned quenching pigment

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-39

Distinguish SAM from the decarboxylated aminopropyl donor

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-40

Correct the chemical redox pair in the dihydrolipoamide record and accounting

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-41

Limit the sodium thermitase claim to conditional structural occupancy

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-42

Correct the in-vitro-only characterization of strontium substitution

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-43

Identify the experimental strain underlying the SAM exemplar annotation

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-44

Represent the distinction between free chemical anchors and covalent residues in exports

- Reconcile the reported discrepancy with the cited evidence and independently re-review the revised fields.

### action-45

Accept a precise ChEBI MetaCyc accession locator in pathway evidence

- Run the native gates and a fresh-process regression that fails on the original behavior.

### action-46

Keep historical review sources verifiable after squash and branch deletion

- Run the native gates and a fresh-process regression that fails on the original behavior.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| digests | data/provenance/seed_sources.json; sources / source_sha256 at a740c7407a771da4df6e376180412104c05cadc0 | supports | Compared all 352 GitHub source digests with the original Git blobs in the three pinned repositories. All matched. |
| ci | https://github.com/CultureBotAI/CofactorMech/actions/runs/48657774929; validate-strict on the reviewed PR | supports | GitHub reported success for the native gate and pinned governance check. |
| records | data/cofactors; 104 changed records in git diff origin/main...a740c7407a771da4df6e376180412104c05cadc0 | context_only | Read the full changed cohort, including record identity, descriptions, evidence, gaps, cross-repository links and history. |
| e25-1 | https://pubmed.ncbi.nlm.nih.gov/24364717/; Source, record field and observed discrepancy identified in issue 25 | partial | The name and description of copper-sulfur-4cu-s label the one-sulfide species CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct the name and scope while keeping CHEBI:33730. |
| e26-1 | https://pubmed.ncbi.nlm.nih.gov/10896222/; Source, record field and observed discrepancy identified in issue 26 | partial | The F420 record attributes a two-electron-transfer role in cyanobacterial PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy, and use an archaeal enzyme to support F420-dependent hydride transfer. |
| e26-2 | https://pubmed.ncbi.nlm.nih.gov/19761261/; Source, record field and observed discrepancy identified in issue 26 | partial | The F420 record attributes a two-electron-transfer role in cyanobacterial PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy, and use an archaeal enzyme to support F420-dependent hydride transfer. |
| e27-1 | https://pubmed.ncbi.nlm.nih.gov/16664694/; Source, record field and observed discrepancy identified in issue 27 | partial | The source pointers for these pigments do not establish each isomer-specific organism and protein context in the descriptions. Attach primary evidence from pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem I, and limit the descriptions to the observations. |
| e27-2 | https://pubmed.ncbi.nlm.nih.gov/33879791/; Source, record field and observed discrepancy identified in issue 27 | partial | The source pointers for these pigments do not establish each isomer-specific organism and protein context in the descriptions. Attach primary evidence from pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem I, and limit the descriptions to the observations. |
| e28-1 | https://pubmed.ncbi.nlm.nih.gov/20520712/; Source, record field and observed discrepancy identified in issue 28 | partial | The F430 description treats anaerobic methane oxidation as ending in methane formation. Describe methane activation at the start of the reverse reaction and cite the primary enzymology, or restrict the example to methanogenesis. |
| e29-1 | https://pubmed.ncbi.nlm.nih.gov/14646074/; Source, record field and observed discrepancy identified in issue 29 | partial | The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III) pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate. Cite defined states in specific examples, including evidence for ferriheme-b beyond the generic ontology role. |
| e29-2 | https://pubmed.ncbi.nlm.nih.gov/9479449/; Source, record field and observed discrepancy identified in issue 29 | partial | The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III) pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate. Cite defined states in specific examples, including evidence for ferriheme-b beyond the generic ontology role. |
| e30-1 | https://pubmed.ncbi.nlm.nih.gov/26083743/; Source, record field and observed discrepancy identified in issue 30 | partial | The description calls prFMN tricyclic. UbiX forms a fourth ring, and the issuing ChEBI record classifies the molecule as heterotetracyclic. Correct the description and attach the chemical evidence. |
| e31-1 | https://pubmed.ncbi.nlm.nih.gov/10924139/; Source, record field and observed discrepancy identified in issue 31 | partial | The phosphopantetheine description includes citrate lyase among enzymes carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA. Remove the incorrect example and keep evidence-supported carrier proteins. |
| e32-1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2494526/; Source, record field and observed discrepancy identified in issue 32 | partial | The NADPH record describes NADPH as a tightly bound catalytic cofactor in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor. NADPH is one possible reductant. Correct or remove this example. |
| e33-1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC1850959/; Source, record field and observed discrepancy identified in issue 33 | partial | The IP6 record extends a buried structural and catalytic role across human ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity was tested separately, and the fly assignment is by similarity. Distinguish these observations and the limits of evidence for direct catalysis. |
| e34-1 | https://pubmed.ncbi.nlm.nih.gov/8621527/; Source, record field and observed discrepancy identified in issue 34 | partial | The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure and the reduced PQQ glucose dehydrogenase structure and narrow the language to their observations. |
| e34-2 | https://pubmed.ncbi.nlm.nih.gov/10508152/; Source, record field and observed discrepancy identified in issue 34 | partial | The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure and the reduced PQQ glucose dehydrogenase structure and narrow the language to their observations. |
| e35-1 | https://github.com/CultureBotAI/PathwayMech/tree/9584009d49579267233124f4a1057b9425a007d9/data/pathways; Source, record field and observed discrepancy identified in issue 35 | partial | The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence in research gaps and correct the published totals. |
| e36-1 | https://doi.org/10.1021/bi900574h; Source, record field and observed discrepancy identified in issue 36 | partial | The NiFe4S5 description implies a required five-sulfur catalytic state in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures show variable bridging sulfide. Identify the experimentally observed enzyme and qualify the state. |
| e37-1 | https://pubmed.ncbi.nlm.nih.gov/18835579/; Source, record field and observed discrepancy identified in issue 37 | partial | The record and provenance summary identify DH4 as the Dictyostelium PAH coenzyme without distinguishing the purified recombinant enzyme assay from later Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions and cite both experiments. |
| e37-2 | https://pubmed.ncbi.nlm.nih.gov/21871890/; Source, record field and observed discrepancy identified in issue 37 | partial | The record and provenance summary identify DH4 as the Dictyostelium PAH coenzyme without distinguishing the purified recombinant enzyme assay from later Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions and cite both experiments. |
| e38-1 | https://pubmed.ncbi.nlm.nih.gov/16086587/; Source, record field and observed discrepancy identified in issue 38 | partial | Zeaxanthin occurs in dissipative IsiA aggregates, but identification among several pigments and aggregate spectroscopy do not establish zeaxanthin as the dissipative species. Scope the record to pigment association and describe the individual role as unresolved. |
| e38-2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2717300/; Source, record field and observed discrepancy identified in issue 38 | partial | Zeaxanthin occurs in dissipative IsiA aggregates, but identification among several pigments and aggregate spectroscopy do not establish zeaxanthin as the dissipative species. Scope the record to pigment association and describe the individual role as unresolved. |
| e39-1 | https://doi.org/10.1021/bi602498k; Source, record field and observed discrepancy identified in issue 39 | partial | The SAM record describes CHEBI:59789 as directly donating an aminopropyl group. Decarboxylated SAM supplies that group in canonical polyamine synthesis. Remove or qualify the attribution. |
| e40-1 | https://www.rhea-db.org/rhea/15045; Source, record field and observed discrepancy identified in issue 40 | partial | The reduced free amide CHEBI:43711 is described as the redox partner of free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured protein-bound lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free molecules. |
| e41-1 | https://pubmed.ncbi.nlm.nih.gov/1993669/; Source, record field and observed discrepancy identified in issue 41 | partial | Thermitase structures support sodium or potassium occupancy under low-calcium conditions and calcium occupancy at higher calcium. The cited structural evidence does not demonstrate sodium-specific functional activation. Correct the record description and the enzyme link. |
| e42-1 | https://pubmed.ncbi.nlm.nih.gov/14990562/; Source, record field and observed discrepancy identified in issue 42 | partial | The exclusion inventory states all strontium substitutions are in vitro and claims an absolute absence of physiological roles. Strontium was biosynthetically incorporated into functional cyanobacterial photosystem II under experimental conditions. Qualify the exclusion and its search scope in both passages. |
| e43-1 | https://doi.org/10.1074/jbc.M607053200; Source, record field and observed discrepancy identified in issue 43 | partial | UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of the cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt attribution from the experimental strain in the link basis and evidence. |
| e44-1 | https://www.ebi.ac.uk/chebi/CHEBI:45360; Source, record field and observed discrepancy identified in issue 44 | context_only | The pyruvoyl and dihydrolipoyl records distinguish the bound group from the free role-bearing chemical in prose. Structured chemical_id alone preserves only the free species, making these distinctions unavailable to consumers of identifiers. Evaluate a corpus-wide representation and migration for bound groups, retaining exact role anchors and link meanings. |
| e44-2 | https://www.ebi.ac.uk/chebi/CHEBI:83100; Source, record field and observed discrepancy identified in issue 44 | context_only | The pyruvoyl and dihydrolipoyl records distinguish the bound group from the free role-bearing chemical in prose. Structured chemical_id alone preserves only the free species, making these distinctions unavailable to consumers of identifiers. Evaluate a corpus-wide representation and migration for bound groups, retaining exact role anchors and link meanings. |
| e45-1 | https://www.ebi.ac.uk/chebi/CHEBI:17905; Source, record field and observed discrepancy identified in issue 45 | context_only | At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4 selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects a collection even when the pointer selects one entry. Support precise valid locators while continuing to reject unrelated endpoints and citations from the wrong chemical. |
| e46-1 | https://github.com/CultureBotAI/CofactorMech/pull/24/commits; Source, record field and observed discrepancy identified in issue 46 | context_only | The new immutable review bundles pin c946cdc and c3b393b, reachable only through the PR branch in an ordinary clone. The governed reader requires both commits and checks the original blobs. A squash followed by branch deletion removes those revisions from a fresh main-only clone. Make the documented gates retrieve and verify declared source revisions from origin when absent, preserving immutable reviews and failing closed on unavailable revisions. |

## Limits And Additional Notes

- UniProt and ChEBI annotations have differing evidence levels. The reviewers checked primary papers for contested claims; this was not a primary-paper replication of every database annotation.
- Shared-library lookup returned no cached copy for several checked PMIDs. CBORG and publisher or Europe PMC sources supplied those checks.
- This report describes the submitted head. Subsequent repairs are recorded through issues, native history, and the final PR re-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T223801Z-pr24-independent-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Independent review of PR 24 at its submitted revision
started_at: '2026-12-10T22:05:14Z'
finished_at: '2026-12-10T22:38:01Z'
reviewer:
  identity: Codex PR review team
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The reviewers read the original Antigravity-authored branch
    before implementing any changes. This report assesses its submitted revision.
skill: CofactorMech record review profile, identifier management, LBNL literature
  and shared-literature workflows
completion: completed
verdict: needs_curation
scientific_review: true
summary: The review covers all 104 changed cofactor records. It identifies 19 scientific
  curation findings, one cross-corpus representation question and two native validation
  defects.
source:
  git_revision: a740c7407a771da4df6e376180412104c05cadc0
  state: git_commit
  inputs:
  - path: curation/mim_candidates.tsv
    sha256: 3bcb98cd905e366c61cb8e2d4bb757a30549254a1b192eb5fd978b52ad5c8158
    role: context
  - path: data/cofactors/3-hydroxyechinenone.yaml
    sha256: c2bf4ee7c13946d8e3dfb091e021c4a96a9c55cdd61572005d9c289f43b1b4fc
    role: target
  - path: data/cofactors/5-10-methylenetetrahydrofolate.yaml
    sha256: b67cea147665eefdacf6962aed47cec21b099625ee7ac60de302ff4da51cef40
    role: target
  - path: data/cofactors/6-hydroxy-fad.yaml
    sha256: 2a62f5137282b8aa0829c2bf86bc4bba7205d8ecc2d97d31c723ab3f5765bf2c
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
    sha256: 02b7829c202f1b6dfc3e206f43193b73172a44731b4beb00a77751db27c9a04e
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
    sha256: 6b630896b54caa10e0d86fe3189e6efa434e749477da74aed47f914b49dbd662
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
    sha256: 76494bd43bbcbda922f0b23d4a0687c38fac5c4a354e797373de9687c346fb53
    role: target
  - path: data/cofactors/mo-se-mcd.yaml
    sha256: 39e22737e4ce13266ccb53d500844ddf2fc4836f5263f4fc21d81982aa8e21ec
    role: target
  - path: data/cofactors/mycothiol.yaml
    sha256: 2676b4f5374a19a54642bb82fd125ccf2f7d98507e448ebeee9788ed9930a0c2
    role: target
  - path: data/cofactors/myo-inositol-hexakisphosphate.yaml
    sha256: cc61570f1359b40d5e1f8e8edce24e99d08a300dc6f5a2fdfbaf5f660b7b2519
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
  - path: data/cofactors/r-dihydrolipoamide.yaml
    sha256: 3fd6cbd5a57596ac25fdc17c024e628903dab23318c2e8be32932f7470b00764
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
    sha256: 895ad795ad44710329f95a41d695bba0aa3104a431b4fc39bea507b0a80ae447
    role: target
  - path: data/cofactors/tetrahydrodictyopterin.yaml
    sha256: 114e7bc106231ea0636a5e1ddd407879168cf672177d6cecc1c2b972628da468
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
    sha256: 39f898124ece0031895236fe2f0402e8cce7ff19258f6d7c23d369ec81d3ee39
    role: target
  - path: data/provenance/seed_sources.json
    sha256: d9e71b2a730888dc2b6627ee85d3ac10040b349e76321d6267d1817fd607d542
    role: context
  - path: src/cofactormech/seed_audit.py
    sha256: d33a364c324599f1979210d2ad9033658509b9822e5cf32ae283874be983d747
    role: target
  - path: tests/test_seed_evidence.py
    sha256: a8600223a635e4400f8d43c9a02dd12ac91b66bc994fe6c346cd0f81a74b76af
    role: context
  - path: reviews/structured/20261210T084455Z-eukaryotic-model-organism-cofactor-expansion-review/review.yaml
    role: target
    sha256: 5d6ad12154e7a617d4d832cca183a1c1708e20f6e657c6701d1c53b2ece652a9
scope:
  description: All changed cofactor records, with provenance documentation, the citation
    audit and historical-review verification.
  selection: Full PR diff against 1af737829b74a619610a7ee81972357d7fe178fd.
  coverage: full
  population_size: 107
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
  - CofactorMech:myo-inositol-hexakisphosphate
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
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - provenance-accounting
  - citation-audit
  - historical-review
targets:
- target_id: CofactorMech:3-hydroxyechinenone
  label: 3'-hydroxyechinenone
  path: data/cofactors/3-hydroxyechinenone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:5-10-methylenetetrahydrofolate
  label: (6R)-5,10-methylenetetrahydrofolic acid
  path: data/cofactors/5-10-methylenetetrahydrofolate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:6-hydroxy-fad
  label: 6-hydroxy-FAD
  path: data/cofactors/6-hydroxy-fad.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:adenosylcobalamin
  label: adenosylcobalamin (cobamamide)
  path: data/cofactors/adenosylcobalamin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:bacillithiol
  label: bacillithiol
  path: data/cofactors/bacillithiol.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:bacteriochlorophyll-a
  label: bacteriochlorophyll a
  path: data/cofactors/bacteriochlorophyll-a.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:bacteriochlorophyll-b
  label: (7R,8Z)-bacteriochlorophyll b
  path: data/cofactors/bacteriochlorophyll-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:beta-carotene
  label: beta-carotene
  path: data/cofactors/beta-carotene.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:bis-molybdopterin-tungsten
  label: bis(molybdopterin)tungsten cofactor
  path: data/cofactors/bis-molybdopterin-tungsten.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cadmium
  label: cadmium(2+)
  path: data/cofactors/cadmium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:calcium
  label: calcium(2+)
  path: data/cofactors/calcium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cerium
  label: cerium(3+)
  path: data/cofactors/cerium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-a-prime
  label: chlorophyll a'
  path: data/cofactors/chlorophyll-a-prime.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-a
  label: chlorophyll a
  path: data/cofactors/chlorophyll-a.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-b
  label: chlorophyll b
  path: data/cofactors/chlorophyll-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-c1
  label: chlorophyll c1
  path: data/cofactors/chlorophyll-c1.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-c2
  label: chlorophyll c2
  path: data/cofactors/chlorophyll-c2.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-d
  label: chlorophyll d
  path: data/cofactors/chlorophyll-d.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:chlorophyll-f
  label: chlorophyll f
  path: data/cofactors/chlorophyll-f.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cob-i-alamin
  label: cob(I)alamin
  path: data/cofactors/cob-i-alamin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cob-ii-alamin
  label: cob(II)alamin
  path: data/cofactors/cob-ii-alamin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cob-iii-alamin
  label: cob(III)alamin
  path: data/cofactors/cob-iii-alamin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:cobalt-iii
  label: cobalt(3+)
  path: data/cofactors/cobalt-iii.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:coenzyme-b
  label: coenzyme B
  path: data/cofactors/coenzyme-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:coenzyme-f420
  label: coenzyme F420
  path: data/cofactors/coenzyme-f420.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:coenzyme-f430
  label: coenzyme F430
  path: data/cofactors/coenzyme-f430.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:copper-i
  label: copper(1+)
  path: data/cofactors/copper-i.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:copper-sulfur-4cu-s
  label: '[4Cu-S] CuZ cluster'
  path: data/cofactors/copper-sulfur-4cu-s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:dihydrogenvanadate
  label: dihydrogenvanadate
  path: data/cofactors/dihydrogenvanadate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:dipyrromethane-cofactor
  label: dipyrromethane cofactor
  path: data/cofactors/dipyrromethane-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:divinyl-chlorophyll-a
  label: divinyl chlorophyll a
  path: data/cofactors/divinyl-chlorophyll-a.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:divinyl-chlorophyll-b
  label: divinyl chlorophyll b
  path: data/cofactors/divinyl-chlorophyll-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:dmrl-cofactor
  label: 6,7-dimethyl-8-(1-D-ribityl)lumazine (DMRL)
  path: data/cofactors/dmrl-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:echinenone
  label: echinenone
  path: data/cofactors/echinenone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:factor-iii-cobamide
  label: 5-hydroxybenzimidazolylcob(I)amide (Factor III)
  path: data/cofactors/factor-iii-cobamide.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:fadh2
  label: FADH2
  path: data/cofactors/fadh2.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:fe-coproporphyrin-iii
  label: Fe-coproporphyrin III
  path: data/cofactors/fe-coproporphyrin-iii.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferriheme-a
  label: ferriheme a
  path: data/cofactors/ferriheme-a.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferriheme-b
  label: ferriheme b
  path: data/cofactors/ferriheme-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferroheme-a
  label: ferroheme a
  path: data/cofactors/ferroheme-a.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferroheme-b
  label: ferroheme b
  path: data/cofactors/ferroheme-b.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferroheme-c
  label: ferroheme c
  path: data/cofactors/ferroheme-c.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferroheme-d1
  label: ferroheme d1
  path: data/cofactors/ferroheme-d1.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ferroheme-o
  label: ferroheme o
  path: data/cofactors/ferroheme-o.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:fmn-l-threonine
  label: FMN-L-threonine
  path: data/cofactors/fmn-l-threonine.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:fmnh2
  label: FMNH2
  path: data/cofactors/fmnh2.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:fo-deazariboflavin
  label: 7,8-didemethyl-8-hydroxy-5-deazariboflavin (FO)
  path: data/cofactors/fo-deazariboflavin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:glutathione
  label: glutathione
  path: data/cofactors/glutathione.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:heme-d-cis-diol
  label: heme d cis-diol
  path: data/cofactors/heme-d-cis-diol.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:heme-d-gamma-spirolactone
  label: cis-heme d hydroxychlorin gamma-spirolactone
  path: data/cofactors/heme-d-gamma-spirolactone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-ii
  label: iron(2+)
  path: data/cofactors/iron-ii.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-iii
  label: iron(3+)
  path: data/cofactors/iron-iii.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-iron-cofactor
  label: iron-iron cofactor (FeFeco)
  path: data/cofactors/iron-iron-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-molybdenum-cofactor
  label: iron-molybdenum cofactor (FeMoco)
  path: data/cofactors/iron-molybdenum-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-sulfur-2fe-2s
  label: '[2Fe-2S] cluster'
  path: data/cofactors/iron-sulfur-2fe-2s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-sulfur-3fe-4s
  label: '[3Fe-4S] cluster'
  path: data/cofactors/iron-sulfur-3fe-4s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-sulfur-4fe-4s
  label: '[4Fe-4S] cluster'
  path: data/cofactors/iron-sulfur-4fe-4s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-sulfur-8fe-7s
  label: '[8Fe-7S] P-cluster'
  path: data/cofactors/iron-sulfur-8fe-7s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  label: '[4Fe-2O-2S] hybrid cluster'
  path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:iron-vanadium-cofactor
  label: iron-vanadium cofactor (FeVco)
  path: data/cofactors/iron-vanadium-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:l-ascorbic-acid
  label: L-ascorbic acid
  path: data/cofactors/l-ascorbic-acid.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:l-topaquinone
  label: L-topaquinone (TPQ) residue
  path: data/cofactors/l-topaquinone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:lanthanum
  label: lanthanum(3+)
  path: data/cofactors/lanthanum.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:magnesium
  label: magnesium(2+)
  path: data/cofactors/magnesium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:menaquinone-7
  label: menaquinone-7
  path: data/cofactors/menaquinone-7.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:methylcobalamin
  label: methylcobalamin
  path: data/cofactors/methylcobalamin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mio-cofactor
  label: 4-methylideneimidazole-5-one (MIO) cofactor
  path: data/cofactors/mio-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-bis-mgd
  label: Mo(=O)-bis(molybdopterin guanine dinucleotide)
  path: data/cofactors/mo-bis-mgd.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-mcd
  label: Mo(VI)-molybdopterin cytosine dinucleotide
  path: data/cofactors/mo-mcd.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-mgd
  label: Mo(VI)-molybdopterin guanine dinucleotide
  path: data/cofactors/mo-mgd.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-molybdopterin-sulfurated
  label: Mo(VI)(=O)(=S)(OH)-molybdopterin cofactor
  path: data/cofactors/mo-molybdopterin-sulfurated.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-molybdopterin
  label: Mo(VI)O2(OH)-molybdopterin cofactor
  path: data/cofactors/mo-molybdopterin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mo-se-mcd
  label: Mo(VI)-oxido Se-molybdopterin cytosine dinucleotide(4-)
  path: data/cofactors/mo-se-mcd.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:mycothiol
  label: mycothiol
  path: data/cofactors/mycothiol.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:myo-inositol-hexakisphosphate
  label: myo-inositol hexakisphosphate (IP6)
  path: data/cofactors/myo-inositol-hexakisphosphate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nadh
  label: NADH
  path: data/cofactors/nadh.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nadp
  label: NADP(+)
  path: data/cofactors/nadp.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nadph
  label: NADPH
  path: data/cofactors/nadph.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nickel-iron-sulfur-nife4s4
  label: '[Ni-4Fe-4S] cluster'
  path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nickel-iron-sulfur-nife4s5
  label: '[Ni-4Fe-5S] cluster'
  path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:nickel-pincer-nucleotide
  label: nickel pincer nucleotide (NPN)
  path: data/cofactors/nickel-pincer-nucleotide.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:pantetheine-4-phosphate
  label: pantetheine 4'-phosphate
  path: data/cofactors/pantetheine-4-phosphate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:phylloquinone
  label: phylloquinone (vitamin K1)
  path: data/cofactors/phylloquinone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:potassium
  label: potassium(1+)
  path: data/cofactors/potassium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:premycofactocin
  label: premycofactocin
  path: data/cofactors/premycofactocin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:prenyl-fmn
  label: prenyl-FMN
  path: data/cofactors/prenyl-fmn.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:prenyl-fmnh2
  label: prenyl-FMNH2
  path: data/cofactors/prenyl-fmnh2.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:pyridoxamine-5-phosphate
  label: pyridoxamine 5'-phosphate
  path: data/cofactors/pyridoxamine-5-phosphate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:pyrroloquinoline-quinol
  label: pyrroloquinoline quinol
  path: data/cofactors/pyrroloquinoline-quinol.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:pyrroloquinoline-quinone
  label: pyrroloquinoline quinone (PQQ)
  path: data/cofactors/pyrroloquinoline-quinone.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:pyruvoyl-cofactor
  label: pyruvate (covalent pyruvoyl prosthetic group)
  path: data/cofactors/pyruvoyl-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:r-dihydrolipoamide
  label: (R)-dihydrolipoamide
  path: data/cofactors/r-dihydrolipoamide.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:r-lipoic-acid
  label: (R)-lipoic acid
  path: data/cofactors/r-lipoic-acid.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:riboflavin
  label: riboflavin
  path: data/cofactors/riboflavin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:s-adenosyl-l-methionine
  label: S-adenosyl-L-methionine zwitterion
  path: data/cofactors/s-adenosyl-l-methionine.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:siroheme
  label: siroheme
  path: data/cofactors/siroheme.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:sodium
  label: sodium(1+)
  path: data/cofactors/sodium.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:tetrahydrobiopterin
  label: sapropterin ((6R)-L-erythro-5,6,7,8-tetrahydrobiopterin)
  path: data/cofactors/tetrahydrobiopterin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:tetrahydrodictyopterin
  label: tetrahydrodictyopterin
  path: data/cofactors/tetrahydrodictyopterin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:tetrahydrofolate
  label: (6S)-5,6,7,8-tetrahydrofolic acid
  path: data/cofactors/tetrahydrofolate.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:tetrahydromonapterin
  label: tetrahydromonapterin
  path: data/cofactors/tetrahydromonapterin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:ttq-cofactor
  label: tryptophan tryptophylquinone (TTQ) cofactor
  path: data/cofactors/ttq-cofactor.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:w-bis-mgd
  label: oxotungsten-bis(molybdopterin guanine dinucleotide)
  path: data/cofactors/w-bis-mgd.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: CofactorMech:zeaxanthin
  label: zeaxanthin
  path: data/cofactors/zeaxanthin.yaml
  kind: maintained
  ownership_note: Maintained CofactorMech record, edited with the native history writer.
- target_id: provenance-accounting
  label: provenance accounting
  path: data/provenance/README.md
  kind: maintained
  ownership_note: Maintained in CofactorMech. Historical review bundles are immutable.
- target_id: citation-audit
  label: citation audit
  path: src/cofactormech/seed_audit.py
  kind: maintained
  ownership_note: Maintained in CofactorMech. Historical review bundles are immutable.
- target_id: historical-review
  label: historical review
  path: reviews/structured/20261210T084455Z-eukaryotic-model-organism-cofactor-expansion-review/review.yaml
  kind: maintained
  ownership_note: Maintained in CofactorMech. Historical review bundles are immutable.
checks:
- check_id: initial-ci
  name: Submitted revision CI
  status: passed
  required: true
  summary: GitHub reported validate-strict success; the catalogue and template validation
    were also green.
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
  - CofactorMech:myo-inositol-hexakisphosphate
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
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  - provenance-accounting
  - citation-audit
  - historical-review
  evidence_ids:
  - ci
- check_id: cross-corpus
  name: Pinned source and record identity comparison
  status: passed
  required: true
  summary: All 352 pinned target digests matched. All 118 local chemical IDs were
    distinct.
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
  - CofactorMech:myo-inositol-hexakisphosphate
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
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  evidence_ids:
  - digests
evidence:
- evidence_id: digests
  kind: validation
  reference: data/provenance/seed_sources.json
  locator: sources / source_sha256 at a740c7407a771da4df6e376180412104c05cadc0
  accessed_at: '2026-12-10T22:38:01Z'
  support: supports
  summary: Compared all 352 GitHub source digests with the original Git blobs in the
    three pinned repositories. All matched.
- evidence_id: ci
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/actions/runs/48657774929
  locator: validate-strict on the reviewed PR
  accessed_at: '2026-12-10T22:38:01Z'
  support: supports
  summary: GitHub reported success for the native gate and pinned governance check.
- evidence_id: records
  kind: record_content
  reference: data/cofactors
  locator: 104 changed records in git diff origin/main...a740c7407a771da4df6e376180412104c05cadc0
  accessed_at: '2026-12-10T22:38:01Z'
  support: context_only
  summary: Read the full changed cohort, including record identity, descriptions,
    evidence, gaps, cross-repository links and history.
- evidence_id: e25-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24364717/
  locator: Source, record field and observed discrepancy identified in issue 25
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The name and description of copper-sulfur-4cu-s label the one-sulfide species
    CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct the
    name and scope while keeping CHEBI:33730.
- evidence_id: e26-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10896222/
  locator: Source, record field and observed discrepancy identified in issue 26
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The F420 record attributes a two-electron-transfer role in cyanobacterial
    PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD
    in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy,
    and use an archaeal enzyme to support F420-dependent hydride transfer.
- evidence_id: e26-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19761261/
  locator: Source, record field and observed discrepancy identified in issue 26
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The F420 record attributes a two-electron-transfer role in cyanobacterial
    PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD
    in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy,
    and use an archaeal enzyme to support F420-dependent hydride transfer.
- evidence_id: e27-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/16664694/
  locator: Source, record field and observed discrepancy identified in issue 27
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The source pointers for these pigments do not establish each isomer-specific
    organism and protein context in the descriptions. Attach primary evidence from
    pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem
    I, and limit the descriptions to the observations.
- evidence_id: e27-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/33879791/
  locator: Source, record field and observed discrepancy identified in issue 27
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The source pointers for these pigments do not establish each isomer-specific
    organism and protein context in the descriptions. Attach primary evidence from
    pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem
    I, and limit the descriptions to the observations.
- evidence_id: e28-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20520712/
  locator: Source, record field and observed discrepancy identified in issue 28
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The F430 description treats anaerobic methane oxidation as ending in methane
    formation. Describe methane activation at the start of the reverse reaction and
    cite the primary enzymology, or restrict the example to methanogenesis.
- evidence_id: e29-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/14646074/
  locator: Source, record field and observed discrepancy identified in issue 29
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III)
    pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate.
    Cite defined states in specific examples, including evidence for ferriheme-b beyond
    the generic ontology role.
- evidence_id: e29-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/9479449/
  locator: Source, record field and observed discrepancy identified in issue 29
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III)
    pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate.
    Cite defined states in specific examples, including evidence for ferriheme-b beyond
    the generic ontology role.
- evidence_id: e30-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26083743/
  locator: Source, record field and observed discrepancy identified in issue 30
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The description calls prFMN tricyclic. UbiX forms a fourth ring, and the
    issuing ChEBI record classifies the molecule as heterotetracyclic. Correct the
    description and attach the chemical evidence.
- evidence_id: e31-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10924139/
  locator: Source, record field and observed discrepancy identified in issue 31
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The phosphopantetheine description includes citrate lyase among enzymes
    carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA.
    Remove the incorrect example and keep evidence-supported carrier proteins.
- evidence_id: e32-1
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2494526/
  locator: Source, record field and observed discrepancy identified in issue 32
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The NADPH record describes NADPH as a tightly bound catalytic cofactor
    in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor.
    NADPH is one possible reductant. Correct or remove this example.
- evidence_id: e33-1
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1850959/
  locator: Source, record field and observed discrepancy identified in issue 33
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The IP6 record extends a buried structural and catalytic role across human
    ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity
    was tested separately, and the fly assignment is by similarity. Distinguish these
    observations and the limits of evidence for direct catalysis.
- evidence_id: e34-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8621527/
  locator: Source, record field and observed discrepancy identified in issue 34
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI
    role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure
    and the reduced PQQ glucose dehydrogenase structure and narrow the language to
    their observations.
- evidence_id: e34-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/10508152/
  locator: Source, record field and observed discrepancy identified in issue 34
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI
    role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure
    and the reduced PQQ glucose dehydrogenase structure and narrow the language to
    their observations.
- evidence_id: e35-1
  kind: database
  reference: https://github.com/CultureBotAI/PathwayMech/tree/9584009d49579267233124f4a1057b9425a007d9/data/pathways
  locator: Source, record field and observed discrepancy identified in issue 35
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer
    e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd
    and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence
    in research gaps and correct the published totals.
- evidence_id: e36-1
  kind: primary_source
  reference: https://doi.org/10.1021/bi900574h
  locator: Source, record field and observed discrepancy identified in issue 36
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The NiFe4S5 description implies a required five-sulfur catalytic state
    in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures
    show variable bridging sulfide. Identify the experimentally observed enzyme and
    qualify the state.
- evidence_id: e37-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/18835579/
  locator: Source, record field and observed discrepancy identified in issue 37
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The record and provenance summary identify DH4 as the Dictyostelium PAH
    coenzyme without distinguishing the purified recombinant enzyme assay from later
    Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions
    and cite both experiments.
- evidence_id: e37-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/21871890/
  locator: Source, record field and observed discrepancy identified in issue 37
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The record and provenance summary identify DH4 as the Dictyostelium PAH
    coenzyme without distinguishing the purified recombinant enzyme assay from later
    Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions
    and cite both experiments.
- evidence_id: e38-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/16086587/
  locator: Source, record field and observed discrepancy identified in issue 38
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: Zeaxanthin occurs in dissipative IsiA aggregates, but identification among
    several pigments and aggregate spectroscopy do not establish zeaxanthin as the
    dissipative species. Scope the record to pigment association and describe the
    individual role as unresolved.
- evidence_id: e38-2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2717300/
  locator: Source, record field and observed discrepancy identified in issue 38
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: Zeaxanthin occurs in dissipative IsiA aggregates, but identification among
    several pigments and aggregate spectroscopy do not establish zeaxanthin as the
    dissipative species. Scope the record to pigment association and describe the
    individual role as unresolved.
- evidence_id: e39-1
  kind: primary_source
  reference: https://doi.org/10.1021/bi602498k
  locator: Source, record field and observed discrepancy identified in issue 39
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The SAM record describes CHEBI:59789 as directly donating an aminopropyl
    group. Decarboxylated SAM supplies that group in canonical polyamine synthesis.
    Remove or qualify the attribution.
- evidence_id: e40-1
  kind: database
  reference: https://www.rhea-db.org/rhea/15045
  locator: Source, record field and observed discrepancy identified in issue 40
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The reduced free amide CHEBI:43711 is described as the redox partner of
    free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured protein-bound
    lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free molecules.
- evidence_id: e41-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/1993669/
  locator: Source, record field and observed discrepancy identified in issue 41
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: Thermitase structures support sodium or potassium occupancy under low-calcium
    conditions and calcium occupancy at higher calcium. The cited structural evidence
    does not demonstrate sodium-specific functional activation. Correct the record
    description and the enzyme link.
- evidence_id: e42-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/14990562/
  locator: Source, record field and observed discrepancy identified in issue 42
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: The exclusion inventory states all strontium substitutions are in vitro
    and claims an absolute absence of physiological roles. Strontium was biosynthetically
    incorporated into functional cyanobacterial photosystem II under experimental
    conditions. Qualify the exclusion and its search scope in both passages.
- evidence_id: e43-1
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.M607053200
  locator: Source, record field and observed discrepancy identified in issue 43
  accessed_at: '2026-12-10T22:38:01Z'
  support: partial
  summary: UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of the
    cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt attribution
    from the experimental strain in the link basis and evidence.
- evidence_id: e44-1
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:45360
  locator: Source, record field and observed discrepancy identified in issue 44
  accessed_at: '2026-12-10T22:38:01Z'
  support: context_only
  summary: The pyruvoyl and dihydrolipoyl records distinguish the bound group from
    the free role-bearing chemical in prose. Structured chemical_id alone preserves
    only the free species, making these distinctions unavailable to consumers of identifiers.
    Evaluate a corpus-wide representation and migration for bound groups, retaining
    exact role anchors and link meanings.
- evidence_id: e44-2
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:83100
  locator: Source, record field and observed discrepancy identified in issue 44
  accessed_at: '2026-12-10T22:38:01Z'
  support: context_only
  summary: The pyruvoyl and dihydrolipoyl records distinguish the bound group from
    the free role-bearing chemical in prose. Structured chemical_id alone preserves
    only the free species, making these distinctions unavailable to consumers of identifiers.
    Evaluate a corpus-wide representation and migration for bound groups, retaining
    exact role anchors and link meanings.
- evidence_id: e45-1
  kind: record_content
  reference: https://www.ebi.ac.uk/chebi/CHEBI:17905
  locator: Source, record field and observed discrepancy identified in issue 45
  accessed_at: '2026-12-10T22:38:01Z'
  support: context_only
  summary: At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4
    selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects
    a collection even when the pointer selects one entry. Support precise valid locators
    while continuing to reject unrelated endpoints and citations from the wrong chemical.
- evidence_id: e46-1
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/pull/24/commits
  locator: Source, record field and observed discrepancy identified in issue 46
  accessed_at: '2026-12-10T22:38:01Z'
  support: context_only
  summary: The new immutable review bundles pin c946cdc and c3b393b, reachable only
    through the PR branch in an ordinary clone. The governed reader requires both
    commits and checks the original blobs. A squash followed by branch deletion removes
    those revisions from a fresh main-only clone. Make the documented gates retrieve
    and verify declared source revisions from origin when absent, preserving immutable
    reviews and failing closed on unavailable revisions.
assessments:
- assessment_id: inventory
  area: provenance
  topic: Record IDs, original blobs and source locators
  outcome: supported
  summary: Local identifiers match distinct filenames and chemical IDs. The pinned
    cross-repository file digests match. Scientific exceptions are detailed by issue.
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
  - CofactorMech:myo-inositol-hexakisphosphate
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
  - CofactorMech:r-dihydrolipoamide
  - CofactorMech:r-lipoic-acid
  - CofactorMech:riboflavin
  - CofactorMech:s-adenosyl-l-methionine
  - CofactorMech:siroheme
  - CofactorMech:sodium
  - CofactorMech:tetrahydrobiopterin
  - CofactorMech:tetrahydrodictyopterin
  - CofactorMech:tetrahydrofolate
  - CofactorMech:tetrahydromonapterin
  - CofactorMech:ttq-cofactor
  - CofactorMech:w-bis-mgd
  - CofactorMech:zeaxanthin
  evidence_ids:
  - digests
  - records
- assessment_id: assessment-25
  area: nomenclature
  topic: Distinguish the four-copper one-sulfide CuZ* center from CuZ
  outcome: concern
  summary: The name and description of copper-sulfur-4cu-s label the one-sulfide species
    CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct the
    name and scope while keeping CHEBI:33730.
  target_ids:
  - CofactorMech:copper-sulfur-4cu-s
  evidence_ids:
  - e25-1
- assessment_id: assessment-26
  area: evidence
  topic: Correct the PhrA antenna assignment in the F420 and Fo records
  outcome: concern
  summary: The F420 record attributes a two-electron-transfer role in cyanobacterial
    PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD
    in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy,
    and use an archaeal enzyme to support F420-dependent hydride transfer.
  target_ids:
  - CofactorMech:coenzyme-f420
  - CofactorMech:fo-deazariboflavin
  evidence_ids:
  - e26-1
  - e26-2
- assessment_id: assessment-27
  area: evidence
  topic: Support the Chl c1, c2 and d assignments with pigment-resolved evidence
  outcome: concern
  summary: The source pointers for these pigments do not establish each isomer-specific
    organism and protein context in the descriptions. Attach primary evidence from
    pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem
    I, and limit the descriptions to the observations.
  target_ids:
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  evidence_ids:
  - e27-1
  - e27-2
- assessment_id: assessment-28
  area: evidence
  topic: Correct the reaction direction for F430 in methane oxidation
  outcome: concern
  summary: The F430 description treats anaerobic methane oxidation as ending in methane
    formation. Describe methane activation at the start of the reverse reaction and
    cite the primary enzymology, or restrict the example to methanogenesis.
  target_ids:
  - CofactorMech:coenzyme-f430
  evidence_ids:
  - e28-1
- assessment_id: assessment-29
  area: evidence
  topic: Separate heme-b iron states from the catalytic cycle of catalase
  outcome: concern
  summary: The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III)
    pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate.
    Cite defined states in specific examples, including evidence for ferriheme-b beyond
    the generic ontology role.
  target_ids:
  - CofactorMech:ferroheme-b
  - CofactorMech:ferriheme-b
  evidence_ids:
  - e29-1
  - e29-2
- assessment_id: assessment-30
  area: evidence
  topic: Correct the ring count in prenyl-FMN
  outcome: concern
  summary: The description calls prFMN tricyclic. UbiX forms a fourth ring, and the
    issuing ChEBI record classifies the molecule as heterotetracyclic. Correct the
    description and attach the chemical evidence.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - e30-1
- assessment_id: assessment-31
  area: evidence
  topic: Correct the phosphopantetheine exemplar list
  outcome: concern
  summary: The phosphopantetheine description includes citrate lyase among enzymes
    carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA.
    Remove the incorrect example and keep evidence-supported carrier proteins.
  target_ids:
  - CofactorMech:pantetheine-4-phosphate
  evidence_ids:
  - e31-1
- assessment_id: assessment-32
  area: evidence
  topic: Separate NADPH reductant from the bound cofactor of IDI-2
  outcome: concern
  summary: The NADPH record describes NADPH as a tightly bound catalytic cofactor
    in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor.
    NADPH is one possible reductant. Correct or remove this example.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - e32-1
- assessment_id: assessment-33
  area: evidence
  topic: Scope IP6 binding and activity evidence by enzyme and organism
  outcome: concern
  summary: The IP6 record extends a buried structural and catalytic role across human
    ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity
    was tested separately, and the fly assignment is by similarity. Distinguish these
    observations and the limits of evidence for direct catalysis.
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  evidence_ids:
  - e33-1
- assessment_id: assessment-34
  area: evidence
  topic: Cite enzyme-specific evidence for HPII heme d and reduced PQQ
  outcome: concern
  summary: The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI
    role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure
    and the reduced PQQ glucose dehydrogenase structure and narrow the language to
    their observations.
  target_ids:
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:pyrroloquinoline-quinol
  evidence_ids:
  - e34-1
  - e34-2
- assessment_id: assessment-35
  area: grounding
  topic: Withdraw two exact-species pathway links unsupported by their native endpoints
  outcome: concern
  summary: The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer
    e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd
    and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence
    in research gaps and correct the published totals.
  target_ids:
  - CofactorMech:mo-mcd
  - CofactorMech:heme-d-cis-diol
  evidence_ids:
  - e35-1
- assessment_id: assessment-36
  area: evidence
  topic: Limit the five-sulfur CODH cluster claim to its structural evidence
  outcome: concern
  summary: The NiFe4S5 description implies a required five-sulfur catalytic state
    in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures
    show variable bridging sulfide. Identify the experimentally observed enzyme and
    qualify the state.
  target_ids:
  - CofactorMech:nickel-iron-sulfur-nife4s5
  evidence_ids:
  - e36-1
- assessment_id: assessment-37
  area: evidence
  topic: Distinguish DH4 utilization in vitro from the physiological PAH cofactor
  outcome: concern
  summary: The record and provenance summary identify DH4 as the Dictyostelium PAH
    coenzyme without distinguishing the purified recombinant enzyme assay from later
    Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions
    and cite both experiments.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  - provenance-accounting
  evidence_ids:
  - e37-1
  - e37-2
- assessment_id: assessment-38
  area: evidence
  topic: Distinguish IsiA-associated zeaxanthin from the assigned quenching pigment
  outcome: concern
  summary: Zeaxanthin occurs in dissipative IsiA aggregates, but identification among
    several pigments and aggregate spectroscopy do not establish zeaxanthin as the
    dissipative species. Scope the record to pigment association and describe the
    individual role as unresolved.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - e38-1
  - e38-2
- assessment_id: assessment-39
  area: evidence
  topic: Distinguish SAM from the decarboxylated aminopropyl donor
  outcome: concern
  summary: The SAM record describes CHEBI:59789 as directly donating an aminopropyl
    group. Decarboxylated SAM supplies that group in canonical polyamine synthesis.
    Remove or qualify the attribution.
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  evidence_ids:
  - e39-1
- assessment_id: assessment-40
  area: identity
  topic: Correct the chemical redox pair in the dihydrolipoamide record and accounting
  outcome: concern
  summary: The reduced free amide CHEBI:43711 is described as the redox partner of
    free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured protein-bound
    lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free molecules.
  target_ids:
  - CofactorMech:r-dihydrolipoamide
  - provenance-accounting
  evidence_ids:
  - e40-1
- assessment_id: assessment-41
  area: evidence
  topic: Limit the sodium thermitase claim to conditional structural occupancy
  outcome: concern
  summary: Thermitase structures support sodium or potassium occupancy under low-calcium
    conditions and calcium occupancy at higher calcium. The cited structural evidence
    does not demonstrate sodium-specific functional activation. Correct the record
    description and the enzyme link.
  target_ids:
  - CofactorMech:sodium
  evidence_ids:
  - e41-1
- assessment_id: assessment-42
  area: scope
  topic: Correct the in-vitro-only characterization of strontium substitution
  outcome: concern
  summary: The exclusion inventory states all strontium substitutions are in vitro
    and claims an absolute absence of physiological roles. Strontium was biosynthetically
    incorporated into functional cyanobacterial photosystem II under experimental
    conditions. Qualify the exclusion and its search scope in both passages.
  target_ids:
  - provenance-accounting
  evidence_ids:
  - e42-1
- assessment_id: assessment-43
  area: evidence
  topic: Identify the experimental strain underlying the SAM exemplar annotation
  outcome: concern
  summary: UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of the
    cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt attribution
    from the experimental strain in the link basis and evidence.
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  evidence_ids:
  - e43-1
- assessment_id: assessment-44
  area: representation
  topic: Represent the distinction between free chemical anchors and covalent residues
    in exports
  outcome: concern
  summary: The pyruvoyl and dihydrolipoyl records distinguish the bound group from
    the free role-bearing chemical in prose. Structured chemical_id alone preserves
    only the free species, making these distinctions unavailable to consumers of identifiers.
    Evaluate a corpus-wide representation and migration for bound groups, retaining
    exact role anchors and link meanings.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-dihydrolipoamide
  evidence_ids:
  - e44-1
  - e44-2
- assessment_id: assessment-45
  area: consistency
  topic: Accept a precise ChEBI MetaCyc accession locator in pathway evidence
  outcome: concern
  summary: At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4
    selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects
    a collection even when the pointer selects one entry. Support precise valid locators
    while continuing to reject unrelated endpoints and citations from the wrong chemical.
  target_ids:
  - citation-audit
  evidence_ids:
  - e45-1
- assessment_id: assessment-46
  area: provenance
  topic: Keep historical review sources verifiable after squash and branch deletion
  outcome: concern
  summary: The new immutable review bundles pin c946cdc and c3b393b, reachable only
    through the PR branch in an ordinary clone. The governed reader requires both
    commits and checks the original blobs. A squash followed by branch deletion removes
    those revisions from a fresh main-only clone. Make the documented gates retrieve
    and verify declared source revisions from origin when absent, preserving immutable
    reviews and failing closed on unavailable revisions.
  target_ids:
  - historical-review
  evidence_ids:
  - e46-1
findings:
- finding_id: issue-25
  issue_key: cofactormech-25
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: Distinguish the four-copper one-sulfide CuZ* center from CuZ
  description: The name and description of copper-sulfur-4cu-s label the one-sulfide
    species CuZ. Primary spectroscopy distinguishes CuZ* (4CuS) and CuZ (4Cu2S). Correct
    the name and scope while keeping CHEBI:33730.
  target_ids:
  - CofactorMech:copper-sulfur-4cu-s
  evidence_ids:
  - e25-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/25
- finding_id: issue-26
  issue_key: cofactormech-26
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Correct the PhrA antenna assignment in the F420 and Fo records
  description: The F420 record attributes a two-electron-transfer role in cyanobacterial
    PhrA to polyglutamylated F420. Mass spectrometry identified Fo and reduced FAD
    in that enzyme. Attribute the antenna to Fo, identify the UniProt discrepancy,
    and use an archaeal enzyme to support F420-dependent hydride transfer.
  target_ids:
  - CofactorMech:coenzyme-f420
  - CofactorMech:fo-deazariboflavin
  evidence_ids:
  - e26-1
  - e26-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/26
- finding_id: issue-27
  issue_key: cofactormech-27
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Support the Chl c1, c2 and d assignments with pigment-resolved evidence
  description: The source pointers for these pigments do not establish each isomer-specific
    organism and protein context in the descriptions. Attach primary evidence from
    pigment-resolved diatom light-harvesting complexes and Acaryochloris photosystem
    I, and limit the descriptions to the observations.
  target_ids:
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  evidence_ids:
  - e27-1
  - e27-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/27
- finding_id: issue-28
  issue_key: cofactormech-28
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Correct the reaction direction for F430 in methane oxidation
  description: The F430 description treats anaerobic methane oxidation as ending in
    methane formation. Describe methane activation at the start of the reverse reaction
    and cite the primary enzymology, or restrict the example to methanogenesis.
  target_ids:
  - CofactorMech:coenzyme-f430
  evidence_ids:
  - e28-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/28
- finding_id: issue-29
  issue_key: cofactormech-29
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Separate heme-b iron states from the catalytic cycle of catalase
  description: The ferroheme-b and ferriheme-b descriptions generalize the Fe(II)/Fe(III)
    pair to catalases and peroxidases. Resting ferric catalase forms a ferryl intermediate.
    Cite defined states in specific examples, including evidence for ferriheme-b beyond
    the generic ontology role.
  target_ids:
  - CofactorMech:ferroheme-b
  - CofactorMech:ferriheme-b
  evidence_ids:
  - e29-1
  - e29-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/29
- finding_id: issue-30
  issue_key: cofactormech-30
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Correct the ring count in prenyl-FMN
  description: The description calls prFMN tricyclic. UbiX forms a fourth ring, and
    the issuing ChEBI record classifies the molecule as heterotetracyclic. Correct
    the description and attach the chemical evidence.
  target_ids:
  - CofactorMech:prenyl-fmn
  evidence_ids:
  - e30-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/30
- finding_id: issue-31
  issue_key: cofactormech-31
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Correct the phosphopantetheine exemplar list
  description: The phosphopantetheine description includes citrate lyase among enzymes
    carrying the simple prosthetic group. Citrate lyase ACP carries phosphoribosyl-dephospho-CoA.
    Remove the incorrect example and keep evidence-supported carrier proteins.
  target_ids:
  - CofactorMech:pantetheine-4-phosphate
  evidence_ids:
  - e31-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/31
- finding_id: issue-32
  issue_key: cofactormech-32
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Separate NADPH reductant from the bound cofactor of IDI-2
  description: The NADPH record describes NADPH as a tightly bound catalytic cofactor
    in type-II isopentenyl diphosphate isomerase. Reduced FMN is the bound cofactor.
    NADPH is one possible reductant. Correct or remove this example.
  target_ids:
  - CofactorMech:nadph
  evidence_ids:
  - e32-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/32
- finding_id: issue-33
  issue_key: cofactormech-33
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Scope IP6 binding and activity evidence by enzyme and organism
  description: The IP6 record extends a buried structural and catalytic role across
    human ADAR2, yeast TAD1 and fly ADAT1. The crystal structure is human, yeast activity
    was tested separately, and the fly assignment is by similarity. Distinguish these
    observations and the limits of evidence for direct catalysis.
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  evidence_ids:
  - e33-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/33
- finding_id: issue-34
  issue_key: cofactormech-34
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cite enzyme-specific evidence for HPII heme d and reduced PQQ
  description: The gamma-spirolactone heme-d and reduced PQQ records have only a ChEBI
    role pointer as evidence for enzyme-specific descriptions. Cite the HPII structure
    and the reduced PQQ glucose dehydrogenase structure and narrow the language to
    their observations.
  target_ids:
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:pyrroloquinoline-quinol
  evidence_ids:
  - e34-1
  - e34-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/34
- finding_id: issue-35
  issue_key: cofactormech-35
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Withdraw two exact-species pathway links unsupported by their native endpoints
  description: The nicotine-degradation-ii nic-edge-096 and pyruvate-to-cytochrome-bd-oxidase-electron-transfer
    e046 edges disclaim the formula/charge or stereospecificity required by the mo-mcd
    and heme-d-cis-diol VERIFIED USED_BY links. Preserve the qualified native evidence
    in research gaps and correct the published totals.
  target_ids:
  - CofactorMech:mo-mcd
  - CofactorMech:heme-d-cis-diol
  evidence_ids:
  - e35-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/35
- finding_id: issue-36
  issue_key: cofactormech-36
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Limit the five-sulfur CODH cluster claim to its structural evidence
  description: The NiFe4S5 description implies a required five-sulfur catalytic state
    in Methanosarcina mazei. Its exemplar is a by-similarity annotation; structures
    show variable bridging sulfide. Identify the experimentally observed enzyme and
    qualify the state.
  target_ids:
  - CofactorMech:nickel-iron-sulfur-nife4s5
  evidence_ids:
  - e36-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/36
- finding_id: issue-37
  issue_key: cofactormech-37
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Distinguish DH4 utilization in vitro from the physiological PAH cofactor
  description: The record and provenance summary identify DH4 as the Dictyostelium
    PAH coenzyme without distinguishing the purified recombinant enzyme assay from
    later Ax2 genetic/pteridine evidence favoring BH4 in vivo. Correct both descriptions
    and cite both experiments.
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  - provenance-accounting
  evidence_ids:
  - e37-1
  - e37-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/37
- finding_id: issue-38
  issue_key: cofactormech-38
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Distinguish IsiA-associated zeaxanthin from the assigned quenching pigment
  description: Zeaxanthin occurs in dissipative IsiA aggregates, but identification
    among several pigments and aggregate spectroscopy do not establish zeaxanthin
    as the dissipative species. Scope the record to pigment association and describe
    the individual role as unresolved.
  target_ids:
  - CofactorMech:zeaxanthin
  evidence_ids:
  - e38-1
  - e38-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/38
- finding_id: issue-39
  issue_key: cofactormech-39
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Distinguish SAM from the decarboxylated aminopropyl donor
  description: The SAM record describes CHEBI:59789 as directly donating an aminopropyl
    group. Decarboxylated SAM supplies that group in canonical polyamine synthesis.
    Remove or qualify the attribution.
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  evidence_ids:
  - e39-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/39
- finding_id: issue-40
  issue_key: cofactormech-40
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Correct the chemical redox pair in the dihydrolipoamide record and accounting
  description: The reduced free amide CHEBI:43711 is described as the redox partner
    of free acid CHEBI:30314. Oxidation preserves the amide. Identify the measured
    protein-bound lysyl pair CHEBI:83100 and CHEBI:83099 and distinguish the free
    molecules.
  target_ids:
  - CofactorMech:r-dihydrolipoamide
  - provenance-accounting
  evidence_ids:
  - e40-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/40
- finding_id: issue-41
  issue_key: cofactormech-41
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Limit the sodium thermitase claim to conditional structural occupancy
  description: Thermitase structures support sodium or potassium occupancy under low-calcium
    conditions and calcium occupancy at higher calcium. The cited structural evidence
    does not demonstrate sodium-specific functional activation. Correct the record
    description and the enzyme link.
  target_ids:
  - CofactorMech:sodium
  evidence_ids:
  - e41-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/41
- finding_id: issue-42
  issue_key: cofactormech-42
  category: scope
  severity: minor
  status: open
  certainty: confirmed
  title: Correct the in-vitro-only characterization of strontium substitution
  description: The exclusion inventory states all strontium substitutions are in vitro
    and claims an absolute absence of physiological roles. Strontium was biosynthetically
    incorporated into functional cyanobacterial photosystem II under experimental
    conditions. Qualify the exclusion and its search scope in both passages.
  target_ids:
  - provenance-accounting
  evidence_ids:
  - e42-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/42
- finding_id: issue-43
  issue_key: cofactormech-43
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Identify the experimental strain underlying the SAM exemplar annotation
  description: UniProt C9RZ55 belongs to Geobacillus sp. Y412MC61. The methods of
    the cited primary paper describe strain 10 (DSM 13240). Distinguish the UniProt
    attribution from the experimental strain in the link basis and evidence.
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  evidence_ids:
  - e43-1
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/43
- finding_id: issue-44
  issue_key: cofactormech-44
  category: representation
  severity: minor
  status: deferred
  certainty: confirmed
  title: Represent the distinction between free chemical anchors and covalent residues
    in exports
  description: The pyruvoyl and dihydrolipoyl records distinguish the bound group
    from the free role-bearing chemical in prose. Structured chemical_id alone preserves
    only the free species, making these distinctions unavailable to consumers of identifiers.
    Evaluate a corpus-wide representation and migration for bound groups, retaining
    exact role anchors and link meanings.
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-dihydrolipoamide
  evidence_ids:
  - e44-1
  - e44-2
  ownership_note: CofactorMech native records and documentation.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/44
  disposition_reason: A structured distinction for covalent groups requires a corpus-wide
    schema and identifier decision.
- finding_id: issue-45
  issue_key: cofactormech-45
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Accept a precise ChEBI MetaCyc accession locator in pathway evidence
  description: At this head, refining the known-good CoM locator to /database_accessions/MANUAL_X_REF/4
    selects the exact MetaCyc CoM entry and makes seed_audit fail. The new code expects
    a collection even when the pointer selects one entry. Support precise valid locators
    while continuing to reject unrelated endpoints and citations from the wrong chemical.
  target_ids:
  - citation-audit
  evidence_ids:
  - e45-1
  ownership_note: CofactorMech native validation and published review provenance.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/45
- finding_id: issue-46
  issue_key: cofactormech-46
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Keep historical review sources verifiable after squash and branch deletion
  description: The new immutable review bundles pin c946cdc and c3b393b, reachable
    only through the PR branch in an ordinary clone. The governed reader requires
    both commits and checks the original blobs. A squash followed by branch deletion
    removes those revisions from a fresh main-only clone. Make the documented gates
    retrieve and verify declared source revisions from origin when absent, preserving
    immutable reviews and failing closed on unavailable revisions.
  target_ids:
  - historical-review
  evidence_ids:
  - e46-1
  ownership_note: CofactorMech native validation and published review provenance.
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/46
actions:
- action_id: action-25
  description: Distinguish the four-copper one-sulfide CuZ* center from CuZ
  finding_ids:
  - issue-25
  target_ids:
  - CofactorMech:copper-sulfur-4cu-s
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-26
  description: Correct the PhrA antenna assignment in the F420 and Fo records
  finding_ids:
  - issue-26
  target_ids:
  - CofactorMech:coenzyme-f420
  - CofactorMech:fo-deazariboflavin
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-27
  description: Support the Chl c1, c2 and d assignments with pigment-resolved evidence
  finding_ids:
  - issue-27
  target_ids:
  - CofactorMech:chlorophyll-c1
  - CofactorMech:chlorophyll-c2
  - CofactorMech:chlorophyll-d
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-28
  description: Correct the reaction direction for F430 in methane oxidation
  finding_ids:
  - issue-28
  target_ids:
  - CofactorMech:coenzyme-f430
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-29
  description: Separate heme-b iron states from the catalytic cycle of catalase
  finding_ids:
  - issue-29
  target_ids:
  - CofactorMech:ferroheme-b
  - CofactorMech:ferriheme-b
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-30
  description: Correct the ring count in prenyl-FMN
  finding_ids:
  - issue-30
  target_ids:
  - CofactorMech:prenyl-fmn
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-31
  description: Correct the phosphopantetheine exemplar list
  finding_ids:
  - issue-31
  target_ids:
  - CofactorMech:pantetheine-4-phosphate
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-32
  description: Separate NADPH reductant from the bound cofactor of IDI-2
  finding_ids:
  - issue-32
  target_ids:
  - CofactorMech:nadph
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-33
  description: Scope IP6 binding and activity evidence by enzyme and organism
  finding_ids:
  - issue-33
  target_ids:
  - CofactorMech:myo-inositol-hexakisphosphate
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-34
  description: Cite enzyme-specific evidence for HPII heme d and reduced PQQ
  finding_ids:
  - issue-34
  target_ids:
  - CofactorMech:heme-d-gamma-spirolactone
  - CofactorMech:pyrroloquinoline-quinol
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-35
  description: Withdraw two exact-species pathway links unsupported by their native
    endpoints
  finding_ids:
  - issue-35
  target_ids:
  - CofactorMech:mo-mcd
  - CofactorMech:heme-d-cis-diol
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-36
  description: Limit the five-sulfur CODH cluster claim to its structural evidence
  finding_ids:
  - issue-36
  target_ids:
  - CofactorMech:nickel-iron-sulfur-nife4s5
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-37
  description: Distinguish DH4 utilization in vitro from the physiological PAH cofactor
  finding_ids:
  - issue-37
  target_ids:
  - CofactorMech:tetrahydrodictyopterin
  - provenance-accounting
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-38
  description: Distinguish IsiA-associated zeaxanthin from the assigned quenching
    pigment
  finding_ids:
  - issue-38
  target_ids:
  - CofactorMech:zeaxanthin
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-39
  description: Distinguish SAM from the decarboxylated aminopropyl donor
  finding_ids:
  - issue-39
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-40
  description: Correct the chemical redox pair in the dihydrolipoamide record and
    accounting
  finding_ids:
  - issue-40
  target_ids:
  - CofactorMech:r-dihydrolipoamide
  - provenance-accounting
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-41
  description: Limit the sodium thermitase claim to conditional structural occupancy
  finding_ids:
  - issue-41
  target_ids:
  - CofactorMech:sodium
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-42
  description: Correct the in-vitro-only characterization of strontium substitution
  finding_ids:
  - issue-42
  target_ids:
  - provenance-accounting
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-43
  description: Identify the experimental strain underlying the SAM exemplar annotation
  finding_ids:
  - issue-43
  target_ids:
  - CofactorMech:s-adenosyl-l-methionine
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-44
  description: Represent the distinction between free chemical anchors and covalent
    residues in exports
  finding_ids:
  - issue-44
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  - CofactorMech:r-dihydrolipoamide
  ownership_note: CofactorMech native records and documentation.
  acceptance_checks:
  - Reconcile the reported discrepancy with the cited evidence and independently re-review
    the revised fields.
- action_id: action-45
  description: Accept a precise ChEBI MetaCyc accession locator in pathway evidence
  finding_ids:
  - issue-45
  target_ids:
  - citation-audit
  ownership_note: CofactorMech native validation and published review provenance.
  acceptance_checks:
  - Run the native gates and a fresh-process regression that fails on the original
    behavior.
- action_id: action-46
  description: Keep historical review sources verifiable after squash and branch deletion
  finding_ids:
  - issue-46
  target_ids:
  - historical-review
  ownership_note: CofactorMech native validation and published review provenance.
  acceptance_checks:
  - Run the native gates and a fresh-process regression that fails on the original
    behavior.
limitations:
- UniProt and ChEBI annotations have differing evidence levels. The reviewers checked
  primary papers for contested claims; this was not a primary-paper replication of
  every database annotation.
- Shared-library lookup returned no cached copy for several checked PMIDs. CBORG and
  publisher or Europe PMC sources supplied those checks.
- This report describes the submitted head. Subsequent repairs are recorded through
  issues, native history, and the final PR re-review.
```
