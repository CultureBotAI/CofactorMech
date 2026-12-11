# Re-review of PR 47 evidence corrections

- Review: 20261211T032441Z-pr47-remediation-review
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-11T03:23:35Z
- Finished UTC: 2026-12-11T03:24:41Z
- Reviewer: Codex cross-review team (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All twelve scientific and provenance findings from the submitted PR are resolved in the reviewed correction commit.

## Scope And Provenance

Four cofactor records and the discovery notes, including the three appended histories, amended source projections and regression tests.

Selection: Revisit all five targets and every finding from the submitted-head review.
Coverage: full; 5 reviewed / 5 in the declared population.
Source: git_commit at Git base e4e05a793220a887c26e33b7242d660bd5cce882.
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
| Curated evidence tests | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | 52 tests passed. |
| Fresh-process mutation test | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | All 12 selected cases failed with the original data. The JUnit report lists twelve assertion failures and zero collection or setup errors. |
| Original-response integrity | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | 23/23 SHA-256 checks passed. The first 673 projections match the main-branch base. |
| Canonical governed-file comparison | passed | True | CofactorMech:adenosylpseudocobalamin, CofactorMech:divinyl-chlorophyll-a-prime, CofactorMech:factor-iiim-cobamide, CofactorMech:geranylgeranyl-bacteriochlorophyll-a, discovery | The local comparison reported 22 matching artifacts. |

## Scientific And Domain Assessments

### Factor IIIm annotation

identity: supported. Targets: CofactorMech:factor-iiim-cobamide.

Chemical structure, turnover, site references and sample preparation were checked against the cited structures, publications and UniProt records.

### Adenosylpseudocobalamin evidence

evidence: supported. Targets: CofactorMech:adenosylpseudocobalamin.

N7 linkage, tested cobamide forms, physiological scope and coenzyme classification agree with the measured observations.

### Native and mutant LH1 ring organization

quantity: supported. Targets: CofactorMech:geranylgeranyl-bacteriochlorophyll-a.

An independent reviewer compared the corrected native and mutant summaries with the cryo-EM and growth data.

### Discovery counts and exclusions

scope: supported. Targets: discovery.

The five discovery findings were checked against query groupings, ChEBI representations and the cited primary reports.

### Divinyl chlorophyll a-prime

evidence: supported. Targets: CofactorMech:divinyl-chlorophyll-a-prime.

Pigment detection and PsaA residue assignment remain separately qualified.

## Findings

### close-48: Clarify the structural grounding of Factor IIIm

major / resolved / confirmed; issue key: CofactorMech-48.

Reviewed CHEBI:157765 and CHEBI:157767, /default_structure/smiles; PMID 32503839.

Disposition: The native C5 assignment is distinguished from the C6 depictions, with separate locators for the two ChEBI structures.

### close-49: Separate productive cobalt turnover from CoFeSP reactivation

major / resolved / confirmed; issue key: CofactorMech-49.

Reviewed PMID 2821001 observation and PMID 22419154 catalytic-cycle summary.

Disposition: Co(I) and methyl-Co(III) carry productive transfer. Co(II) reactivation, its EPR result and the tentative optical assignment for methyl-Co(III) are identified separately.

### close-50: Match each Factor IIIm UniProt claim to its annotated feature and evidence

minor / resolved / confirmed; issue key: CofactorMech-50.

Reviewed Q07340 comments[0] and features[7]; Q07341 features[2].

Disposition: Each binding-site claim names the residue covered by its pointer, with its own ECO codes. The function claim identifies the citation attached to the methylation statement.

### close-51: Correct the source of the methyltransferase in the CoFeSP structure

major / resolved / confirmed; issue key: CofactorMech-51.

Reviewed Methods and crystallographic limitation, PMID 22419154.

Disposition: The sample description identifies native CoFeSP and recombinant MeTr. The lower-base substituents remain unresolved in the cobalamin model.

### close-52: Scope pseudocobalamin production and algal remodeling to the measured evidence

major / resolved / confirmed; issue key: CofactorMech-52.

Reviewed PMID 27040778, Figures 1, 2 and 4 and corresponding curator_summary.

Disposition: The record identifies five cyano-derivatized strains, compares cyano forms in the algal assays, and attributes remodeling to an inference from rescue. It reports the negative cellular corrinoid measurement.

### close-53: Support the adenosylpseudocobalamin category with evidence for the exact species

major / resolved / confirmed; issue key: CofactorMech-53.

Reviewed categories, revised category counts, PMID 221006 and PMID 31551329.

Disposition: The record now carries only COENZYME. RNR experiments support this role. The adenine N7 linkage is described as a glycosidic bond to ribose, separately from enzyme-site coordination.

### close-54: Assign the 16 repeating units to the LH1 ring

minor / resolved / confirmed; issue key: CofactorMech-54.

Reviewed PMIDs 12719425 and 34323477 and PDB 7EQD Biological Assembly 1.

Disposition: Both record evidence entries and both source paraphrases assign the 16 alpha-beta repeats to the LH1 ring surrounding the reaction center.

### close-55: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine

major / resolved / confirmed; issue key: CofactorMech-55.

Reviewed Exclusions, CHEBI:142093; Mht1 and Sam4 assay.

Disposition: The yeast salvage methyl-transfer result is stated alongside the distinct bacterial hydrolase route.

### close-56: Identify the units and limits of the UniProt discovery counts

major / resolved / confirmed; issue key: CofactorMech-56.

Reviewed Follow-up methods, grouping variables, species exclusions and ChEBI search termination.

Disposition: The methods report 121 and 781 distinct identifiers and 135 distinct filtered texts. They distinguish live sources from pinned corpora and specify depth 7 as the last populated level.

### close-57: Identify the complete Mo–MAD species in the formula comparison

minor / resolved / confirmed; issue key: CofactorMech-57.

Reviewed Exclusions, CHEBI:231441 and CHEBI:231442; formula, net charge and drawn oxygen.

Disposition: The common full-complex formula and charge are specified for both entries; the discrepancy is attributed to the oxygen in the hydroxo-labeled structure.

### close-58: Correct the direction and oxidation-state scope of the Tetrahymena pterin reassignment

major / resolved / confirmed; issue key: CofactorMech-58.

Reviewed Exclusions, CHEBI:64241; strain W reassignment and tepidopterin study.

Disposition: The text gives the direction of the D-monapterin reassignment and distinguishes the tetrahydro glycoside from the free candidate.

### close-59: Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage accounting

major / resolved / confirmed; issue key: CofactorMech-59.

Reviewed Candidate accounting, CHEBI:83094 and CHEBI:83099; residue and variable-chain entries.

Disposition: The free primary amide remains an unresolved candidate. The evidence for the E2-bound lysine residue is identified separately, and residue and variable-chain entries are named as such.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| proof | https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/data/provenance/seed_sources.json; Sources 674–696 (one-based), compared with the archived original responses | supports | All 23 new payload hashes matched. The base revision supplied the unchanged first 673 projections. |
| regression | https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/tests/test_curated_evidence.py; Curated-evidence module and fresh-process mutation report | supports | The module passed on the corrected commit. The 12 selected mutation cases each failed an assertion on the submitted data. |
| divinyl | https://rest.uniprot.org/uniprotkb/Q9L4N4.json; His-698 at features[15] and the P700 note in comments[2] | supports | The unchanged record retains HAMAP and similarity qualifications alongside the HPLC observations reported in PMID 27334004. |
| accept-48 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7397103/; CHEBI:157765 and CHEBI:157767, /default_structure/smiles; PMID 32503839 | supports | The native C5 assignment is distinguished from the C6 depictions, with separate locators for the two ChEBI structures. |
| accept-49 | https://pubmed.ncbi.nlm.nih.gov/2821001/; PMID 2821001 observation and PMID 22419154 catalytic-cycle summary | supports | Co(I) and methyl-Co(III) carry productive transfer. Co(II) reactivation, its EPR result and the tentative optical assignment for methyl-Co(III) are identified separately. |
| accept-50 | https://rest.uniprot.org/uniprotkb/Q07340.json; Q07340 comments[0] and features[7]; Q07341 features[2] | supports | Each binding-site claim names the residue covered by its pointer, with its own ECO codes. The function claim identifies the citation attached to the methylation statement. |
| accept-51 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/; Methods and crystallographic limitation, PMID 22419154 | supports | The sample description identifies native CoFeSP and recombinant MeTr. The lower-base substituents remain unresolved in the cobalamin model. |
| accept-52 | https://doi.org/10.1016/j.cub.2016.02.041; PMID 27040778, Figures 1, 2 and 4 and corresponding curator_summary | supports | The record identifies five cyano-derivatized strains, compares cyano forms in the algal assays, and attributes remodeling to an inference from rescue. It reports the negative cellular corrinoid measurement. |
| accept-53 | https://pubmed.ncbi.nlm.nih.gov/221006/; categories, revised category counts, PMID 221006 and PMID 31551329 | supports | The record now carries only COENZYME. RNR experiments support this role. The adenine N7 linkage is described as a glycosidic bond to ribose, separately from enzyme-site coordination. |
| accept-54 | https://www.rcsb.org/structure/7EQD; PMIDs 12719425 and 34323477 and PDB 7EQD Biological Assembly 1 | supports | Both record evidence entries and both source paraphrases assign the 16 alpha-beta repeats to the LH1 ring surrounding the reaction center. |
| accept-55 | https://pubmed.ncbi.nlm.nih.gov/17264075/; Exclusions, CHEBI:142093; Mht1 and Sam4 assay | supports | The yeast salvage methyl-transfer result is stated alongside the distinct bacterial hydrolase route. |
| accept-56 | https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/data/provenance/README.md; Follow-up methods, grouping variables, species exclusions and ChEBI search termination | supports | The methods report 121 and 781 distinct identifiers and 135 distinct filtered texts. They distinguish live sources from pinned corpora and specify depth 7 as the last populated level. |
| accept-57 | https://www.ebi.ac.uk/chebi/CHEBI:231442; Exclusions, CHEBI:231441 and CHEBI:231442; formula, net charge and drawn oxygen | supports | The common full-complex formula and charge are specified for both entries; the discrepancy is attributed to the oxygen in the hydroxo-labeled structure. |
| accept-58 | https://pubmed.ncbi.nlm.nih.gov/9468332/; Exclusions, CHEBI:64241; strain W reassignment and tepidopterin study | supports | The text gives the direction of the D-monapterin reassignment and distinguishes the tetrahydro glycoside from the free candidate. |
| accept-59 | https://pubmed.ncbi.nlm.nih.gov/2121129/; Candidate accounting, CHEBI:83094 and CHEBI:83099; residue and variable-chain entries | supports | The free primary amide remains an unresolved candidate. The evidence for the E2-bound lysine residue is identified separately, and residue and variable-chain entries are named as such. |

## Limits And Additional Notes

- The ChEBI drawing still differs from native Factor IIIm. The record identifies the discrepancy and the limited resolving power of the crystal structure.
- The review covers scientific dispositions at the correction commit. The complete test and release-gate results are tracked separately on PR 47.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T032441Z-pr47-remediation-review
kind: batch
repository: CultureBotAI/CofactorMech
title: Re-review of PR 47 evidence corrections
started_at: '2026-12-11T03:23:35Z'
finished_at: '2026-12-11T03:24:41Z'
reviewer:
  identity: Codex cross-review team
  kind: agent
  independence: independent
  independence_basis: A separate reviewer inspected both corrinoid fixes, another
    reviewed the pigment fix, and the discovery corrections received a separate scientific
    check. The disposition review examined the committed files and their source locators.
skill: CofactorMech record review profile and LBNL literature review workflow
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All twelve scientific and provenance findings from the submitted PR are resolved
  in the reviewed correction commit.
source:
  git_revision: e4e05a793220a887c26e33b7242d660bd5cce882
  state: git_commit
  inputs:
  - path: data/cofactors/adenosylpseudocobalamin.yaml
    sha256: f793de84d414ecefe095248e6237c5dd8dc02ea377158e4af1ef86a96835dd46
    role: target
  - path: data/cofactors/divinyl-chlorophyll-a-prime.yaml
    sha256: a241be61fdf9a8e10323349b4cb805f3b5fd648cc69f8e1a16d5c93408532fde
    role: target
  - path: data/cofactors/factor-iiim-cobamide.yaml
    sha256: 50c635a793cf9ea5f4b46f4d83a2d9357a2930098a377ff7b8d79432c0ec69b0
    role: target
  - path: data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml
    sha256: 18618437c11b8087458ac17aa7daf1b8a67bd99c3804a07b0d5535102e096a20
    role: target
  - path: data/provenance/README.md
    sha256: 51c5223062dc869c8548b0aead0e6859bcbc625698d8ca4849bc8a75b60d263d
    role: target
  - path: data/provenance/seed_sources.json
    sha256: a90545e6cec930f2c338d8b88ea98223fc75d93a3f9957029e20755a456af0f4
    role: context
  - path: docs/record-review-profile.md
    sha256: d083d068553dd81d614041572b1181954676f43ca251a88a622936893e872210
    role: context
  - path: history/records/adenosylpseudocobalamin/2026-12-11T031926Z-codex-9cc9f6.yaml
    sha256: 33a3ad6032875a09ac97b494bb6e61db0a9deee4256c30d64a1bf72695d0e238
    role: context
  - path: history/records/factor-iiim-cobamide/2026-12-11T032032Z-codex-f3aeca.yaml
    sha256: 1da5958a9f398dcbe020b54821f53fb358be01914b12a41d98bde4c3eb6db3ca
    role: context
  - path: history/records/geranylgeranyl-bacteriochlorophyll-a/2026-12-11T031805Z-codex-09ee0c.yaml
    sha256: 125d9c2c6b47db64442d7435443110ae4078944b5d1bbd45a3d0f1405b986d71
    role: context
  - path: reviews/structured/20261211T031856Z-pr47-submitted-review/review.md
    sha256: 3c38c781a44c959b8258b63713bb048aa33d01c94df5bde864ab52a56a71fc25
    role: context
  - path: reviews/structured/20261211T031856Z-pr47-submitted-review/review.yaml
    sha256: 8fd0bef3312b44916d617cb4f3bd20d866942d602bd9285ac428a9a1a4fba0ff
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: 0714d6d23acda08f70e4292799be5ec65946c92fc1ca786dc4d89053e17f9ceb
    role: context
  - path: tests/test_curated_evidence.py
    sha256: ff04c8bfe5457ac2ae1d9360a023b296216f33b2787f2efd4d976cc5e5fb13fa
    role: context
scope:
  description: Four cofactor records and the discovery notes, including the three
    appended histories, amended source projections and regression tests.
  selection: Revisit all five targets and every finding from the submitted-head review.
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
- check_id: corrected-evidence
  name: Curated evidence tests
  required: true
  status: passed
  summary: 52 tests passed.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - regression
  command: .venv/bin/python -m pytest -q tests/test_curated_evidence.py
  exit_code: 0
- check_id: mutation
  name: Fresh-process mutation test
  required: true
  status: passed
  summary: All 12 selected cases failed with the original data. The JUnit report lists
    twelve assertion failures and zero collection or setup errors.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - regression
- check_id: hashes
  name: Original-response integrity
  required: true
  status: passed
  summary: 23/23 SHA-256 checks passed. The first 673 projections match the main-branch
    base.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
  evidence_ids:
  - proof
- check_id: vendored
  name: Canonical governed-file comparison
  required: true
  status: passed
  summary: The local comparison reported 22 matching artifacts.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  - CofactorMech:divinyl-chlorophyll-a-prime
  - CofactorMech:factor-iiim-cobamide
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  - discovery
evidence:
- evidence_id: proof
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/data/provenance/seed_sources.json
  locator: Sources 674–696 (one-based), compared with the archived original responses
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: All 23 new payload hashes matched. The base revision supplied the unchanged
    first 673 projections.
  snapshot_sha256: a90545e6cec930f2c338d8b88ea98223fc75d93a3f9957029e20755a456af0f4
- evidence_id: regression
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/tests/test_curated_evidence.py
  locator: Curated-evidence module and fresh-process mutation report
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The module passed on the corrected commit. The 12 selected mutation cases
    each failed an assertion on the submitted data.
- evidence_id: divinyl
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q9L4N4.json
  locator: His-698 at features[15] and the P700 note in comments[2]
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The unchanged record retains HAMAP and similarity qualifications alongside
    the HPLC observations reported in PMID 27334004.
- evidence_id: accept-48
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7397103/
  locator: CHEBI:157765 and CHEBI:157767, /default_structure/smiles; PMID 32503839
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The native C5 assignment is distinguished from the C6 depictions, with
    separate locators for the two ChEBI structures.
- evidence_id: accept-49
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2821001/
  locator: PMID 2821001 observation and PMID 22419154 catalytic-cycle summary
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: Co(I) and methyl-Co(III) carry productive transfer. Co(II) reactivation,
    its EPR result and the tentative optical assignment for methyl-Co(III) are identified
    separately.
- evidence_id: accept-50
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q07340.json
  locator: Q07340 comments[0] and features[7]; Q07341 features[2]
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: Each binding-site claim names the residue covered by its pointer, with
    its own ECO codes. The function claim identifies the citation attached to the
    methylation statement.
- evidence_id: accept-51
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3326194/
  locator: Methods and crystallographic limitation, PMID 22419154
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The sample description identifies native CoFeSP and recombinant MeTr. The
    lower-base substituents remain unresolved in the cobalamin model.
- evidence_id: accept-52
  kind: primary_source
  reference: https://doi.org/10.1016/j.cub.2016.02.041
  locator: PMID 27040778, Figures 1, 2 and 4 and corresponding curator_summary
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The record identifies five cyano-derivatized strains, compares cyano forms
    in the algal assays, and attributes remodeling to an inference from rescue. It
    reports the negative cellular corrinoid measurement.
- evidence_id: accept-53
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/221006/
  locator: categories, revised category counts, PMID 221006 and PMID 31551329
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The record now carries only COENZYME. RNR experiments support this role.
    The adenine N7 linkage is described as a glycosidic bond to ribose, separately
    from enzyme-site coordination.
- evidence_id: accept-54
  kind: database
  reference: https://www.rcsb.org/structure/7EQD
  locator: PMIDs 12719425 and 34323477 and PDB 7EQD Biological Assembly 1
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: Both record evidence entries and both source paraphrases assign the 16
    alpha-beta repeats to the LH1 ring surrounding the reaction center.
- evidence_id: accept-55
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/17264075/
  locator: Exclusions, CHEBI:142093; Mht1 and Sam4 assay
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The yeast salvage methyl-transfer result is stated alongside the distinct
    bacterial hydrolase route.
- evidence_id: accept-56
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/e4e05a793220a887c26e33b7242d660bd5cce882/data/provenance/README.md
  locator: Follow-up methods, grouping variables, species exclusions and ChEBI search
    termination
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The methods report 121 and 781 distinct identifiers and 135 distinct filtered
    texts. They distinguish live sources from pinned corpora and specify depth 7 as
    the last populated level.
- evidence_id: accept-57
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:231442
  locator: Exclusions, CHEBI:231441 and CHEBI:231442; formula, net charge and drawn
    oxygen
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The common full-complex formula and charge are specified for both entries;
    the discrepancy is attributed to the oxygen in the hydroxo-labeled structure.
- evidence_id: accept-58
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/9468332/
  locator: Exclusions, CHEBI:64241; strain W reassignment and tepidopterin study
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The text gives the direction of the D-monapterin reassignment and distinguishes
    the tetrahydro glycoside from the free candidate.
- evidence_id: accept-59
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2121129/
  locator: Candidate accounting, CHEBI:83094 and CHEBI:83099; residue and variable-chain
    entries
  accessed_at: '2026-12-11T03:24:41Z'
  support: supports
  summary: The free primary amide remains an unresolved candidate. The evidence for
    the E2-bound lysine residue is identified separately, and residue and variable-chain
    entries are named as such.
assessments:
- assessment_id: factor
  area: identity
  topic: Factor IIIm annotation
  outcome: supported
  summary: Chemical structure, turnover, site references and sample preparation were
    checked against the cited structures, publications and UniProt records.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - accept-48
  - accept-49
  - accept-50
  - accept-51
- assessment_id: adenosyl
  area: evidence
  topic: Adenosylpseudocobalamin evidence
  outcome: supported
  summary: N7 linkage, tested cobamide forms, physiological scope and coenzyme classification
    agree with the measured observations.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - accept-52
  - accept-53
- assessment_id: bacteriochlorophyll
  area: quantity
  topic: Native and mutant LH1 ring organization
  outcome: supported
  summary: An independent reviewer compared the corrected native and mutant summaries
    with the cryo-EM and growth data.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - accept-54
- assessment_id: coverage
  area: scope
  topic: Discovery counts and exclusions
  outcome: supported
  summary: The five discovery findings were checked against query groupings, ChEBI
    representations and the cited primary reports.
  target_ids:
  - discovery
  evidence_ids:
  - accept-55
  - accept-56
  - accept-57
  - accept-58
  - accept-59
- assessment_id: divinyl
  area: evidence
  topic: Divinyl chlorophyll a-prime
  outcome: supported
  summary: Pigment detection and PsaA residue assignment remain separately qualified.
  target_ids:
  - CofactorMech:divinyl-chlorophyll-a-prime
  evidence_ids:
  - divinyl
findings:
- finding_id: close-48
  issue_key: CofactorMech-48
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Clarify the structural grounding of Factor IIIm
  description: Reviewed CHEBI:157765 and CHEBI:157767, /default_structure/smiles;
    PMID 32503839.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - accept-48
  ownership_note: Maintained in data/cofactors/factor-iiim-cobamide.yaml.
  disposition_reason: The native C5 assignment is distinguished from the C6 depictions,
    with separate locators for the two ChEBI structures.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-48
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/48
- finding_id: close-49
  issue_key: CofactorMech-49
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Separate productive cobalt turnover from CoFeSP reactivation
  description: Reviewed PMID 2821001 observation and PMID 22419154 catalytic-cycle
    summary.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - accept-49
  ownership_note: Maintained in data/cofactors/factor-iiim-cobamide.yaml.
  disposition_reason: Co(I) and methyl-Co(III) carry productive transfer. Co(II) reactivation,
    its EPR result and the tentative optical assignment for methyl-Co(III) are identified
    separately.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-49
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/49
- finding_id: close-50
  issue_key: CofactorMech-50
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Match each Factor IIIm UniProt claim to its annotated feature and evidence
  description: Reviewed Q07340 comments[0] and features[7]; Q07341 features[2].
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - accept-50
  ownership_note: Maintained in data/cofactors/factor-iiim-cobamide.yaml.
  disposition_reason: Each binding-site claim names the residue covered by its pointer,
    with its own ECO codes. The function claim identifies the citation attached to
    the methylation statement.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-50
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/50
- finding_id: close-51
  issue_key: CofactorMech-51
  category: provenance
  severity: major
  status: resolved
  certainty: confirmed
  title: Correct the source of the methyltransferase in the CoFeSP structure
  description: Reviewed Methods and crystallographic limitation, PMID 22419154.
  target_ids:
  - CofactorMech:factor-iiim-cobamide
  evidence_ids:
  - accept-51
  ownership_note: Maintained in data/cofactors/factor-iiim-cobamide.yaml.
  disposition_reason: The sample description identifies native CoFeSP and recombinant
    MeTr. The lower-base substituents remain unresolved in the cobalamin model.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-51
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/51
- finding_id: close-52
  issue_key: CofactorMech-52
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Scope pseudocobalamin production and algal remodeling to the measured evidence
  description: Reviewed PMID 27040778, Figures 1, 2 and 4 and corresponding curator_summary.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - accept-52
  ownership_note: Maintained in data/cofactors/adenosylpseudocobalamin.yaml.
  disposition_reason: The record identifies five cyano-derivatized strains, compares
    cyano forms in the algal assays, and attributes remodeling to an inference from
    rescue. It reports the negative cellular corrinoid measurement.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-52
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/52
- finding_id: close-53
  issue_key: CofactorMech-53
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Support the adenosylpseudocobalamin category with evidence for the exact
    species
  description: Reviewed categories, revised category counts, PMID 221006 and PMID
    31551329.
  target_ids:
  - CofactorMech:adenosylpseudocobalamin
  evidence_ids:
  - accept-53
  ownership_note: Maintained in data/cofactors/adenosylpseudocobalamin.yaml.
  disposition_reason: The record now carries only COENZYME. RNR experiments support
    this role. The adenine N7 linkage is described as a glycosidic bond to ribose,
    separately from enzyme-site coordination.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-53
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/53
- finding_id: close-54
  issue_key: CofactorMech-54
  category: quantity
  severity: minor
  status: resolved
  certainty: confirmed
  title: Assign the 16 repeating units to the LH1 ring
  description: Reviewed PMIDs 12719425 and 34323477 and PDB 7EQD Biological Assembly
    1.
  target_ids:
  - CofactorMech:geranylgeranyl-bacteriochlorophyll-a
  evidence_ids:
  - accept-54
  ownership_note: Maintained in data/cofactors/geranylgeranyl-bacteriochlorophyll-a.yaml.
  disposition_reason: Both record evidence entries and both source paraphrases assign
    the 16 alpha-beta repeats to the LH1 ring surrounding the reaction center.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-54
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/54
- finding_id: close-55
  issue_key: CofactorMech-55
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Correct the exclusion rationale for (R)-S-adenosyl-L-methionine
  description: Reviewed Exclusions, CHEBI:142093; Mht1 and Sam4 assay.
  target_ids:
  - discovery
  evidence_ids:
  - accept-55
  ownership_note: Maintained in data/provenance/README.md.
  disposition_reason: The yeast salvage methyl-transfer result is stated alongside
    the distinct bacterial hydrolase route.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-55
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/55
- finding_id: close-56
  issue_key: CofactorMech-56
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Identify the units and limits of the UniProt discovery counts
  description: Reviewed Follow-up methods, grouping variables, species exclusions
    and ChEBI search termination.
  target_ids:
  - discovery
  evidence_ids:
  - accept-56
  ownership_note: Maintained in data/provenance/README.md.
  disposition_reason: The methods report 121 and 781 distinct identifiers and 135
    distinct filtered texts. They distinguish live sources from pinned corpora and
    specify depth 7 as the last populated level.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-56
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/56
- finding_id: close-57
  issue_key: CofactorMech-57
  category: identity
  severity: minor
  status: resolved
  certainty: confirmed
  title: Identify the complete Mo–MAD species in the formula comparison
  description: Reviewed Exclusions, CHEBI:231441 and CHEBI:231442; formula, net charge
    and drawn oxygen.
  target_ids:
  - discovery
  evidence_ids:
  - accept-57
  ownership_note: Maintained in data/provenance/README.md.
  disposition_reason: The common full-complex formula and charge are specified for
    both entries; the discrepancy is attributed to the oxygen in the hydroxo-labeled
    structure.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-57
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/57
- finding_id: close-58
  issue_key: CofactorMech-58
  category: identity
  severity: major
  status: resolved
  certainty: confirmed
  title: Correct the direction and oxidation-state scope of the Tetrahymena pterin
    reassignment
  description: Reviewed Exclusions, CHEBI:64241; strain W reassignment and tepidopterin
    study.
  target_ids:
  - discovery
  evidence_ids:
  - accept-58
  ownership_note: Maintained in data/provenance/README.md.
  disposition_reason: The text gives the direction of the D-monapterin reassignment
    and distinguishes the tetrahydro glycoside from the free candidate.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-58
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/58
- finding_id: close-59
  issue_key: CofactorMech-59
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Distinguish free lipoamide from the protein-bound lipoyl cofactor in coverage
    accounting
  description: Reviewed Candidate accounting, CHEBI:83094 and CHEBI:83099; residue
    and variable-chain entries.
  target_ids:
  - discovery
  evidence_ids:
  - accept-59
  ownership_note: Maintained in data/provenance/README.md.
  disposition_reason: The free primary amide remains an unresolved candidate. The
    evidence for the E2-bound lysine residue is identified separately, and residue
    and variable-chain entries are named as such.
  previous_occurrences:
  - repository: CultureBotAI/CofactorMech
    review_id: 20261211T031856Z-pr47-submitted-review
    finding_id: finding-59
  external_issues:
  - https://github.com/CultureBotAI/CofactorMech/issues/59
actions: []
limitations:
- The ChEBI drawing still differs from native Factor IIIm. The record identifies the
  discrepancy and the limited resolving power of the crystal structure.
- The review covers scientific dispositions at the correction commit. The complete
  test and release-gate results are tracked separately on PR 47.
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T031856Z-pr47-submitted-review
  relationship: Reassesses every submitted finding after remediation.
links:
- https://github.com/CultureBotAI/CofactorMech/pull/47
```
