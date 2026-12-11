# Adversarial review of the four cofactor records and discovery notes submitted in PR 47

- Review: 20261211T031856Z-pr47-submitted-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T03:09:56Z
- Finished UTC: 2026-12-11T03:18:56Z
- Reviewer: Codex independent PR review team (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Twelve confirmed findings affect three records or their evidence and the discovery notes. The divinyl chlorophyll record has appropriate evidence qualifiers. The native and governed checks passed on the submitted PR.

## Scope And Provenance

Four new cofactor records and the discovery notes, assessed against the full PR diff with its tests, projections, histories and prior review.

Selection: Every newly added cofactor and the maintained discovery notes in the submitted PR.
Coverage: full; 5 reviewed / 5 in the declared population.
Source: git_commit at Git base f8c384f5cef95887774959501b6f9c3ec354d0de.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:adenosylpseudocobalamin | data/cofactors/adenosylpseudocobalamin.yaml | maintained | adenosylpseudocobalamin |
| CofactorMech:divinyl-chlorophyll-a-prime | data/cofactors/divinyl-chlorophyll-a-prime.yaml | maintained | divinyl-chlorophyll-a-prime |
| CofactorMech:factor-iiim-cobamide | data/cofactors/factor-iiim-cobamide.yaml | maintained | factor-iiim-cobamide |
| CofactorMech:geranylgeranyl-bacteriochlorophyll-a | data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml | maintained | geranylgeranyl-bacteriochlorophyll-a |
| discovery | data/provenance/README.md | maintained | Discovery and provenance accounting |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native and canonical gates on the submitted PR | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | The required validate-strict job passed both native and canonical steps, with 269 passing tests, three skipped tests and 22 matching governed artifacts. |
| Verify newly added source checksums and manifest prefix | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | Recomputed SHA-256 on all 21 newly cited archived payloads and compared the first 673 source entries with the base revision. |

## Scientific And Domain Assessments

### Divinyl chlorophyll a-prime and the inferred P700 binding assignment

evidence: supported. Targets: CofactorMech:divinyl-chlorophyll-a-prime.

The chemical, chromatographic and UniProt sources support the different evidence levels used in the submitted record.

### Provenance payload integrity and scope of repository changes

provenance: supported. Targets: CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery.

All newly added original payload hashes matched, and the submitted diff preserves earlier records, sidecars and governed artifacts.

### Clarify the structural grounding of Factor IIIm

grounding: concern. Targets: CofactorMech:factor-iiim-cobamide.

The Factor IIIm description calls CHEBI:157765 a precise match even as it identifies a regioisomer discrepancy in the deposited structure. The C5 and C6 methoxy species are experimentally distinguishable. Retain the source accession as the labeled Co(I) species used by UniProt, distinguish the uncoordinated lower base, and document the structural limitation with a precise evidence locator.

### Separate productive cobalt turnover from CoFeSP reactivation

evidence: concern. Targets: CofactorMech:factor-iiim-cobamide.

The Factor IIIm description and the PMID 2821001 claim and projection depict a three-state catalytic cycle. Co(I) and methyl-Co(III) carry the methyl transfer. Co(II) was observed in the as-isolated protein and requires reductive reactivation. EPR establishes base-off Co(II), while the 1987 optical evidence for methyl-Co(III) is suggestive. Correct the record, projection and provenance summary.

### Match each Factor IIIm UniProt claim to its annotated feature and evidence

evidence: concern. Targets: CofactorMech:factor-iiim-cobamide.

In the Factor IIIm record, &#96;/features/7&#96; on Q07340 describes Thr-340 alone. The claim includes residues from three other features. The FUNCTION prose has statement-level citations, and the README groups the large- and small-subunit sites under the same experimental code. Align residue, locator, citation and ECO code on each surface.

### Correct the source of the methyltransferase in the CoFeSP structure

provenance: concern. Targets: CofactorMech:factor-iiim-cobamide.

The Factor IIIm description and PMID 22419154 claim identify the entire crystallized complex as native ATCC 39073 material. Methods distinguish native CoFeSP from MeTr expressed in E. coli. Preserve the modeling caveat and distinguish the two preparations.

### Scope pseudocobalamin production and algal remodeling to the measured evidence

evidence: concern. Targets: CofactorMech:adenosylpseudocobalamin.

The adenosylpseudocobalamin description, PMID 27040778 claim and projection generalize production across marine Synechococcus and present microalgal remodeling as demonstrated. The paper reports cyano-derivatized extracts of five cultured strains, growth assays using cyano forms, and DMB-dependent rescue consistent with remodeling. Correct the organism, compound and strength of evidence.

### Support the adenosylpseudocobalamin category with evidence for the exact species

grounding: concern. Targets: CofactorMech:adenosylpseudocobalamin.

The record and its regression test require PROSTHETIC_GROUP alongside COENZYME. The cited experiments support coenzyme activity and equilibrium binding. They do not show persistent association of intact adenosylpseudocobalamin with a named enzyme. Retain the experimentally supported classification and align the corpus counts unless evidence for stable association can be documented.

### Assign the 16 repeating units to the LH1 ring

quantity: concern. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

The geranylgeranyl bacteriochlorophyll a record and Qian projection describe a 16-subunit RC–LH1 complex. The count belongs to the LH1 ring, which contains 16 αβ repeats surrounding a separate reaction center. Correct the record and source paraphrases.

### Correct the exclusion rationale for (R)-S-adenosyl-L-methionine

evidence: concern. Targets: discovery.

The follow-up exclusions in data/provenance/README.md classify CHEBI:142093 as inactive on the basis of a damage-clearance hydrolase. In yeast, Mht1 and Sam4 use age-damaged (R,S)-AdoMet as a methyl donor to homocysteine. Distinguish use in salvage from canonical SAM-dependent methylation and from the bacterial hydrolase example.

### Identify the units and limits of the UniProt discovery counts

scope: concern. Targets: discovery.

The PR and follow-up provenance describe exhaustive annotation counts of 121, 781 and 135. The retained survey groups by ChEBI identifier in the first two SPARQL queries. The third groups by distinct comment text after keyword filtering. Report these units, scope the negative result to the actual searches, and distinguish dated live database responses from the three pinned Git snapshots.

### Identify the complete Mo–MAD species in the formula comparison

identity: concern. Targets: discovery.

The Mo–MAD exclusion identifies CHEBI:231441 as MoO3 and attributes its −4 charge to that shorthand. ChEBI assigns C20H22MoN10O15P2S2 and charge −4 to the full dinucleotide complex in both records. Name the complete species and limit the structure discrepancy to the proton on the Mo-bound oxygen.

### Correct the direction and oxidation-state scope of the Tetrahymena pterin reassignment

identity: concern. Targets: discovery.

The follow-up says ciliapterin “was refuted as D-monapterin” and puts tetrahydromonapterin in apposition. The major pterin in T. pyriformis strain W was reassigned from putative L-threo-biopterin to D-monapterin. The cited identity must distinguish the pterin identified in that work from its reduced form. Clarify the exclusion of CHEBI:64241.

### Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage accounting

grounding: concern. Targets: discovery.

The follow-up lists free (R)-lipoamide among verified microbial cofactors blocked only by missing ontology roles. CHEBI:83094 is the primary carboxamide. In E. coli pyruvate dehydrogenase the cofactor is linked to a lysine side chain. Keep the free compound a candidate pending specific evidence, and name residue or variable-chain entries as such when describing the scope of this list.

## Findings

### finding-48: Clarify the structural grounding of Factor IIIm

major / open / confirmed; issue key: CofactorMech-48.

The Factor IIIm description calls CHEBI:157765 a precise match even as it identifies a regioisomer discrepancy in the deposited structure. The C5 and C6 methoxy species are experimentally distinguishable. Retain the source accession as the labeled Co(I) species used by UniProt, distinguish the uncoordinated lower base, and document the structural limitation with a precise evidence locator.

### finding-49: Separate productive cobalt turnover from CoFeSP reactivation

major / open / confirmed; issue key: CofactorMech-49.

The Factor IIIm description and the PMID 2821001 claim and projection depict a three-state catalytic cycle. Co(I) and methyl-Co(III) carry the methyl transfer. Co(II) was observed in the as-isolated protein and requires reductive reactivation. EPR establishes base-off Co(II), while the 1987 optical evidence for methyl-Co(III) is suggestive. Correct the record, projection and provenance summary.

### finding-50: Match each Factor IIIm UniProt claim to its annotated feature and evidence

minor / open / confirmed; issue key: CofactorMech-50.

In the Factor IIIm record, &#96;/features/7&#96; on Q07340 describes Thr-340 alone. The claim includes residues from three other features. The FUNCTION prose has statement-level citations, and the README groups the large- and small-subunit sites under the same experimental code. Align residue, locator, citation and ECO code on each surface.

### finding-51: Correct the source of the methyltransferase in the CoFeSP structure

major / open / confirmed; issue key: CofactorMech-51.

The Factor IIIm description and PMID 22419154 claim identify the entire crystallized complex as native ATCC 39073 material. Methods distinguish native CoFeSP from MeTr expressed in E. coli. Preserve the modeling caveat and distinguish the two preparations.

### finding-52: Scope pseudocobalamin production and algal remodeling to the measured evidence

major / open / confirmed; issue key: CofactorMech-52.

The adenosylpseudocobalamin description, PMID 27040778 claim and projection generalize production across marine Synechococcus and present microalgal remodeling as demonstrated. The paper reports cyano-derivatized extracts of five cultured strains, growth assays using cyano forms, and DMB-dependent rescue consistent with remodeling. Correct the organism, compound and strength of evidence.

### finding-53: Support the adenosylpseudocobalamin category with evidence for the exact species

major / open / confirmed; issue key: CofactorMech-53.

The record and its regression test require PROSTHETIC_GROUP alongside COENZYME. The cited experiments support coenzyme activity and equilibrium binding. They do not show persistent association of intact adenosylpseudocobalamin with a named enzyme. Retain the experimentally supported classification and align the corpus counts unless evidence for stable association can be documented.

### finding-54: Assign the 16 repeating units to the LH1 ring

minor / open / confirmed; issue key: CofactorMech-54.

The geranylgeranyl bacteriochlorophyll a record and Qian projection describe a 16-subunit RC–LH1 complex. The count belongs to the LH1 ring, which contains 16 αβ repeats surrounding a separate reaction center. Correct the record and source paraphrases.

### finding-55: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine

major / open / confirmed; issue key: CofactorMech-55.

The follow-up exclusions in data/provenance/README.md classify CHEBI:142093 as inactive on the basis of a damage-clearance hydrolase. In yeast, Mht1 and Sam4 use age-damaged (R,S)-AdoMet as a methyl donor to homocysteine. Distinguish use in salvage from canonical SAM-dependent methylation and from the bacterial hydrolase example.

### finding-56: Identify the units and limits of the UniProt discovery counts

major / open / confirmed; issue key: CofactorMech-56.

The PR and follow-up provenance describe exhaustive annotation counts of 121, 781 and 135. The retained survey groups by ChEBI identifier in the first two SPARQL queries. The third groups by distinct comment text after keyword filtering. Report these units, scope the negative result to the actual searches, and distinguish dated live database responses from the three pinned Git snapshots.

### finding-57: Identify the complete Mo–MAD species in the formula comparison

minor / open / confirmed; issue key: CofactorMech-57.

The Mo–MAD exclusion identifies CHEBI:231441 as MoO3 and attributes its −4 charge to that shorthand. ChEBI assigns C20H22MoN10O15P2S2 and charge −4 to the full dinucleotide complex in both records. Name the complete species and limit the structure discrepancy to the proton on the Mo-bound oxygen.

### finding-58: Correct the direction and oxidation-state scope of the Tetrahymena pterin reassignment

major / open / confirmed; issue key: CofactorMech-58.

The follow-up says ciliapterin “was refuted as D-monapterin” and puts tetrahydromonapterin in apposition. The major pterin in T. pyriformis strain W was reassigned from putative L-threo-biopterin to D-monapterin. The cited identity must distinguish the pterin identified in that work from its reduced form. Clarify the exclusion of CHEBI:64241.

### finding-59: Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage accounting

major / open / confirmed; issue key: CofactorMech-59.

The follow-up lists free (R)-lipoamide among verified microbial cofactors blocked only by missing ontology roles. CHEBI:83094 is the primary carboxamide. In E. coli pyruvate dehydrogenase the cofactor is linked to a lysine side chain. Keep the free compound a candidate pending specific evidence, and name residue or variable-chain entries as such when describing the scope of this list.

## Recommended Actions And Acceptance Checks

### correct-48

Clarify the structural grounding of Factor IIIm

- Describe the Co(I) accession as the labeled anchor and document the chemical drawing and lower-base caveats.

### correct-49

Separate productive cobalt turnover from CoFeSP reactivation

- Separate methyl transfer from Co(II) reactivation and qualify the assigned coordination for each state.

### correct-50

Match each Factor IIIm UniProt claim to its annotated feature and evidence

- Match residue ranges, experimental codes and citations to the individual feature or comment text that supplies them.

### correct-51

Correct the source of the methyltransferase in the CoFeSP structure

- Identify native CoFeSP and recombinant MeTr separately and retain the crystallographic modeling qualification.

### correct-52

Scope pseudocobalamin production and algal remodeling to the measured evidence

- Specify the five isolates and cyanated measurements and present DMB rescue as evidence for inferred remodeling.

### correct-53

Support the adenosylpseudocobalamin category with evidence for the exact species

- Retain supported categories and recalculate totals. Check whether the sources demonstrate persistent binding of the intact species.

### correct-54

Assign the 16 repeating units to the LH1 ring

- Apply the count of 16 to LH1 alpha-beta units surrounding the RC in both the record and its source summaries.

### correct-55

Correct the exclusion rationale for (R)-S-adenosyl-L-methionine

- Correct the stated fate of the age-damaged stereoisomer and distinguish methyl-donor and hydrolase results by organism.

### correct-56

Identify the units and limits of the UniProt discovery counts

- Identify the counted entities and search restrictions for each number and distinguish live responses from pinned Git snapshots.

### correct-57

Identify the complete Mo–MAD species in the formula comparison

- Assign formula and net charge to the complete complex and scope the discrepancy to the relevant oxygen.

### correct-58

Correct the direction and oxidation-state scope of the Tetrahymena pterin reassignment

- Correct the direction of the reassignment and distinguish aromatic pterin from the tetrahydro form.

### correct-59

Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage accounting

- Distinguish free lipoamide, the lysine-bound group and variable-chain entries before counting verified cofactor-role gaps.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| diff | https://github.com/CultureBotAI/CofactorMech/compare/98e646dd8e7af11542354945daace339dd98ebef...f8c384f5cef95887774959501b6f9c3ec354d0de; 18 changed paths in the three-dot PR diff | context_only | Four new records, eight sidecars, two documents, the source manifest, a prior review pair and regression tests make up the submitted change. Governed paths are outside this diff. |
| raw-hashes | https://github.com/CultureBotAI/CofactorMech/blob/f8c384f5cef95887774959501b6f9c3ec354d0de/data/provenance/seed_sources.json; New source entries 674 through 694, counting from one | supports | All 21 recorded SHA-256 values match the original retained response bytes: four ChEBI JSONs, three UniProt JSONs, twelve Europe PMC MED JSONs and two article XML files. The 673 baseline entries are identical. |
| ci | https://github.com/CultureBotAI/CofactorMech/actions/runs/48701758216/job/149702827155; Native checks and Canonical governance steps and checkout log | supports | PR run 48701758216 tested the merge preview 5b05a189ad3a163637569978e7f099a67b468cbb. The job reports 269 passed, three skipped and 22 governed artifacts matching the pin. |
| divinyl-uniprot | https://rest.uniprot.org/uniprotkb/Q9L4N4.json; features[15], the sequence at position 698 and comments[2] | supports | The SS120 PsaA His-698 annotation cites the HAMAP rule and the heterodimer note is inferred by similarity. |
| divinyl-pub | https://tsukuba.repo.nii.ac.jp/record/32166/files/PP_36-59.pdf; Komatsu et al. (2014), chromatography and spectroscopic identification; compare the 2016 review PMID 27334004 | supports | HPLC distinguishes the epimer. The 2016 review reports pigment detection across four Prochlorococcus strains. |
| divinyl-chebi | https://www.ebi.ac.uk/chebi/CHEBI:189420; Identity, definition, structure and cofactor role; compare CHEBI:73113 and CHEBI:189419 | supports | The primed and unprimed divinyl pigments are C13(2) epimers. |
| survey-script | cross_corpus_and_uniprot_survey.py; Retained December 2026 survey, SPARQL GROUP BY expressions and text filters; compared with the submitted follow-up sweep methods | refutes | The first two queries group by ChEBI identity. The modified-residue and crosslink query groups keyword-selected text. |
| factor-identity-source-1 | https://www.ebi.ac.uk/chebi/CHEBI:157765; ChEBI structure and corresponding C5/C6 assignments in the lower-ligand study | refutes | The reduced Co(I) accession has a drawn base-on structure. Its methoxy position relative to the tether differs from the named native cofactor. |
| factor-identity-source-2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7397103/; ChEBI structure and corresponding C5/C6 assignments in the lower-ligand study | refutes | The authors distinguish the C5 and C6 methoxy regioisomers experimentally. |
| factor-cycle-source-1 | https://pubmed.ncbi.nlm.nih.gov/2821001/; As-isolated spectrum, reduction and methylation experiments, and productive transfer versus reductive reactivation | refutes | The as-isolated Co(II) EPR signal supports a base-off state. The methylated-state optical evidence is suggestive. |
| factor-cycle-source-2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/; As-isolated spectrum, reduction and methylation experiments, and productive transfer versus reductive reactivation | refutes | Productive methyl transfer interconverts Co(I) and methyl-Co(III). Oxidized Co(II) requires reductive activation. |
| factor-locators-source-1 | https://rest.uniprot.org/uniprotkb/Q07340.json; Q07340 comments[0] and features[7]; Q07341 features[2] | refutes | Feature 7 locates Thr-340. Other binding residues have separate feature records. FUNCTION comment statements have their own evidence. |
| factor-locators-source-2 | https://rest.uniprot.org/uniprotkb/Q07341.json; Q07340 comments[0] and features[7]; Q07341 features[2] | refutes | The small-subunit Pro-188 assignment cites experimental evidence and a structure reference. |
| factor-native-source-1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/; Methods, protein preparation and cofactor modeling in PMC3326194 | refutes | The paper reports native CoFeSP purification and heterologous MeTr expression, then describes the limits on lower-base substitution in the models. |
| adenosyl-assay-source-1 | https://doi.org/10.1016/j.cub.2016.02.041; Helliwell et al., Figures 1, 2 and 4 and Discussion on undetectable products | refutes | The five cultured strains were examined after cyano derivatization. DMB-dependent growth rescue supports an inference of remodeling; intracellular corrinoids were below detection in the Chlamydomonas assay. |
| adenosyl-category-source-1 | https://pubmed.ncbi.nlm.nih.gov/221006/; Blakley et al., RNR/EPR results; Sokolovskaya et al., binding and growth experiments | refutes | The enzyme experiment demonstrates coenzyme activity and observes products formed in the active site. |
| adenosyl-category-source-2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6759758/; Blakley et al., RNR/EPR results; Sokolovskaya et al., binding and growth experiments | refutes | The study measures equilibrium binding, enzyme activity and ortholog selectivity. |
| bchl-ring-source-1 | https://pubmed.ncbi.nlm.nih.gov/12719425/; Qian et al., 9 Å projection map; PDB 7EQD Biological Assembly 1 | refutes | The 9 Å map identifies 16 repeating units in the antenna ring around the reaction center. |
| bchl-ring-source-2 | https://www.rcsb.org/structure/7EQD; Qian et al., 9 Å projection map; PDB 7EQD Biological Assembly 1 | refutes | The biological assembly comprises 16 alpha chains, 16 beta chains and one each of the three reaction-center chains. |
| sam-source-1 | https://pubmed.ncbi.nlm.nih.gov/17264075/; Homocysteine methylation experiments and the yeast salvage follow-up | refutes | Mht1 and Sam4 transfer a methyl group from the damaged stereoisomer to homocysteine. |
| sam-source-2 | https://pubmed.ncbi.nlm.nih.gov/20421295/; Homocysteine methylation experiments and the yeast salvage follow-up | refutes | Yeast metabolism of the damaged AdoMet stereoisomer is examined in vivo. |
| mo-source-1 | https://www.ebi.ac.uk/chebi/CHEBI:231441; ChEBI chemical_data and structures for the two Mo–MAD compounds | refutes | ChEBI records the full Mo–MAD complex with composition C20H22MoN10O15P2S2 and a net charge of −4. |
| mo-source-2 | https://www.ebi.ac.uk/chebi/CHEBI:231442; ChEBI chemical_data and structures for the two Mo–MAD compounds | refutes | ChEBI gives the same total formula and charge for the hydroxo-labeled record. |
| pterin-source-1 | https://pubmed.ncbi.nlm.nih.gov/1782220/; Tetrahymena pyriformis strain W pterin identification and previous assignment | refutes | The major pterin in T. pyriformis strain W was reassigned to D-monapterin. |
| role-gaps-source-1 | https://www.ebi.ac.uk/chebi/CHEBI:83094; ChEBI definition and E. coli E2 lipoyl domains | refutes | The ChEBI entry represents free (R)-lipoamide. |
| role-gaps-source-2 | https://pubmed.ncbi.nlm.nih.gov/2121129/; ChEBI definition and E. coli E2 lipoyl domains | refutes | The E2 lipoyl cofactor is attached to a lysine side chain. |

## Limits And Additional Notes

- The native *Prochlorococcus* P700 atomic structure and the methoxy substituent in the CoFeSP crystal remain experimentally unresolved by the cited work.
- The shared library did not return the pigment abstracts. Reviewers checked the original hash-matched API responses and publisher or database sources.
- The survey reconstruction covers the queries, snapshots and exclusions documented in this submission.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T031856Z-pr47-submitted-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Adversarial review of the four cofactor records and discovery notes submitted
  in PR 47
started_at: '2026-12-11T03:09:56Z'
finished_at: '2026-12-11T03:18:56Z'
reviewer:
  identity: Codex independent PR review team
  kind: agent
  independence: independent
  independence_basis: The reviewers examined the submitted Antigravity curation and
    prior review before making changes to the PR.
skill: CofactorMech record review profile, review-yaml-record, manage-identifiers,
  LBNL literature and shared-literature workflows
completion: completed
verdict: needs_curation
scientific_review: true
summary: Twelve confirmed findings affect three records or their evidence and the
  discovery notes. The divinyl chlorophyll record has appropriate evidence qualifiers.
  The native and governed checks passed on the submitted PR.
source:
  git_revision: f8c384f5cef95887774959501b6f9c3ec354d0de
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
    role: target
  - path: data/provenance/seed_sources.json
    sha256: a4840e9f2ccb616726f7a5b0e20aae11443b0b03fa504f3021b79443df640de1
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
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
  - path: reviews/structured/20261211T023830Z-microbiology-cofactor-followup-review/review.md
    sha256: 01b6cf78609b79f890ceb183d07dcc1e711e80b1a17f9bc114d82ad6b7257dc1
    role: context
  - path: reviews/structured/20261211T023830Z-microbiology-cofactor-followup-review/review.yaml
    sha256: 0ca0202bb114b7c81e7b5ca4a13b5c1fbf0629611d71b10266ea105ab1c9100a
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: 0714d6d23acda08f70e4292799be5ec65946c92fc1ca786dc4d89053e17f9ceb
    role: context
  - path: src/cofactormech/seed_audit.py
    sha256: e1add71cb45cfbcf24c3e67d62094029f513ac8d798774e94ba0862fea2a39fa
    role: context
  - path: tests/test_curated_evidence.py
    sha256: 96dc151831c58e0d9ac97a3231b3040ce6b6d6dc0e66c26e152b93b518ae2e24
    role: context
scope:
  description: Four new cofactor records and the discovery notes, assessed against
    the full PR diff with its tests, projections, histories and prior review.
  selection: Every newly added cofactor and the maintained discovery notes in the
    submitted PR.
  coverage: full
  population_size: 5
  reviewed_target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
targets:
- kind: maintained
  label: adenosylpseudocobalamin
  owner_paths:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  path: data/cofactors/adenosylpseudocobalamin.yaml
  target_id: CofactorMech:adenosylpseudocobalamin
  record_class: CofactorRecord
- kind: maintained
  label: divinyl-chlorophyll-a-prime
  owner_paths:
  - path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
  target_id: CofactorMech:divinyl-chlorophyll-a-prime
  record_class: CofactorRecord
- kind: maintained
  label: factor-iiim-cobamide
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  path: data/cofactors/factor-iiim-cobamide.yaml
  target_id: CofactorMech:factor-iiim-cobamide
  record_class: CofactorRecord
- kind: maintained
  label: geranylgeranyl-bacteriochlorophyll-a
  owner_paths:
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
  target_id: CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  record_class: CofactorRecord
- kind: maintained
  label: Discovery and provenance accounting
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  path: data/provenance/README.md
  target_id: discovery
checks:
- check_id: native-ci
  name: Native and canonical gates on the submitted PR
  status: passed
  required: true
  summary: The required validate-strict job passed both native and canonical steps,
    with 269 passing tests, three skipped tests and 22 matching governed artifacts.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - ci
  scope_note: GitHub checked the PR merge preview against the submitted base and head.
- check_id: projection-integrity
  name: Verify newly added source checksums and manifest prefix
  status: passed
  required: true
  summary: Recomputed SHA-256 on all 21 newly cited archived payloads and compared
    the first 673 source entries with the base revision.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - raw-hashes
evidence:
- evidence_id: diff
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/compare/98e646dd8e7af11542354945daace339dd98ebef...f8c384f5cef95887774959501b6f9c3ec354d0de
  locator: 18 changed paths in the three-dot PR diff
  accessed_at: '2026-12-11T03:18:56Z'
  support: context_only
  summary: Four new records, eight sidecars, two documents, the source manifest, a
    prior review pair and regression tests make up the submitted change. Governed
    paths are outside this diff.
- evidence_id: raw-hashes
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/blob/f8c384f5cef95887774959501b6f9c3ec354d0de/data/provenance/seed_sources.json
  locator: New source entries 674 through 694, counting from one
  accessed_at: '2026-12-11T03:18:56Z'
  support: supports
  summary: 'All 21 recorded SHA-256 values match the original retained response bytes:
    four ChEBI JSONs, three UniProt JSONs, twelve Europe PMC MED JSONs and two article
    XML files. The 673 baseline entries are identical.'
  snapshot_sha256: a4840e9f2ccb616726f7a5b0e20aae11443b0b03fa504f3021b79443df640de1
- evidence_id: ci
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/actions/runs/48701758216/job/149702827155
  locator: Native checks and Canonical governance steps and checkout log
  accessed_at: '2026-12-11T03:18:56Z'
  support: supports
  summary: PR run 48701758216 tested the merge preview 5b05a189ad3a163637569978e7f099a67b468cbb.
    The job reports 269 passed, three skipped and 22 governed artifacts matching the
    pin.
- evidence_id: divinyl-uniprot
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q9L4N4.json
  locator: features[15], the sequence at position 698 and comments[2]
  accessed_at: '2026-12-11T03:18:56Z'
  support: supports
  summary: The SS120 PsaA His-698 annotation cites the HAMAP rule and the heterodimer
    note is inferred by similarity.
- evidence_id: divinyl-pub
  kind: primary_source
  reference: https://tsukuba.repo.nii.ac.jp/record/32166/files/PP_36-59.pdf
  locator: Komatsu et al. (2014), chromatography and spectroscopic identification;
    compare the 2016 review PMID 27334004
  accessed_at: '2026-12-11T03:18:56Z'
  support: supports
  summary: HPLC distinguishes the epimer. The 2016 review reports pigment detection
    across four Prochlorococcus strains.
- evidence_id: divinyl-chebi
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:189420
  locator: Identity, definition, structure and cofactor role; compare CHEBI:73113
    and CHEBI:189419
  accessed_at: '2026-12-11T03:18:56Z'
  support: supports
  summary: The primed and unprimed divinyl pigments are C13(2) epimers.
- evidence_id: survey-script
  kind: record_content
  reference: cross_corpus_and_uniprot_survey.py
  locator: Retained December 2026 survey, SPARQL GROUP BY expressions and text filters;
    compared with the submitted follow-up sweep methods
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The first two queries group by ChEBI identity. The modified-residue and
    crosslink query groups keyword-selected text.
- evidence_id: factor-identity-source-1
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:157765
  locator: ChEBI structure and corresponding C5/C6 assignments in the lower-ligand
    study
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The reduced Co(I) accession has a drawn base-on structure. Its methoxy
    position relative to the tether differs from the named native cofactor.
- evidence_id: factor-identity-source-2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7397103/
  locator: ChEBI structure and corresponding C5/C6 assignments in the lower-ligand
    study
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The authors distinguish the C5 and C6 methoxy regioisomers experimentally.
- evidence_id: factor-cycle-source-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2821001/
  locator: As-isolated spectrum, reduction and methylation experiments, and productive
    transfer versus reductive reactivation
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The as-isolated Co(II) EPR signal supports a base-off state. The methylated-state
    optical evidence is suggestive.
- evidence_id: factor-cycle-source-2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/
  locator: As-isolated spectrum, reduction and methylation experiments, and productive
    transfer versus reductive reactivation
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: Productive methyl transfer interconverts Co(I) and methyl-Co(III). Oxidized
    Co(II) requires reductive activation.
- evidence_id: factor-locators-source-1
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q07340.json
  locator: Q07340 comments[0] and features[7]; Q07341 features[2]
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: Feature 7 locates Thr-340. Other binding residues have separate feature
    records. FUNCTION comment statements have their own evidence.
- evidence_id: factor-locators-source-2
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q07341.json
  locator: Q07340 comments[0] and features[7]; Q07341 features[2]
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The small-subunit Pro-188 assignment cites experimental evidence and a
    structure reference.
- evidence_id: factor-native-source-1
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/
  locator: Methods, protein preparation and cofactor modeling in PMC3326194
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The paper reports native CoFeSP purification and heterologous MeTr expression,
    then describes the limits on lower-base substitution in the models.
- evidence_id: adenosyl-assay-source-1
  kind: primary_source
  reference: https://doi.org/10.1016/j.cub.2016.02.041
  locator: Helliwell et al., Figures 1, 2 and 4 and Discussion on undetectable products
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The five cultured strains were examined after cyano derivatization. DMB-dependent
    growth rescue supports an inference of remodeling; intracellular corrinoids were
    below detection in the Chlamydomonas assay.
- evidence_id: adenosyl-category-source-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/221006/
  locator: Blakley et al., RNR/EPR results; Sokolovskaya et al., binding and growth
    experiments
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The enzyme experiment demonstrates coenzyme activity and observes products
    formed in the active site.
- evidence_id: adenosyl-category-source-2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6759758/
  locator: Blakley et al., RNR/EPR results; Sokolovskaya et al., binding and growth
    experiments
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The study measures equilibrium binding, enzyme activity and ortholog selectivity.
- evidence_id: bchl-ring-source-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/12719425/
  locator: Qian et al., 9 Å projection map; PDB 7EQD Biological Assembly 1
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The 9 Å map identifies 16 repeating units in the antenna ring around the
    reaction center.
- evidence_id: bchl-ring-source-2
  kind: database
  reference: https://www.rcsb.org/structure/7EQD
  locator: Qian et al., 9 Å projection map; PDB 7EQD Biological Assembly 1
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The biological assembly comprises 16 alpha chains, 16 beta chains and one
    each of the three reaction-center chains.
- evidence_id: sam-source-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/17264075/
  locator: Homocysteine methylation experiments and the yeast salvage follow-up
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: Mht1 and Sam4 transfer a methyl group from the damaged stereoisomer to
    homocysteine.
- evidence_id: sam-source-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20421295/
  locator: Homocysteine methylation experiments and the yeast salvage follow-up
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: Yeast metabolism of the damaged AdoMet stereoisomer is examined in vivo.
- evidence_id: mo-source-1
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:231441
  locator: ChEBI chemical_data and structures for the two Mo–MAD compounds
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: ChEBI records the full Mo–MAD complex with composition C20H22MoN10O15P2S2
    and a net charge of −4.
- evidence_id: mo-source-2
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:231442
  locator: ChEBI chemical_data and structures for the two Mo–MAD compounds
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: ChEBI gives the same total formula and charge for the hydroxo-labeled record.
- evidence_id: pterin-source-1
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/1782220/
  locator: Tetrahymena pyriformis strain W pterin identification and previous assignment
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The major pterin in T. pyriformis strain W was reassigned to D-monapterin.
- evidence_id: role-gaps-source-1
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:83094
  locator: ChEBI definition and E. coli E2 lipoyl domains
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The ChEBI entry represents free (R)-lipoamide.
- evidence_id: role-gaps-source-2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2121129/
  locator: ChEBI definition and E. coli E2 lipoyl domains
  accessed_at: '2026-12-11T03:18:56Z'
  support: refutes
  summary: The E2 lipoyl cofactor is attached to a lysine side chain.
assessments:
- assessment_id: pigment-identification
  area: evidence
  topic: Divinyl chlorophyll a-prime and the inferred P700 binding assignment
  outcome: supported
  summary: The chemical, chromatographic and UniProt sources support the different
    evidence levels used in the submitted record.
  target_ids:
  - CofactorMech:divinyl-chlorophyll-a-prime
  evidence_ids:
  - divinyl-uniprot
  - divinyl-pub
  - divinyl-chebi
- assessment_id: projection-integrity
  area: provenance
  topic: Provenance payload integrity and scope of repository changes
  outcome: supported
  summary: All newly added original payload hashes matched, and the submitted diff
    preserves earlier records, sidecars and governed artifacts.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - diff
  - raw-hashes
  - ci
- assessment_id: assess-48
  area: grounding
  topic: Clarify the structural grounding of Factor IIIm
  outcome: concern
  summary: The Factor IIIm description calls CHEBI:157765 a precise match even as
    it identifies a regioisomer discrepancy in the deposited structure. The C5 and
    C6 methoxy species are experimentally distinguishable. Retain the source accession
    as the labeled Co(I) species used by UniProt, distinguish the uncoordinated lower
    base, and document the structural limitation with a precise evidence locator.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - diff
  - factor-identity-source-1
  - factor-identity-source-2
- assessment_id: assess-49
  area: evidence
  topic: Separate productive cobalt turnover from CoFeSP reactivation
  outcome: concern
  summary: The Factor IIIm description and the PMID 2821001 claim and projection depict
    a three-state catalytic cycle. Co(I) and methyl-Co(III) carry the methyl transfer.
    Co(II) was observed in the as-isolated protein and requires reductive reactivation.
    EPR establishes base-off Co(II), while the 1987 optical evidence for methyl-Co(III)
    is suggestive. Correct the record, projection and provenance summary.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - diff
  - factor-cycle-source-1
  - factor-cycle-source-2
- assessment_id: assess-50
  area: evidence
  topic: Match each Factor IIIm UniProt claim to its annotated feature and evidence
  outcome: concern
  summary: In the Factor IIIm record, `/features/7` on Q07340 describes Thr-340 alone.
    The claim includes residues from three other features. The FUNCTION prose has
    statement-level citations, and the README groups the large- and small-subunit
    sites under the same experimental code. Align residue, locator, citation and ECO
    code on each surface.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - diff
  - factor-locators-source-1
  - factor-locators-source-2
- assessment_id: assess-51
  area: provenance
  topic: Correct the source of the methyltransferase in the CoFeSP structure
  outcome: concern
  summary: The Factor IIIm description and PMID 22419154 claim identify the entire
    crystallized complex as native ATCC 39073 material. Methods distinguish native
    CoFeSP from MeTr expressed in E. coli. Preserve the modeling caveat and distinguish
    the two preparations.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - diff
  - factor-native-source-1
- assessment_id: assess-52
  area: evidence
  topic: Scope pseudocobalamin production and algal remodeling to the measured evidence
  outcome: concern
  summary: The adenosylpseudocobalamin description, PMID 27040778 claim and projection
    generalize production across marine Synechococcus and present microalgal remodeling
    as demonstrated. The paper reports cyano-derivatized extracts of five cultured
    strains, growth assays using cyano forms, and DMB-dependent rescue consistent
    with remodeling. Correct the organism, compound and strength of evidence.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - diff
  - adenosyl-assay-source-1
- assessment_id: assess-53
  area: grounding
  topic: Support the adenosylpseudocobalamin category with evidence for the exact
    species
  outcome: concern
  summary: The record and its regression test require PROSTHETIC_GROUP alongside COENZYME.
    The cited experiments support coenzyme activity and equilibrium binding. They
    do not show persistent association of intact adenosylpseudocobalamin with a named
    enzyme. Retain the experimentally supported classification and align the corpus
    counts unless evidence for stable association can be documented.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - diff
  - adenosyl-category-source-1
  - adenosyl-category-source-2
- assessment_id: assess-54
  area: quantity
  topic: Assign the 16 repeating units to the LH1 ring
  outcome: concern
  summary: The geranylgeranyl bacteriochlorophyll a record and Qian projection describe
    a 16-subunit RC–LH1 complex. The count belongs to the LH1 ring, which contains
    16 αβ repeats surrounding a separate reaction center. Correct the record and source
    paraphrases.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - diff
  - bchl-ring-source-1
  - bchl-ring-source-2
- assessment_id: assess-55
  area: evidence
  topic: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine
  outcome: concern
  summary: The follow-up exclusions in data/provenance/README.md classify CHEBI:142093
    as inactive on the basis of a damage-clearance hydrolase. In yeast, Mht1 and Sam4
    use age-damaged (R,S)-AdoMet as a methyl donor to homocysteine. Distinguish use
    in salvage from canonical SAM-dependent methylation and from the bacterial hydrolase
    example.
  target_ids:
  - discovery
  evidence_ids:
  - diff
  - sam-source-1
  - sam-source-2
- assessment_id: assess-56
  area: scope
  topic: Identify the units and limits of the UniProt discovery counts
  outcome: concern
  summary: The PR and follow-up provenance describe exhaustive annotation counts of
    121, 781 and 135. The retained survey groups by ChEBI identifier in the first
    two SPARQL queries. The third groups by distinct comment text after keyword filtering.
    Report these units, scope the negative result to the actual searches, and distinguish
    dated live database responses from the three pinned Git snapshots.
  target_ids:
  - discovery
  evidence_ids:
  - diff
  - survey-script
- assessment_id: assess-57
  area: identity
  topic: Identify the complete Mo–MAD species in the formula comparison
  outcome: concern
  summary: The Mo–MAD exclusion identifies CHEBI:231441 as MoO3 and attributes its
    −4 charge to that shorthand. ChEBI assigns C20H22MoN10O15P2S2 and charge −4 to
    the full dinucleotide complex in both records. Name the complete species and limit
    the structure discrepancy to the proton on the Mo-bound oxygen.
  target_ids:
  - discovery
  evidence_ids:
  - diff
  - mo-source-1
  - mo-source-2
- assessment_id: assess-58
  area: identity
  topic: Correct the direction and oxidation-state scope of the Tetrahymena pterin
    reassignment
  outcome: concern
  summary: The follow-up says ciliapterin “was refuted as D-monapterin” and puts tetrahydromonapterin
    in apposition. The major pterin in T. pyriformis strain W was reassigned from
    putative L-threo-biopterin to D-monapterin. The cited identity must distinguish
    the pterin identified in that work from its reduced form. Clarify the exclusion
    of CHEBI:64241.
  target_ids:
  - discovery
  evidence_ids:
  - diff
  - pterin-source-1
- assessment_id: assess-59
  area: grounding
  topic: Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage
    accounting
  outcome: concern
  summary: The follow-up lists free (R)-lipoamide among verified microbial cofactors
    blocked only by missing ontology roles. CHEBI:83094 is the primary carboxamide.
    In E. coli pyruvate dehydrogenase the cofactor is linked to a lysine side chain.
    Keep the free compound a candidate pending specific evidence, and name residue
    or variable-chain entries as such when describing the scope of this list.
  target_ids:
  - discovery
  evidence_ids:
  - diff
  - role-gaps-source-1
  - role-gaps-source-2
findings:
- finding_id: finding-48
  issue_key: CofactorMech-48
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Clarify the structural grounding of Factor IIIm
  description: The Factor IIIm description calls CHEBI:157765 a precise match even
    as it identifies a regioisomer discrepancy in the deposited structure. The C5
    and C6 methoxy species are experimentally distinguishable. Retain the source accession
    as the labeled Co(I) species used by UniProt, distinguish the uncoordinated lower
    base, and document the structural limitation with a precise evidence locator.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  field_paths:
  - Description and chemical_id
  evidence_ids:
  - diff
  - factor-identity-source-1
  - factor-identity-source-2
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/48
- finding_id: finding-49
  issue_key: CofactorMech-49
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Separate productive cobalt turnover from CoFeSP reactivation
  description: The Factor IIIm description and the PMID 2821001 claim and projection
    depict a three-state catalytic cycle. Co(I) and methyl-Co(III) carry the methyl
    transfer. Co(II) was observed in the as-isolated protein and requires reductive
    reactivation. EPR establishes base-off Co(II), while the 1987 optical evidence
    for methyl-Co(III) is suggestive. Correct the record, projection and provenance
    summary.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  field_paths:
  - Description and evidence for PMID 2821001
  evidence_ids:
  - diff
  - factor-cycle-source-1
  - factor-cycle-source-2
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/49
- finding_id: finding-50
  issue_key: CofactorMech-50
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Match each Factor IIIm UniProt claim to its annotated feature and evidence
  description: In the Factor IIIm record, `/features/7` on Q07340 describes Thr-340
    alone. The claim includes residues from three other features. The FUNCTION prose
    has statement-level citations, and the README groups the large- and small-subunit
    sites under the same experimental code. Align residue, locator, citation and ECO
    code on each surface.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  field_paths:
  - Q07340 FUNCTION and feature 7, Q07341 feature 2 and discovery notes
  evidence_ids:
  - diff
  - factor-locators-source-1
  - factor-locators-source-2
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/50
- finding_id: finding-51
  issue_key: CofactorMech-51
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Correct the source of the methyltransferase in the CoFeSP structure
  description: The Factor IIIm description and PMID 22419154 claim identify the entire
    crystallized complex as native ATCC 39073 material. Methods distinguish native
    CoFeSP from MeTr expressed in E. coli. Preserve the modeling caveat and distinguish
    the two preparations.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  field_paths:
  - Description and evidence for PMID 22419154
  evidence_ids:
  - diff
  - factor-native-source-1
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/51
- finding_id: finding-52
  issue_key: CofactorMech-52
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Scope pseudocobalamin production and algal remodeling to the measured evidence
  description: The adenosylpseudocobalamin description, PMID 27040778 claim and projection
    generalize production across marine Synechococcus and present microalgal remodeling
    as demonstrated. The paper reports cyano-derivatized extracts of five cultured
    strains, growth assays using cyano forms, and DMB-dependent rescue consistent
    with remodeling. Correct the organism, compound and strength of evidence.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  field_paths:
  - Description and evidence for PMID 27040778
  evidence_ids:
  - diff
  - adenosyl-assay-source-1
  owner_paths:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/52
- finding_id: finding-53
  issue_key: CofactorMech-53
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Support the adenosylpseudocobalamin category with evidence for the exact
    species
  description: The record and its regression test require PROSTHETIC_GROUP alongside
    COENZYME. The cited experiments support coenzyme activity and equilibrium binding.
    They do not show persistent association of intact adenosylpseudocobalamin with
    a named enzyme. Retain the experimentally supported classification and align the
    corpus counts unless evidence for stable association can be documented.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  field_paths:
  - categories and corresponding test and category totals
  evidence_ids:
  - diff
  - adenosyl-category-source-1
  - adenosyl-category-source-2
  owner_paths:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/53
- finding_id: finding-54
  issue_key: CofactorMech-54
  category: quantity
  severity: minor
  status: open
  certainty: confirmed
  title: Assign the 16 repeating units to the LH1 ring
  description: The geranylgeranyl bacteriochlorophyll a record and Qian projection
    describe a 16-subunit RC–LH1 complex. The count belongs to the LH1 ring, which
    contains 16 αβ repeats surrounding a separate reaction center. Correct the record
    and source paraphrases.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  field_paths:
  - Description and evidence for PMIDs 12719425 and 34323477
  evidence_ids:
  - diff
  - bchl-ring-source-1
  - bchl-ring-source-2
  owner_paths:
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/54
- finding_id: finding-55
  issue_key: CofactorMech-55
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine
  description: The follow-up exclusions in data/provenance/README.md classify CHEBI:142093
    as inactive on the basis of a damage-clearance hydrolase. In yeast, Mht1 and Sam4
    use age-damaged (R,S)-AdoMet as a methyl donor to homocysteine. Distinguish use
    in salvage from canonical SAM-dependent methylation and from the bacterial hydrolase
    example.
  target_ids:
  - discovery
  field_paths:
  - Exclusion of CHEBI:142093
  evidence_ids:
  - diff
  - sam-source-1
  - sam-source-2
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/55
- finding_id: finding-56
  issue_key: CofactorMech-56
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Identify the units and limits of the UniProt discovery counts
  description: The PR and follow-up provenance describe exhaustive annotation counts
    of 121, 781 and 135. The retained survey groups by ChEBI identifier in the first
    two SPARQL queries. The third groups by distinct comment text after keyword filtering.
    Report these units, scope the negative result to the actual searches, and distinguish
    dated live database responses from the three pinned Git snapshots.
  target_ids:
  - discovery
  field_paths:
  - Follow-up sweep methods; Swiss-Prot counts
  evidence_ids:
  - diff
  - survey-script
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/56
- finding_id: finding-57
  issue_key: CofactorMech-57
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Identify the complete Mo–MAD species in the formula comparison
  description: The Mo–MAD exclusion identifies CHEBI:231441 as MoO3 and attributes
    its −4 charge to that shorthand. ChEBI assigns C20H22MoN10O15P2S2 and charge −4
    to the full dinucleotide complex in both records. Name the complete species and
    limit the structure discrepancy to the proton on the Mo-bound oxygen.
  target_ids:
  - discovery
  field_paths:
  - Mo–MAD exclusion, CHEBI:231441 and CHEBI:231442
  evidence_ids:
  - diff
  - mo-source-1
  - mo-source-2
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/57
- finding_id: finding-58
  issue_key: CofactorMech-58
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Correct the direction and oxidation-state scope of the Tetrahymena pterin
    reassignment
  description: The follow-up says ciliapterin “was refuted as D-monapterin” and puts
    tetrahydromonapterin in apposition. The major pterin in T. pyriformis strain W
    was reassigned from putative L-threo-biopterin to D-monapterin. The cited identity
    must distinguish the pterin identified in that work from its reduced form. Clarify
    the exclusion of CHEBI:64241.
  target_ids:
  - discovery
  field_paths:
  - Ciliapterin exclusion, CHEBI:64241
  evidence_ids:
  - diff
  - pterin-source-1
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/58
- finding_id: finding-59
  issue_key: CofactorMech-59
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage
    accounting
  description: The follow-up lists free (R)-lipoamide among verified microbial cofactors
    blocked only by missing ontology roles. CHEBI:83094 is the primary carboxamide.
    In E. coli pyruvate dehydrogenase the cofactor is linked to a lysine side chain.
    Keep the free compound a candidate pending specific evidence, and name residue
    or variable-chain entries as such when describing the scope of this list.
  target_ids:
  - discovery
  field_paths:
  - Candidate coverage and free (R)-lipoamide, CHEBI:83094
  evidence_ids:
  - diff
  - role-gaps-source-1
  - role-gaps-source-2
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/59
actions:
- action_id: correct-48
  description: Clarify the structural grounding of Factor IIIm
  finding_ids:
  - finding-48
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Describe the Co(I) accession as the labeled anchor and document the chemical drawing
    and lower-base caveats.
- action_id: correct-49
  description: Separate productive cobalt turnover from CoFeSP reactivation
  finding_ids:
  - finding-49
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Separate methyl transfer from Co(II) reactivation and qualify the assigned coordination
    for each state.
- action_id: correct-50
  description: Match each Factor IIIm UniProt claim to its annotated feature and evidence
  finding_ids:
  - finding-50
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Match residue ranges, experimental codes and citations to the individual feature
    or comment text that supplies them.
- action_id: correct-51
  description: Correct the source of the methyltransferase in the CoFeSP structure
  finding_ids:
  - finding-51
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  owner_paths:
  - path: data/cofactors/factor-iiim-cobamide.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Identify native CoFeSP and recombinant MeTr separately and retain the crystallographic
    modeling qualification.
- action_id: correct-52
  description: Scope pseudocobalamin production and algal remodeling to the measured
    evidence
  finding_ids:
  - finding-52
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  owner_paths:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Specify the five isolates and cyanated measurements and present DMB rescue as
    evidence for inferred remodeling.
- action_id: correct-53
  description: Support the adenosylpseudocobalamin category with evidence for the
    exact species
  finding_ids:
  - finding-53
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  owner_paths:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Retain supported categories and recalculate totals. Check whether the sources
    demonstrate persistent binding of the intact species.
- action_id: correct-54
  description: Assign the 16 repeating units to the LH1 ring
  finding_ids:
  - finding-54
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  owner_paths:
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  - repository: CultureBotAI/CofactorMech
    path: data/provenance/seed_sources.json
    role: source_projection
  acceptance_checks:
  - Apply the count of 16 to LH1 alpha-beta units surrounding the RC in both the record
    and its source summaries.
- action_id: correct-55
  description: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine
  finding_ids:
  - finding-55
  target_ids:
  - discovery
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Correct the stated fate of the age-damaged stereoisomer and distinguish methyl-donor
    and hydrolase results by organism.
- action_id: correct-56
  description: Identify the units and limits of the UniProt discovery counts
  finding_ids:
  - finding-56
  target_ids:
  - discovery
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Identify the counted entities and search restrictions for each number and distinguish
    live responses from pinned Git snapshots.
- action_id: correct-57
  description: Identify the complete Mo–MAD species in the formula comparison
  finding_ids:
  - finding-57
  target_ids:
  - discovery
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Assign formula and net charge to the complete complex and scope the discrepancy
    to the relevant oxygen.
- action_id: correct-58
  description: Correct the direction and oxidation-state scope of the Tetrahymena
    pterin reassignment
  finding_ids:
  - finding-58
  target_ids:
  - discovery
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Correct the direction of the reassignment and distinguish aromatic pterin from
    the tetrahydro form.
- action_id: correct-59
  description: Distinguish free lipoamide from the protein-bound lipoyl cofactor in
    coverage accounting
  finding_ids:
  - finding-59
  target_ids:
  - discovery
  owner_paths:
  - path: data/provenance/README.md
    repository: CultureBotAI/CofactorMech
    role: maintained_input
  acceptance_checks:
  - Distinguish free lipoamide, the lysine-bound group and variable-chain entries
    before counting verified cofactor-role gaps.
limitations:
- The native *Prochlorococcus* P700 atomic structure and the methoxy substituent in
  the CoFeSP crystal remain experimentally unresolved by the cited work.
- The shared library did not return the pigment abstracts. Reviewers checked the original
  hash-matched API responses and publisher or database sources.
- The survey reconstruction covers the queries, snapshots and exclusions documented
  in this submission.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/47
```
