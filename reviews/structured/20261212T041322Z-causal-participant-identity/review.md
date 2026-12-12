# Independent review of corrected causal graph participant identities

- Review: 20261212T041322Z-causal-participant-identity
- Repository: CultureBotAI/CofactorMech
- Started UTC: 2026-12-12T04:04:42Z
- Finished UTC: 2026-12-12T04:13:22Z
- Reviewer: Codex PR 23 independent corpus reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 15 corrected record anchors distinguish the owning record reference from the studied participant. The graph relation evidence and scope are preserved for each record. This review verifies the changes for issue #74.

## Scope And Provenance

Chemical identity at corrected cofactor nodes and the associated history delta.

Selection: Every maintained cofactor record carrying reference_chemical_id at revision 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9.
Coverage: full; 15 reviewed / 15 in the declared population.
Source: git_commit at Git base 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CofactorMech:cob-iii-alamin | data/cofactors/cob-iii-alamin.yaml # /causal_graphs | maintained | cob(III)alamin |
| CofactorMech:cobalamin | data/cofactors/cobalamin.yaml # /causal_graphs | maintained | cobalamin |
| CofactorMech:dipyrromethane-cofactor | data/cofactors/dipyrromethane-cofactor.yaml # /causal_graphs | maintained | dipyrromethane cofactor |
| CofactorMech:ferroheme-c | data/cofactors/ferroheme-c.yaml # /causal_graphs | maintained | ferroheme c |
| CofactorMech:fmn-l-threonine | data/cofactors/fmn-l-threonine.yaml # /causal_graphs | maintained | FMN-L-threonine |
| CofactorMech:iron-sulfur-2fe-2s | data/cofactors/iron-sulfur-2fe-2s.yaml # /causal_graphs | maintained | [2Fe-2S] cluster |
| CofactorMech:iron-sulfur-3fe-4s | data/cofactors/iron-sulfur-3fe-4s.yaml # /causal_graphs | maintained | [3Fe-4S] cluster |
| CofactorMech:iron-sulfur-4fe-4s | data/cofactors/iron-sulfur-4fe-4s.yaml # /causal_graphs | maintained | [4Fe-4S] cluster |
| CofactorMech:iron-sulfur-8fe-7s | data/cofactors/iron-sulfur-8fe-7s.yaml # /causal_graphs | maintained | [8Fe-7S] P-cluster |
| CofactorMech:iron-sulfur-oxygen-4fe-2o-2s | data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml # /causal_graphs | maintained | [4Fe-2O-2S] hybrid cluster |
| CofactorMech:mo-molybdopterin | data/cofactors/mo-molybdopterin.yaml # /causal_graphs | maintained | Mo(VI)O2(OH)-molybdopterin cofactor |
| CofactorMech:nickel-iron-sulfur-nife4s4 | data/cofactors/nickel-iron-sulfur-nife4s4.yaml # /causal_graphs | maintained | [Ni-4Fe-4S] cluster |
| CofactorMech:nickel-iron-sulfur-nife4s5 | data/cofactors/nickel-iron-sulfur-nife4s5.yaml # /causal_graphs | maintained | [Ni-4Fe-5S] cluster |
| CofactorMech:pantetheine-4-phosphate | data/cofactors/pantetheine-4-phosphate.yaml # /causal_graphs | maintained | pantetheine 4'-phosphate |
| CofactorMech:pyruvoyl-cofactor | data/cofactors/pyruvoyl-cofactor.yaml # /causal_graphs | maintained | pyruvate (covalent pyruvoyl prosthetic group) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| .venv/bin/python .temp/pr23-form-review/inspect.py | passed | True | CofactorMech:cob-iii-alamin, CofactorMech:cobalamin, CofactorMech:dipyrromethane-cofactor, CofactorMech:ferroheme-c, CofactorMech:fmn-l-threonine, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:mo-molybdopterin, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:pantetheine-4-phosphate, CofactorMech:pyruvoyl-cofactor | Every selected record and contextual input matches its immutable revision. The 117 graphs retain their earlier edge evidence. All corrected records have one matching AI-attributed sidecar. |
| just check | passed | True | CofactorMech:cob-iii-alamin, CofactorMech:cobalamin, CofactorMech:dipyrromethane-cofactor, CofactorMech:ferroheme-c, CofactorMech:fmn-l-threonine, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:mo-molybdopterin, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:pantetheine-4-phosphate, CofactorMech:pyruvoyl-cofactor | The hosted native lint, schema, record, source and history checks and tests passed on the scientific input. |
| just check-vendored | passed | True | CofactorMech:cob-iii-alamin, CofactorMech:cobalamin, CofactorMech:dipyrromethane-cofactor, CofactorMech:ferroheme-c, CofactorMech:fmn-l-threonine, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:mo-molybdopterin, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:pantetheine-4-phosphate, CofactorMech:pyruvoyl-cofactor | The hosted canonical governance check passed on the same source commit. |

## Scientific And Domain Assessments

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:cob-iii-alamin.

The material assayed by PduS was hydroxocobalamin. Its hydroxyl axial ligand distinguishes the substrate from the bare Co(III) corrinoid reference. The native coverage notes name the hydroxocobalamin accession.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:cobalamin.

Cob(I)alamin is the reduced substrate of the adenosylation reaction. The pinned ChEBI projection lists this entity as a member of the broader cobalamin class. The separate product retains its own accession.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:dipyrromethane-cofactor.

The NMR study assigns a cysteine linkage to one pyrrole of the dipyrromethane in the enzyme. The isolated dipyrromethane reference supplies its chemical context. The linkage evidence supports a descriptive participant label.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:ferroheme-c.

The ferrous cytochrome c551 preparation contains the cysteine-linked heme. The structural analysis compares models with and without heme–peptide constraints. The thiol-capped chemical reference is a different form from the protein thioether.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:fmn-l-threonine.

The mass spectrometry study assigns FMN to threonine residues in NqrB and NqrC. The pinned ChEBI relation explicitly identifies CHEBI:74346 as the residue derived from the free amino acid CHEBI:74347.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:iron-sulfur-2fe-2s.

The structure is of an oxidized ferredoxin with a cysteine-coordinated diiron–disulfide core. ChEBI records several redox children of the generic diiron–disulfide class. The graph now uses the class as a reference.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:iron-sulfur-3fe-4s.

The oxidized ferredoxin contains a protein-coordinated three-iron/four-sulfide site. The pinned ChEBI entry groups several electronic forms. The reference preserves the class without assigning a more specific accession.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:iron-sulfur-4fe-4s.

The measured structural cubane and the reduced enzyme in the separate radical-generation experiment share a reference class. A reference-only assignment avoids requiring a single charge-specific ChEBI form for the preparations.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:iron-sulfur-8fe-7s.

The study found the eight-iron/seven-inorganic-sulfur core in two preparations with changes in coordination and redox state. Their common record label is a valid reference despite the ligand-inclusive formula in the pinned ChEBI representation.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s.

The structural model resolves the asymmetric mixed sulfido/oxo hybrid core and describes a further disordered bridging ligand. The H2Fe4O2S2 reference supplies the core assignment, with the bound-site microstate left open.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:mo-molybdopterin.

The inactive desulfo XDH preparation and the 2W3R deposition support dioxo-hydroxo cofactor association. The remediated DYI representation uses a different formal charge. The record scaffold remains a reference and the graph retains its charge and valence limits.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:nickel-iron-sulfur-nife4s4.

The structure identifies a NiFe3S4 cubane associated with a mononuclear iron and protein coordination. The H3Fe4NiS4 depiction supplies a core reference. The hydrogen caps belong to the reference depiction.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:nickel-iron-sulfur-nife4s5.

The reduced enzyme contains a five-sulfur C-cluster with a four-sulfur environment around nickel. The H4Fe4NiS5 reference records this stoichiometry. The bound hydrogen count and individual metal valences remain unresolved.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:pantetheine-4-phosphate.

The synthase transfers the phosphopantetheine group from CoA to ACP Ser36. Free phosphopantetheine supplies the record reference. The phosphoserine-linked arm can be identified in the graph without assigning it a free-compound accession.

### Identity of the graph participant

grounding: supported. Targets: CofactorMech:pyruvoyl-cofactor.

The histidine decarboxylase structure places the pyruvoyl cofactor formed by cleavage of the polypeptide. The corpus’s chemical coverage notes identify the pyruvoyl group as CHEBI:45360 and retain pyruvate as the owning reference.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: CofactorMech:cob-iii-alamin, CofactorMech:cobalamin, CofactorMech:dipyrromethane-cofactor, CofactorMech:ferroheme-c, CofactorMech:fmn-l-threonine, CofactorMech:iron-sulfur-2fe-2s, CofactorMech:iron-sulfur-3fe-4s, CofactorMech:iron-sulfur-4fe-4s, CofactorMech:iron-sulfur-8fe-7s, CofactorMech:iron-sulfur-oxygen-4fe-2o-2s, CofactorMech:mo-molybdopterin, CofactorMech:nickel-iron-sulfur-nife4s4, CofactorMech:nickel-iron-sulfur-nife4s5, CofactorMech:pantetheine-4-phosphate, CofactorMech:pyruvoyl-cofactor. These records share one grounding correction and retain their distinct chemical, organism and experimental scopes. Each earlier graph review remains separately identifiable.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| audit | .temp/pr23-form-review/verify.log; Complete cohort, pinned records and prior bundle target hashes | supports | Verified the native history append and only the participant fields changed. Every prior scientific review still matches the input record it assessed. |
| schema | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/src/cofactormech/schema/cofactormech.yaml; CofactorCausalNode.chemical_id and reference_chemical_id | supports | The native slots distinguish participant identity and the owning record reference. The graph documentation specifies how and when to use a reference. |
| issue | https://github.com/CultureBotAI/CofactorMech/issues/74; PR #23 finding concerning graph node identities | context_only | The public finding records the former ambiguity between protein-associated chemical forms and free-compound identifiers. |
| native-cob-iii-alamin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/cob-iii-alamin.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Hydroxocobalamin supplied to the PduS assay. Its owning reference is CHEBI:28911. Its participant identifier is CHEBI:27786. |
| chemical-cob-iii-alamin | https://www.ebi.ac.uk/chebi/CHEBI:28911; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-cob-iii-alamin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-cob-iii-alamin-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-20656910 | https://pubmed.ncbi.nlm.nih.gov/20656910/; Retained PubMed article abstract; complete citation in the native graph | supports | Characterization of the PduS cobalamin reductase of Salmonella enterica and its role in the Pdu microcompartment. |
| xref-cob-iii-alamin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/provenance/README.md; Cofactor coverage notes, pyruvoyl group and hydroxocobalamin entries | supports | The corpus retains an accession for this exact chemical participant as well as the distinct owning record reference. |
| native-cobalamin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/cobalamin.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Cob(I)alamin assayed in the adenosylation reaction. Its owning reference is CHEBI:30411. Its participant identifier is CHEBI:15982. |
| chemical-cobalamin | https://www.ebi.ac.uk/chebi/CHEBI:30411; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-cobalamin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261210T085953Z-cobalamin-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-11160088 | https://pubmed.ncbi.nlm.nih.gov/11160088/; Retained PubMed article abstract; complete citation in the native graph | supports | Functional genomic, biochemical, and genetic characterization of the Salmonella pduO gene, an ATP:cob(I)alamin adenosyltransferase gene. |
| cobalamin-results | https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/; Retained primary text, biochemical characterization of PduO | supports | The adenosyltransferase experiment uses the reduced cobalamin member named by the participant node. |
| native-dipyrromethane-cofactor | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/dipyrromethane-cofactor.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Cysteine-linked dipyrromethane cofactor. Its owning reference is CHEBI:42121. The participant has no separate exact identifier. |
| chemical-dipyrromethane-cofactor | https://www.ebi.ac.uk/chebi/CHEBI:42121; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-dipyrromethane-cofactor | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T054024Z-dipyrromethane-cofactor-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-3042456 | https://pubmed.ncbi.nlm.nih.gov/3042456/; Retained PubMed article abstract; complete citation in the native graph | supports | Identification of a cysteine residue as the binding site for the dipyrromethane cofactor at the active site of Escherichia coli porphobilinogen deaminase. |
| native-ferroheme-c | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/ferroheme-c.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Cysteine-linked ferrous heme c. Its owning reference is CHEBI:60562. The participant has no separate exact identifier. |
| chemical-ferroheme-c | https://www.ebi.ac.uk/chebi/CHEBI:60562; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-ferroheme-c | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-ferroheme-c-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-1654086 | https://pubmed.ncbi.nlm.nih.gov/1654086/; Retained PubMed article abstract; complete citation in the native graph | supports | Solution structure of Fe(II) cytochrome c551 from Pseudomonas aeruginosa as determined by two-dimensional 1H NMR. |
| native-fmn-l-threonine | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/fmn-l-threonine.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is FMN-L-threonine residue in NqrB or NqrC. Its owning reference is CHEBI:74347. Its participant identifier is CHEBI:74346. |
| chemical-fmn-l-threonine | https://www.ebi.ac.uk/chebi/CHEBI:74347; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-fmn-l-threonine | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T055911Z-fmn-l-threonine-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-11163785 | https://pubmed.ncbi.nlm.nih.gov/11163785/; Retained PubMed article abstract; complete citation in the native graph | supports | FMN is covalently attached to a threonine residue in the NqrB and NqrC subunits of Na(+)-translocating NADH-quinone reductase from Vibrio alginolyticus. |
| native-iron-sulfur-2fe-2s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-2fe-2s.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Oxidized protein-bound [2Fe-2S] cluster. Its owning reference is CHEBI:190135. The participant has no separate exact identifier. |
| chemical-iron-sulfur-2fe-2s | https://www.ebi.ac.uk/chebi/CHEBI:190135; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-iron-sulfur-2fe-2s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-2fe-2s-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-1902376 | https://pubmed.ncbi.nlm.nih.gov/1902376/; Retained PubMed article abstract; complete citation in the native graph | supports | Crystallization and structure determination to 2.5-A resolution of the oxidized [2Fe-2S] ferredoxin isolated from Anabaena 7120. |
| native-iron-sulfur-3fe-4s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-3fe-4s.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Oxidized protein-bound [3Fe-4S] cluster. Its owning reference is CHEBI:21137. The participant has no separate exact identifier. |
| chemical-iron-sulfur-3fe-4s | https://www.ebi.ac.uk/chebi/CHEBI:21137; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-iron-sulfur-3fe-4s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-3fe-4s-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-2920839 | https://pubmed.ncbi.nlm.nih.gov/2920839/; Retained PubMed article abstract; complete citation in the native graph | supports | The crystal structure of the three-iron ferredoxin II from Desulfovibrio gigas. |
| native-iron-sulfur-4fe-4s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-4fe-4s.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Protein-bound cubane [4Fe-4S] cluster. Its owning reference is CHEBI:49883. The participant has no separate exact identifier. |
| chemical-iron-sulfur-4fe-4s | https://www.ebi.ac.uk/chebi/CHEBI:49883; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-iron-sulfur-4fe-4s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-4fe-4s-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-18852451 | https://pubmed.ncbi.nlm.nih.gov/18852451/; Retained PubMed article abstract; complete citation in the native graph | supports | Structural basis for glycyl radical formation by pyruvate formate-lyase activating enzyme. |
| native-iron-sulfur-8fe-7s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-8fe-7s.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Protein-bound [8Fe-7S] P-cluster core. Its owning reference is CHEBI:21143. The participant has no separate exact identifier. |
| chemical-iron-sulfur-8fe-7s | https://www.ebi.ac.uk/chebi/CHEBI:21143; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-iron-sulfur-8fe-7s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-8fe-7s-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-9063865 | https://pubmed.ncbi.nlm.nih.gov/9063865/; Retained PubMed article abstract; complete citation in the native graph | supports | Redox-dependent structural changes in the nitrogenase P-cluster. |
| native-iron-sulfur-oxygen-4fe-2o-2s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Protein-associated [4Fe-2S-2O] hybrid-cluster core. Its owning reference is CHEBI:60519. The participant has no separate exact identifier. |
| chemical-iron-sulfur-oxygen-4fe-2o-2s | https://www.ebi.ac.uk/chebi/CHEBI:60519; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-iron-sulfur-oxygen-4fe-2o-2s | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-11106482 | https://pubmed.ncbi.nlm.nih.gov/11106482/; Retained PubMed article abstract; complete citation in the native graph | supports | Hybrid-cluster protein (HCP) from Desulfovibrio vulgaris (Hildenborough) at 1.6 A resolution. |
| native-mo-molybdopterin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/mo-molybdopterin.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Dioxo-hydroxo molybdopterin modeled in the inactive desulfo enzyme. Its owning reference is CHEBI:71306. The participant has no separate exact identifier. |
| chemical-mo-molybdopterin | https://www.ebi.ac.uk/chebi/CHEBI:71306; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-mo-molybdopterin | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-mo-molybdopterin-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-19109249 | https://pubmed.ncbi.nlm.nih.gov/19109249/; Retained PubMed article abstract; complete citation in the native graph | supports | Mechanism of Substrate and Inhibitor Binding of Rhodobacter capsulatus Xanthine Dehydrogenase. |
| pdb-xdh | https://www.rcsb.org/structure/2W3R; Retained RCSB version 2.0, small molecule DYI | supports | The deposited desulfo enzyme model defines the dioxo-hydroxo scaffold. The formal charge notation differs from the ChEBI reference. |
| native-nickel-iron-sulfur-nife4s4 | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/nickel-iron-sulfur-nife4s4.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Protein-associated NiFe4S4 C-cluster core. Its owning reference is CHEBI:47739. The participant has no separate exact identifier. |
| chemical-nickel-iron-sulfur-nife4s4 | https://www.ebi.ac.uk/chebi/CHEBI:47739; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-nickel-iron-sulfur-nife4s4 | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-11593006 | https://pubmed.ncbi.nlm.nih.gov/11593006/; Retained PubMed article abstract; complete citation in the native graph | supports | Life on carbon monoxide: X-ray structure of Rhodospirillum rubrum Ni-Fe-S carbon monoxide dehydrogenase. |
| native-nickel-iron-sulfur-nife4s5 | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/nickel-iron-sulfur-nife4s5.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Protein-associated NiFe4S5 C-cluster core. Its owning reference is CHEBI:177874. The participant has no separate exact identifier. |
| chemical-nickel-iron-sulfur-nife4s5 | https://www.ebi.ac.uk/chebi/CHEBI:177874; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-nickel-iron-sulfur-nife4s5 | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-11509720 | https://pubmed.ncbi.nlm.nih.gov/11509720/; Retained PubMed article abstract; complete citation in the native graph | supports | Crystal structure of a carbon monoxide dehydrogenase reveals a [Ni-4Fe-5S] cluster. |
| native-pantetheine-4-phosphate | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/pantetheine-4-phosphate.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is Ser36-linked phosphopantetheine arm of ACP. Its owning reference is CHEBI:16858. The participant has no separate exact identifier. |
| chemical-pantetheine-4-phosphate | https://www.ebi.ac.uk/chebi/CHEBI:16858; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-pantetheine-4-phosphate | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-pantetheine-4-phosphate-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-7559576 | https://pubmed.ncbi.nlm.nih.gov/7559576/; Retained PubMed article abstract; complete citation in the native graph | supports | Cloning, overproduction, and characterization of the Escherichia coli holo-acyl carrier protein synthase. |
| native-pyruvoyl-cofactor | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/pyruvoyl-cofactor.yaml; /causal_graphs/0/nodes and /causal_graphs/0/limitations | supports | The node is N-terminal pyruvoyl group in mature histidine decarboxylase. Its owning reference is CHEBI:15361. Its participant identifier is CHEBI:45360. |
| chemical-pyruvoyl-cofactor | https://www.ebi.ac.uk/chebi/CHEBI:15361; Retained issuing-authority projection in data/provenance/seed_sources.json, named ChEBI entry, chemical_data and ontology_relations | supports | Checked the reference entity’s name, available formula and relationships against the corrected node and the experimental scope. |
| original-pyruvoyl-cofactor | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-pyruvoyl-cofactor-causal-independent/review.yaml; Previous record-specific review, source.inputs and assessments | context_only | This independent review identifies the earlier exact bytes and assesses the original graph sources and limits. The changed fields received a separate assessment here. |
| primary-8464063 | https://pubmed.ncbi.nlm.nih.gov/8464063/; Retained PubMed article abstract; complete citation in the native graph | supports | Refined structure of the pyruvoyl-dependent histidine decarboxylase from Lactobacillus 30a. |
| xref-pyruvoyl-cofactor | https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/provenance/README.md; Cofactor coverage notes, pyruvoyl group and hydroxocobalamin entries | supports | The corpus retains an accession for this exact chemical participant as well as the distinct owning record reference. |
| native | https://github.com/CultureBotAI/CofactorMech/actions/runs/48929261048/job/150487217663; Push job for 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9, step 7 (Native checks); independently inspected hosted job status | supports | The hosted native lint, schema, record, source and history checks and tests passed on the scientific input. |
| vendored | https://github.com/CultureBotAI/CofactorMech/actions/runs/48929261048/job/150487217663; Push job for 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9, step 8 (Canonical governance); independently inspected hosted job status | supports | The hosted canonical governance check passed on the same source commit. |

## Limits And Additional Notes

- Primary abstracts, retained structural information and previous independent assessments support the bounded chemical-identity checks. Primary-text access varied by source. These assessments are limited to the corrected participant assignments.
- The three upstream identity blocks and three exact-form evidence gaps remain outside this corrected cohort. Their documented dispositions are preserved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T041322Z-causal-participant-identity
kind: category
repository: CultureBotAI/CofactorMech
title: Independent review of corrected causal graph participant identities
started_at: '2026-12-12T04:04:42Z'
finished_at: '2026-12-12T04:13:22Z'
reviewer:
  identity: Codex PR 23 independent corpus reviewer
  kind: agent
  independence: independent
  independence_basis: Identified the grounding issue and reviewed the proposed scientific
    distinctions. The curator independently changed the schema, catalogue, records
    and native history; this reviewer wrote only review artifacts.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'All 15 corrected record anchors distinguish the owning record reference
  from the studied participant. The graph relation evidence and scope are preserved
  for each record. This review verifies the changes for issue #74.'
source:
  git_revision: 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9
  state: git_commit
  inputs:
  - path: data/cofactors/cob-iii-alamin.yaml
    sha256: 33699fd03738c4666a0a6bfaeecd45edc4b7d9a89e09d6b70488d8dcf298d5c8
    role: target
  - path: data/cofactors/cobalamin.yaml
    sha256: 5289ad3221ef7ee9565af10001e57ecbd1f94f08c086d6b3a6332d43993673bd
    role: target
  - path: data/cofactors/dipyrromethane-cofactor.yaml
    sha256: b2c26fa4373f48a235a95ce44b2a26a8269eaeab23109ba5b448f1e48dbf281c
    role: target
  - path: data/cofactors/ferroheme-c.yaml
    sha256: c667280c8c5b2abd43ec87967288d6551bae398e21c89d222abd2c8c30e14ca6
    role: target
  - path: data/cofactors/fmn-l-threonine.yaml
    sha256: 72a4d8d780bcb0bc514a62b53b9b6b67b5aaae6c94453f8050534baa94ed7296
    role: target
  - path: data/cofactors/iron-sulfur-2fe-2s.yaml
    sha256: 1f7781e10a458910b8bb7b5f7054ffabf4817a71e7d3da5028f8d41cd9fbf389
    role: target
  - path: data/cofactors/iron-sulfur-3fe-4s.yaml
    sha256: 9ab7ef7eaff300e404214a45882df072ca8b3693f5505ae303f2003f02232f14
    role: target
  - path: data/cofactors/iron-sulfur-4fe-4s.yaml
    sha256: 3b5cc41bb7a58ec87a8a3c538ae46d6eee02afb078978d6438da8f16ec5f2ec8
    role: target
  - path: data/cofactors/iron-sulfur-8fe-7s.yaml
    sha256: 2ab885f64ae399a934596e2ed121cc75185761f765a0a97910394c8471d6bb1d
    role: target
  - path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
    sha256: 289924273afd2b78468907e44bf54a5180842678220307cafd734fc05cdb0602
    role: target
  - path: data/cofactors/mo-molybdopterin.yaml
    sha256: cc192372e7ce6e78a35d5a3aa5b694025662383ea1a3de200c6a35eba817d4f2
    role: target
  - path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
    sha256: c836b5b3e3cab0401978f3d627a19cbe0b64695649421d5166cc614c4083331c
    role: target
  - path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
    sha256: ea2ce615b7a0656c16ca73ebbe6d1b7b0a8116a066ba516c0f03fd7cb5e1974a
    role: target
  - path: data/cofactors/pantetheine-4-phosphate.yaml
    sha256: 87635f7fb7311e4bef25e4fd7089cb2b887262612cd91c3252244860976eda10
    role: target
  - path: data/cofactors/pyruvoyl-cofactor.yaml
    sha256: 4ad5c010f1fdbca7c8c8bd7dd999b1a4a81fe324b34fcb396f43af22e6af19b6
    role: target
  - path: data/provenance/README.md
    sha256: 51c5223062dc869c8548b0aead0e6859bcbc625698d8ca4849bc8a75b60d263d
    role: context
  - path: data/provenance/seed_sources.json
    sha256: a90545e6cec930f2c338d8b88ea98223fc75d93a3f9957029e20755a456af0f4
    role: context
  - path: docs/causal-graphs.md
    sha256: 1546e8cdfa01feef79566eb56baf8ade76349abb791c56dadbc7ab8472562d3c
    role: context
  - path: history/records/cob-iii-alamin/2026-12-12T040734Z-codex-pr23-curator-5843d7.yaml
    sha256: 1ca444887c1d1a9ab92b5582effe6009ad7a15059c51f0609af94fea090d4c61
    role: context
  - path: history/records/cobalamin/2026-12-12T040746Z-codex-pr23-curator-5202b9.yaml
    sha256: 048312b95641a9be0875218adab7934f927af015a1e24c5e878bb102a91c161b
    role: context
  - path: history/records/dipyrromethane-cofactor/2026-12-12T040756Z-codex-pr23-curator-f59744.yaml
    sha256: ce70d29c9567545b8e443b35b32b9bae36c2b8aec4ada9ee0019dc39b70179ed
    role: context
  - path: history/records/ferroheme-c/2026-12-12T040808Z-codex-pr23-curator-ba263a.yaml
    sha256: 6eeb04b1e83020ea3e0a32490c9696b162f1c7c46719b07de39ed4144524b8e7
    role: context
  - path: history/records/fmn-l-threonine/2026-12-12T040820Z-codex-pr23-curator-4e7387.yaml
    sha256: 6dc851dd4047d8e59a293534e3871321beac611e3ff926f632fb0a18691e2334
    role: context
  - path: history/records/iron-sulfur-2fe-2s/2026-12-12T040854Z-codex-pr23-curator-7f28ff.yaml
    sha256: be12153403d28861f9719faffcb9750c84c0778a36b8d972f45c6c3a6c9ae0a4
    role: context
  - path: history/records/iron-sulfur-3fe-4s/2026-12-12T040908Z-codex-pr23-curator-2f61e1.yaml
    sha256: b0525008a8065efc2a985cde72d4c1fe93e48fad8b73dfcd85bbde822c37cdc5
    role: context
  - path: history/records/iron-sulfur-4fe-4s/2026-12-12T040919Z-codex-pr23-curator-e4a2e7.yaml
    sha256: b21cf8e0b3986d77716f21f91439eb07eff044b29d278d05be5f999f4ffd83cd
    role: context
  - path: history/records/iron-sulfur-8fe-7s/2026-12-12T040930Z-codex-pr23-curator-14e537.yaml
    sha256: fe1ad3c364fa7427c63c25d333ed7a188be53c17755beb4a591eac714597d87c
    role: context
  - path: history/records/iron-sulfur-oxygen-4fe-2o-2s/2026-12-12T041003Z-codex-pr23-curator-2d5ca1.yaml
    sha256: 257042b21ad40589bfa6c21938a0b252fd20aa73a15659a8decc176667a679fa
    role: context
  - path: history/records/mo-molybdopterin/2026-12-12T041020Z-codex-pr23-curator-ff9ff8.yaml
    sha256: 582c75b7976d5ee36a3db8516a471e16f2caa3f7d94585878b5b19a8562834cb
    role: context
  - path: history/records/nickel-iron-sulfur-nife4s4/2026-12-12T040941Z-codex-pr23-curator-d602a8.yaml
    sha256: f23578b21374239b582f35f48360189ef084927c3de56c5f1182e60875b290a6
    role: context
  - path: history/records/nickel-iron-sulfur-nife4s5/2026-12-12T040952Z-codex-pr23-curator-96e0c5.yaml
    sha256: 98546343049ac554c68e512423e598f025d58b017d9b4e079c36d9e02516a6b4
    role: context
  - path: history/records/pantetheine-4-phosphate/2026-12-12T040832Z-codex-pr23-curator-ed33df.yaml
    sha256: 71df89efa924bcf4e5305c6d43b3af37afedc92923936a9112c8674f06b28819
    role: context
  - path: history/records/pyruvoyl-cofactor/2026-12-12T040843Z-codex-pr23-curator-102d76.yaml
    sha256: 118c3302c679bee791aff76991f5ed4900e7f3e183308b5e2c123eb9a29cccbf
    role: context
  - path: reviews/structured/20261210T085953Z-cobalamin-causal-independent/review.yaml
    sha256: 16fa05ec3ac451463275958ad52d2ba05d69539edb8373a82db163e602ba31bf
    role: context
  - path: reviews/structured/20261211T054024Z-dipyrromethane-cofactor-causal-independent/review.yaml
    sha256: 2e14a26a7cc0ba52362f77c15852d17b9785d0c9adc3e3bc073dd9b27ebb4ff5
    role: context
  - path: reviews/structured/20261211T055911Z-fmn-l-threonine-causal-independent/review.yaml
    sha256: 4420b52dd07e9b214314aaa1642f9abed5b3440ef6742c24071989053979ec85
    role: context
  - path: reviews/structured/20261211T062034Z-iron-sulfur-2fe-2s-causal-independent/review.yaml
    sha256: b007f6f2b11b7ea2b2d6d82123b932a7af963fe57b55227c6fba664f064d1a6e
    role: context
  - path: reviews/structured/20261211T062034Z-iron-sulfur-3fe-4s-causal-independent/review.yaml
    sha256: 8efd5b26d8b0fef3ed4d2231fbf4f9e8378f382f16a9c6f2d30e2f96f9be1abd
    role: context
  - path: reviews/structured/20261211T062034Z-iron-sulfur-4fe-4s-causal-independent/review.yaml
    sha256: eea6cb64fa0324b9fb4c4bbf6c36fe51e1aa57ed5942cac12ec2198d5a721eeb
    role: context
  - path: reviews/structured/20261211T062034Z-iron-sulfur-8fe-7s-causal-independent/review.yaml
    sha256: 22b54c6d8c5de5061de2d699518f13a05247c47500e24a186634fdf640407aef
    role: context
  - path: reviews/structured/20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent/review.yaml
    sha256: ca98c7f5a20d351062ad533788ef99a96ef16faec6866805afd46b7a0d1d6bee
    role: context
  - path: reviews/structured/20261211T062034Z-pyruvoyl-cofactor-causal-independent/review.yaml
    sha256: 26dc9f99d0512a7696150c457f16f53656ec5b259f869799281de4196b5425f8
    role: context
  - path: reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent/review.yaml
    sha256: 054399961ba2fac1d8c46682333d7d67d5472973ee8008b7404f18a0ebf7a821
    role: context
  - path: reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent/review.yaml
    sha256: 658c52f38ad08b116286e310c8e5902925a362f9593ac6d36b5b9d084c38d6d5
    role: context
  - path: reviews/structured/20261211T073416Z-cob-iii-alamin-causal-independent/review.yaml
    sha256: 91cb867c346a0f0d1050c65260939b51f2963e26577ba29167d7690233b53677
    role: context
  - path: reviews/structured/20261211T073416Z-ferroheme-c-causal-independent/review.yaml
    sha256: f9c428c5159287bf759cb2c72e74bbf1134dd7852a715a16092024f35c5f1c35
    role: context
  - path: reviews/structured/20261211T073416Z-mo-molybdopterin-causal-independent/review.yaml
    sha256: b92f5dc692cfb82743974e3cedb851ec93ca771bb364e9e6f108f9bcb73c3b63
    role: context
  - path: reviews/structured/20261211T073416Z-pantetheine-4-phosphate-causal-independent/review.yaml
    sha256: 2ec79ff295897bb6ccd1aba4127ec49df5beb78c7129a40188e60cc414108071
    role: context
  - path: src/cofactormech/schema/cofactormech.yaml
    sha256: 4d54d5ea448e76d0accc0e0daeef95b30bdce86c5abf2003433fc37969b59337
    role: context
targets:
- target_id: CofactorMech:cob-iii-alamin
  path: data/cofactors/cob-iii-alamin.yaml
  kind: maintained
  label: cob(III)alamin
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cob-iii-alamin.yaml
    role: maintained scientific record
- target_id: CofactorMech:cobalamin
  path: data/cofactors/cobalamin.yaml
  kind: maintained
  label: cobalamin
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/cobalamin.yaml
    role: maintained scientific record
- target_id: CofactorMech:dipyrromethane-cofactor
  path: data/cofactors/dipyrromethane-cofactor.yaml
  kind: maintained
  label: dipyrromethane cofactor
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/dipyrromethane-cofactor.yaml
    role: maintained scientific record
- target_id: CofactorMech:ferroheme-c
  path: data/cofactors/ferroheme-c.yaml
  kind: maintained
  label: ferroheme c
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/ferroheme-c.yaml
    role: maintained scientific record
- target_id: CofactorMech:fmn-l-threonine
  path: data/cofactors/fmn-l-threonine.yaml
  kind: maintained
  label: FMN-L-threonine
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/fmn-l-threonine.yaml
    role: maintained scientific record
- target_id: CofactorMech:iron-sulfur-2fe-2s
  path: data/cofactors/iron-sulfur-2fe-2s.yaml
  kind: maintained
  label: '[2Fe-2S] cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-2fe-2s.yaml
    role: maintained scientific record
- target_id: CofactorMech:iron-sulfur-3fe-4s
  path: data/cofactors/iron-sulfur-3fe-4s.yaml
  kind: maintained
  label: '[3Fe-4S] cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-3fe-4s.yaml
    role: maintained scientific record
- target_id: CofactorMech:iron-sulfur-4fe-4s
  path: data/cofactors/iron-sulfur-4fe-4s.yaml
  kind: maintained
  label: '[4Fe-4S] cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-4fe-4s.yaml
    role: maintained scientific record
- target_id: CofactorMech:iron-sulfur-8fe-7s
  path: data/cofactors/iron-sulfur-8fe-7s.yaml
  kind: maintained
  label: '[8Fe-7S] P-cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-8fe-7s.yaml
    role: maintained scientific record
- target_id: CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  kind: maintained
  label: '[4Fe-2O-2S] hybrid cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
    role: maintained scientific record
- target_id: CofactorMech:mo-molybdopterin
  path: data/cofactors/mo-molybdopterin.yaml
  kind: maintained
  label: Mo(VI)O2(OH)-molybdopterin cofactor
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/mo-molybdopterin.yaml
    role: maintained scientific record
- target_id: CofactorMech:nickel-iron-sulfur-nife4s4
  path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
  kind: maintained
  label: '[Ni-4Fe-4S] cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel-iron-sulfur-nife4s4.yaml
    role: maintained scientific record
- target_id: CofactorMech:nickel-iron-sulfur-nife4s5
  path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
  kind: maintained
  label: '[Ni-4Fe-5S] cluster'
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/nickel-iron-sulfur-nife4s5.yaml
    role: maintained scientific record
- target_id: CofactorMech:pantetheine-4-phosphate
  path: data/cofactors/pantetheine-4-phosphate.yaml
  kind: maintained
  label: pantetheine 4'-phosphate
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pantetheine-4-phosphate.yaml
    role: maintained scientific record
- target_id: CofactorMech:pyruvoyl-cofactor
  path: data/cofactors/pyruvoyl-cofactor.yaml
  kind: maintained
  label: pyruvate (covalent pyruvoyl prosthetic group)
  record_class: CofactorRecord
  selector: /causal_graphs
  owner_paths:
  - repository: CultureBotAI/CofactorMech
    path: data/cofactors/pyruvoyl-cofactor.yaml
    role: maintained scientific record
checks:
- check_id: integrity
  name: .venv/bin/python .temp/pr23-form-review/inspect.py
  status: passed
  required: true
  command: .venv/bin/python .temp/pr23-form-review/inspect.py
  exit_code: 0
  summary: Every selected record and contextual input matches its immutable revision.
    The 117 graphs retain their earlier edge evidence. All corrected records have
    one matching AI-attributed sidecar.
  target_ids:
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalamin
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:ferroheme-c
  - CofactorMech:fmn-l-threonine
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:mo-molybdopterin
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - audit
- check_id: check-native
  name: just check
  status: passed
  required: true
  command: just check
  exit_code: 0
  summary: The hosted native lint, schema, record, source and history checks and tests
    passed on the scientific input.
  target_ids:
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalamin
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:ferroheme-c
  - CofactorMech:fmn-l-threonine
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:mo-molybdopterin
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - native
- check_id: check-vendored
  name: just check-vendored
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  summary: The hosted canonical governance check passed on the same source commit.
  target_ids:
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalamin
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:ferroheme-c
  - CofactorMech:fmn-l-threonine
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:mo-molybdopterin
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - vendored
evidence:
- evidence_id: audit
  kind: validation
  reference: .temp/pr23-form-review/verify.log
  locator: Complete cohort, pinned records and prior bundle target hashes
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Verified the native history append and only the participant fields changed.
    Every prior scientific review still matches the input record it assessed.
  snapshot_sha256: 39a9826746b2bd9e03080f14e285140ebbaa7b2c21df0df625d0ec1da38eac75
- evidence_id: schema
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/src/cofactormech/schema/cofactormech.yaml
  locator: CofactorCausalNode.chemical_id and reference_chemical_id
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The native slots distinguish participant identity and the owning record
    reference. The graph documentation specifies how and when to use a reference.
- evidence_id: issue
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/issues/74
  locator: 'PR #23 finding concerning graph node identities'
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: The public finding records the former ambiguity between protein-associated
    chemical forms and free-compound identifiers.
- evidence_id: native-cob-iii-alamin
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/cob-iii-alamin.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is Hydroxocobalamin supplied to the PduS assay. Its owning reference
    is CHEBI:28911. Its participant identifier is CHEBI:27786.
  snapshot_sha256: 33699fd03738c4666a0a6bfaeecd45edc4b7d9a89e09d6b70488d8dcf298d5c8
- evidence_id: chemical-cob-iii-alamin
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:28911
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-cob-iii-alamin
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-cob-iii-alamin-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 91cb867c346a0f0d1050c65260939b51f2963e26577ba29167d7690233b53677
- evidence_id: primary-20656910
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/20656910/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Characterization of the PduS cobalamin reductase of Salmonella enterica
    and its role in the Pdu microcompartment.
  snapshot_sha256: d48da607541516975a4f998f754e7bf1fd857a9a46ef1d02002f5740164d6181
- evidence_id: xref-cob-iii-alamin
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/provenance/README.md
  locator: Cofactor coverage notes, pyruvoyl group and hydroxocobalamin entries
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The corpus retains an accession for this exact chemical participant as
    well as the distinct owning record reference.
- evidence_id: native-cobalamin
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/cobalamin.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is Cob(I)alamin assayed in the adenosylation reaction. Its owning
    reference is CHEBI:30411. Its participant identifier is CHEBI:15982.
  snapshot_sha256: 5289ad3221ef7ee9565af10001e57ecbd1f94f08c086d6b3a6332d43993673bd
- evidence_id: chemical-cobalamin
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:30411
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-cobalamin
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261210T085953Z-cobalamin-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 16fa05ec3ac451463275958ad52d2ba05d69539edb8373a82db163e602ba31bf
- evidence_id: primary-11160088
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11160088/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Functional genomic, biochemical, and genetic characterization of the Salmonella
    pduO gene, an ATP:cob(I)alamin adenosyltransferase gene.
  snapshot_sha256: c7f5a08cc74de766e0df7297be2e47aa8ab99bf2aada9439d860f7e306b11dca
- evidence_id: cobalamin-results
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC95042/
  locator: Retained primary text, biochemical characterization of PduO
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The adenosyltransferase experiment uses the reduced cobalamin member named
    by the participant node.
- evidence_id: native-dipyrromethane-cofactor
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/dipyrromethane-cofactor.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is Cysteine-linked dipyrromethane cofactor. Its owning reference
    is CHEBI:42121. The participant has no separate exact identifier.
  snapshot_sha256: b2c26fa4373f48a235a95ce44b2a26a8269eaeab23109ba5b448f1e48dbf281c
- evidence_id: chemical-dipyrromethane-cofactor
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:42121
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-dipyrromethane-cofactor
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T054024Z-dipyrromethane-cofactor-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 2e14a26a7cc0ba52362f77c15852d17b9785d0c9adc3e3bc073dd9b27ebb4ff5
- evidence_id: primary-3042456
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/3042456/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Identification of a cysteine residue as the binding site for the dipyrromethane
    cofactor at the active site of Escherichia coli porphobilinogen deaminase.
  snapshot_sha256: 674945f6b534308cc0713b357fe8aa5706e09b0c93d9b2c0efa3d124b4a08c64
- evidence_id: native-ferroheme-c
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/ferroheme-c.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is Cysteine-linked ferrous heme c. Its owning reference is CHEBI:60562.
    The participant has no separate exact identifier.
  snapshot_sha256: c667280c8c5b2abd43ec87967288d6551bae398e21c89d222abd2c8c30e14ca6
- evidence_id: chemical-ferroheme-c
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:60562
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-ferroheme-c
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-ferroheme-c-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: f9c428c5159287bf759cb2c72e74bbf1134dd7852a715a16092024f35c5f1c35
- evidence_id: primary-1654086
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/1654086/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Solution structure of Fe(II) cytochrome c551 from Pseudomonas aeruginosa
    as determined by two-dimensional 1H NMR.
  snapshot_sha256: ecce24c49960849e5851340fba81b9e901b3ef78fde6537e4fe16afac0b6d695
- evidence_id: native-fmn-l-threonine
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/fmn-l-threonine.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is FMN-L-threonine residue in NqrB or NqrC. Its owning reference
    is CHEBI:74347. Its participant identifier is CHEBI:74346.
  snapshot_sha256: 72a4d8d780bcb0bc514a62b53b9b6b67b5aaae6c94453f8050534baa94ed7296
- evidence_id: chemical-fmn-l-threonine
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:74347
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-fmn-l-threonine
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T055911Z-fmn-l-threonine-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 4420b52dd07e9b214314aaa1642f9abed5b3440ef6742c24071989053979ec85
- evidence_id: primary-11163785
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11163785/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: FMN is covalently attached to a threonine residue in the NqrB and NqrC
    subunits of Na(+)-translocating NADH-quinone reductase from Vibrio alginolyticus.
  snapshot_sha256: a9a0658eadc8e5d832525ea8212b6a81544094ded48ac6f9e4f2c95e8908f7ec
- evidence_id: native-iron-sulfur-2fe-2s
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-2fe-2s.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: The node is Oxidized protein-bound [2Fe-2S] cluster. Its owning reference
    is CHEBI:190135. The participant has no separate exact identifier.
  snapshot_sha256: 1f7781e10a458910b8bb7b5f7054ffabf4817a71e7d3da5028f8d41cd9fbf389
- evidence_id: chemical-iron-sulfur-2fe-2s
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:190135
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:21Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-iron-sulfur-2fe-2s
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-2fe-2s-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:21Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: b007f6f2b11b7ea2b2d6d82123b932a7af963fe57b55227c6fba664f064d1a6e
- evidence_id: primary-1902376
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/1902376/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Crystallization and structure determination to 2.5-A resolution of the
    oxidized [2Fe-2S] ferredoxin isolated from Anabaena 7120.
  snapshot_sha256: 70ea73049ef19acb3d8275af8a195f9da553b732373543e05f598dce66081ffa
- evidence_id: native-iron-sulfur-3fe-4s
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-3fe-4s.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Oxidized protein-bound [3Fe-4S] cluster. Its owning reference
    is CHEBI:21137. The participant has no separate exact identifier.
  snapshot_sha256: 9ab7ef7eaff300e404214a45882df072ca8b3693f5505ae303f2003f02232f14
- evidence_id: chemical-iron-sulfur-3fe-4s
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:21137
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-iron-sulfur-3fe-4s
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-3fe-4s-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 8efd5b26d8b0fef3ed4d2231fbf4f9e8378f382f16a9c6f2d30e2f96f9be1abd
- evidence_id: primary-2920839
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/2920839/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The crystal structure of the three-iron ferredoxin II from Desulfovibrio
    gigas.
  snapshot_sha256: 5439b8fde9a75274dfe53cf9079230e5be3d3311619cc39a3956b80004451df9
- evidence_id: native-iron-sulfur-4fe-4s
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-4fe-4s.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Protein-bound cubane [4Fe-4S] cluster. Its owning reference
    is CHEBI:49883. The participant has no separate exact identifier.
  snapshot_sha256: 3b5cc41bb7a58ec87a8a3c538ae46d6eee02afb078978d6438da8f16ec5f2ec8
- evidence_id: chemical-iron-sulfur-4fe-4s
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:49883
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-iron-sulfur-4fe-4s
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-4fe-4s-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: eea6cb64fa0324b9fb4c4bbf6c36fe51e1aa57ed5942cac12ec2198d5a721eeb
- evidence_id: primary-18852451
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/18852451/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Structural basis for glycyl radical formation by pyruvate formate-lyase
    activating enzyme.
  snapshot_sha256: 987e4336ec5fd52d4b3aa223ec4af084c5ca525ecf78c2dc28ae01b993764221
- evidence_id: native-iron-sulfur-8fe-7s
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-8fe-7s.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Protein-bound [8Fe-7S] P-cluster core. Its owning reference
    is CHEBI:21143. The participant has no separate exact identifier.
  snapshot_sha256: 2ab885f64ae399a934596e2ed121cc75185761f765a0a97910394c8471d6bb1d
- evidence_id: chemical-iron-sulfur-8fe-7s
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:21143
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-iron-sulfur-8fe-7s
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-8fe-7s-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 22b54c6d8c5de5061de2d699518f13a05247c47500e24a186634fdf640407aef
- evidence_id: primary-9063865
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/9063865/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Redox-dependent structural changes in the nitrogenase P-cluster.
  snapshot_sha256: 447c8464f43eb2376602bb28bd40905b34e7cfdd26c64e9930970fb5ceb44c5a
- evidence_id: native-iron-sulfur-oxygen-4fe-2o-2s
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/iron-sulfur-oxygen-4fe-2o-2s.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Protein-associated [4Fe-2S-2O] hybrid-cluster core. Its owning
    reference is CHEBI:60519. The participant has no separate exact identifier.
  snapshot_sha256: 289924273afd2b78468907e44bf54a5180842678220307cafd734fc05cdb0602
- evidence_id: chemical-iron-sulfur-oxygen-4fe-2o-2s
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:60519
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-iron-sulfur-oxygen-4fe-2o-2s
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: ca98c7f5a20d351062ad533788ef99a96ef16faec6866805afd46b7a0d1d6bee
- evidence_id: primary-11106482
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11106482/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Hybrid-cluster protein (HCP) from Desulfovibrio vulgaris (Hildenborough)
    at 1.6 A resolution.
  snapshot_sha256: f518e23cec2abb0cdefad78b93fcc1fd2252c2793a07d3169b0c54db9014ae8d
- evidence_id: native-mo-molybdopterin
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/mo-molybdopterin.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Dioxo-hydroxo molybdopterin modeled in the inactive desulfo
    enzyme. Its owning reference is CHEBI:71306. The participant has no separate exact
    identifier.
  snapshot_sha256: cc192372e7ce6e78a35d5a3aa5b694025662383ea1a3de200c6a35eba817d4f2
- evidence_id: chemical-mo-molybdopterin
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:71306
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-mo-molybdopterin
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-mo-molybdopterin-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: b92f5dc692cfb82743974e3cedb851ec93ca771bb364e9e6f108f9bcb73c3b63
- evidence_id: primary-19109249
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/19109249/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Mechanism of Substrate and Inhibitor Binding of Rhodobacter capsulatus
    Xanthine Dehydrogenase.
  snapshot_sha256: 21d01b7a36bbcfc9e5e2f2a31784ef17535a904f0d6daadee6d7503abd463196
- evidence_id: pdb-xdh
  kind: database
  reference: https://www.rcsb.org/structure/2W3R
  locator: Retained RCSB version 2.0, small molecule DYI
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The deposited desulfo enzyme model defines the dioxo-hydroxo scaffold.
    The formal charge notation differs from the ChEBI reference.
- evidence_id: native-nickel-iron-sulfur-nife4s4
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/nickel-iron-sulfur-nife4s4.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Protein-associated NiFe4S4 C-cluster core. Its owning reference
    is CHEBI:47739. The participant has no separate exact identifier.
  snapshot_sha256: c836b5b3e3cab0401978f3d627a19cbe0b64695649421d5166cc614c4083331c
- evidence_id: chemical-nickel-iron-sulfur-nife4s4
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:47739
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-nickel-iron-sulfur-nife4s4
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 054399961ba2fac1d8c46682333d7d67d5472973ee8008b7404f18a0ebf7a821
- evidence_id: primary-11593006
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11593006/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: 'Life on carbon monoxide: X-ray structure of Rhodospirillum rubrum Ni-Fe-S
    carbon monoxide dehydrogenase.'
  snapshot_sha256: 4620da6db63638c69562455b92e0160d0e61e84834830baae02515f3df06923c
- evidence_id: native-nickel-iron-sulfur-nife4s5
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/nickel-iron-sulfur-nife4s5.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Protein-associated NiFe4S5 C-cluster core. Its owning reference
    is CHEBI:177874. The participant has no separate exact identifier.
  snapshot_sha256: ea2ce615b7a0656c16ca73ebbe6d1b7b0a8116a066ba516c0f03fd7cb5e1974a
- evidence_id: chemical-nickel-iron-sulfur-nife4s5
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:177874
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-nickel-iron-sulfur-nife4s5
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 658c52f38ad08b116286e310c8e5902925a362f9593ac6d36b5b9d084c38d6d5
- evidence_id: primary-11509720
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/11509720/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Crystal structure of a carbon monoxide dehydrogenase reveals a [Ni-4Fe-5S]
    cluster.
  snapshot_sha256: 430ab57168c68b74049e2a1c1bc472b27694cdfed4a5a48b2df0e2cb02dab023
- evidence_id: native-pantetheine-4-phosphate
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/pantetheine-4-phosphate.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is Ser36-linked phosphopantetheine arm of ACP. Its owning reference
    is CHEBI:16858. The participant has no separate exact identifier.
  snapshot_sha256: 87635f7fb7311e4bef25e4fd7089cb2b887262612cd91c3252244860976eda10
- evidence_id: chemical-pantetheine-4-phosphate
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:16858
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-pantetheine-4-phosphate
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T073416Z-pantetheine-4-phosphate-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 2ec79ff295897bb6ccd1aba4127ec49df5beb78c7129a40188e60cc414108071
- evidence_id: primary-7559576
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7559576/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Cloning, overproduction, and characterization of the Escherichia coli holo-acyl
    carrier protein synthase.
  snapshot_sha256: 8018191308056d27e057d0f09cb90329c9deb6080975f9645ee9a4b51792309d
- evidence_id: native-pyruvoyl-cofactor
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/cofactors/pyruvoyl-cofactor.yaml
  locator: /causal_graphs/0/nodes and /causal_graphs/0/limitations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The node is N-terminal pyruvoyl group in mature histidine decarboxylase.
    Its owning reference is CHEBI:15361. Its participant identifier is CHEBI:45360.
  snapshot_sha256: 4ad5c010f1fdbca7c8c8bd7dd999b1a4a81fe324b34fcb396f43af22e6af19b6
- evidence_id: chemical-pyruvoyl-cofactor
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:15361
  locator: Retained issuing-authority projection in data/provenance/seed_sources.json,
    named ChEBI entry, chemical_data and ontology_relations
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Checked the reference entity’s name, available formula and relationships
    against the corrected node and the experimental scope.
- evidence_id: original-pyruvoyl-cofactor
  kind: prior_review
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/reviews/structured/20261211T062034Z-pyruvoyl-cofactor-causal-independent/review.yaml
  locator: Previous record-specific review, source.inputs and assessments
  accessed_at: '2026-12-12T04:13:22Z'
  support: context_only
  summary: This independent review identifies the earlier exact bytes and assesses
    the original graph sources and limits. The changed fields received a separate
    assessment here.
  snapshot_sha256: 26dc9f99d0512a7696150c457f16f53656ec5b259f869799281de4196b5425f8
- evidence_id: primary-8464063
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8464063/
  locator: Retained PubMed article abstract; complete citation in the native graph
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: Refined structure of the pyruvoyl-dependent histidine decarboxylase from
    Lactobacillus 30a.
  snapshot_sha256: 52392bacba016f6488ddf335afdde3a9904396328d04c6c8cfefdd4c72a675d4
- evidence_id: xref-pyruvoyl-cofactor
  kind: record_content
  reference: https://github.com/CultureBotAI/CofactorMech/blob/0f38ac5ea631c471033cb7bec5c7cb12e9c614c9/data/provenance/README.md
  locator: Cofactor coverage notes, pyruvoyl group and hydroxocobalamin entries
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The corpus retains an accession for this exact chemical participant as
    well as the distinct owning record reference.
- evidence_id: native
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/actions/runs/48929261048/job/150487217663
  locator: Push job for 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9, step 7 (Native checks);
    independently inspected hosted job status
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The hosted native lint, schema, record, source and history checks and tests
    passed on the scientific input.
  snapshot_sha256: 8ed1a8b13d3ab4a6c1eb28b2007f16f57476e761946e079881fed8c99a96068d
- evidence_id: vendored
  kind: validation
  reference: https://github.com/CultureBotAI/CofactorMech/actions/runs/48929261048/job/150487217663
  locator: Push job for 0f38ac5ea631c471033cb7bec5c7cb12e9c614c9, step 8 (Canonical
    governance); independently inspected hosted job status
  accessed_at: '2026-12-12T04:13:22Z'
  support: supports
  summary: The hosted canonical governance check passed on the same source commit.
  snapshot_sha256: 8ed1a8b13d3ab4a6c1eb28b2007f16f57476e761946e079881fed8c99a96068d
assessments:
- assessment_id: form-cob-iii-alamin
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:cob-iii-alamin
  evidence_ids:
  - native-cob-iii-alamin
  - chemical-cob-iii-alamin
  - original-cob-iii-alamin
  - primary-20656910
  - xref-cob-iii-alamin
  summary: The material assayed by PduS was hydroxocobalamin. Its hydroxyl axial ligand
    distinguishes the substrate from the bare Co(III) corrinoid reference. The native
    coverage notes name the hydroxocobalamin accession.
- assessment_id: form-cobalamin
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:cobalamin
  evidence_ids:
  - native-cobalamin
  - chemical-cobalamin
  - original-cobalamin
  - primary-11160088
  - cobalamin-results
  summary: Cob(I)alamin is the reduced substrate of the adenosylation reaction. The
    pinned ChEBI projection lists this entity as a member of the broader cobalamin
    class. The separate product retains its own accession.
- assessment_id: form-dipyrromethane-cofactor
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:dipyrromethane-cofactor
  evidence_ids:
  - native-dipyrromethane-cofactor
  - chemical-dipyrromethane-cofactor
  - original-dipyrromethane-cofactor
  - primary-3042456
  summary: The NMR study assigns a cysteine linkage to one pyrrole of the dipyrromethane
    in the enzyme. The isolated dipyrromethane reference supplies its chemical context.
    The linkage evidence supports a descriptive participant label.
- assessment_id: form-ferroheme-c
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:ferroheme-c
  evidence_ids:
  - native-ferroheme-c
  - chemical-ferroheme-c
  - original-ferroheme-c
  - primary-1654086
  summary: The ferrous cytochrome c551 preparation contains the cysteine-linked heme.
    The structural analysis compares models with and without heme–peptide constraints.
    The thiol-capped chemical reference is a different form from the protein thioether.
- assessment_id: form-fmn-l-threonine
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:fmn-l-threonine
  evidence_ids:
  - native-fmn-l-threonine
  - chemical-fmn-l-threonine
  - original-fmn-l-threonine
  - primary-11163785
  summary: The mass spectrometry study assigns FMN to threonine residues in NqrB and
    NqrC. The pinned ChEBI relation explicitly identifies CHEBI:74346 as the residue
    derived from the free amino acid CHEBI:74347.
- assessment_id: form-iron-sulfur-2fe-2s
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:iron-sulfur-2fe-2s
  evidence_ids:
  - native-iron-sulfur-2fe-2s
  - chemical-iron-sulfur-2fe-2s
  - original-iron-sulfur-2fe-2s
  - primary-1902376
  summary: The structure is of an oxidized ferredoxin with a cysteine-coordinated
    diiron–disulfide core. ChEBI records several redox children of the generic diiron–disulfide
    class. The graph now uses the class as a reference.
- assessment_id: form-iron-sulfur-3fe-4s
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:iron-sulfur-3fe-4s
  evidence_ids:
  - native-iron-sulfur-3fe-4s
  - chemical-iron-sulfur-3fe-4s
  - original-iron-sulfur-3fe-4s
  - primary-2920839
  summary: The oxidized ferredoxin contains a protein-coordinated three-iron/four-sulfide
    site. The pinned ChEBI entry groups several electronic forms. The reference preserves
    the class without assigning a more specific accession.
- assessment_id: form-iron-sulfur-4fe-4s
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:iron-sulfur-4fe-4s
  evidence_ids:
  - native-iron-sulfur-4fe-4s
  - chemical-iron-sulfur-4fe-4s
  - original-iron-sulfur-4fe-4s
  - primary-18852451
  summary: The measured structural cubane and the reduced enzyme in the separate radical-generation
    experiment share a reference class. A reference-only assignment avoids requiring
    a single charge-specific ChEBI form for the preparations.
- assessment_id: form-iron-sulfur-8fe-7s
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:iron-sulfur-8fe-7s
  evidence_ids:
  - native-iron-sulfur-8fe-7s
  - chemical-iron-sulfur-8fe-7s
  - original-iron-sulfur-8fe-7s
  - primary-9063865
  summary: The study found the eight-iron/seven-inorganic-sulfur core in two preparations
    with changes in coordination and redox state. Their common record label is a valid
    reference despite the ligand-inclusive formula in the pinned ChEBI representation.
- assessment_id: form-iron-sulfur-oxygen-4fe-2o-2s
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  evidence_ids:
  - native-iron-sulfur-oxygen-4fe-2o-2s
  - chemical-iron-sulfur-oxygen-4fe-2o-2s
  - original-iron-sulfur-oxygen-4fe-2o-2s
  - primary-11106482
  summary: The structural model resolves the asymmetric mixed sulfido/oxo hybrid core
    and describes a further disordered bridging ligand. The H2Fe4O2S2 reference supplies
    the core assignment, with the bound-site microstate left open.
- assessment_id: form-mo-molybdopterin
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:mo-molybdopterin
  evidence_ids:
  - native-mo-molybdopterin
  - chemical-mo-molybdopterin
  - original-mo-molybdopterin
  - primary-19109249
  - pdb-xdh
  summary: The inactive desulfo XDH preparation and the 2W3R deposition support dioxo-hydroxo
    cofactor association. The remediated DYI representation uses a different formal
    charge. The record scaffold remains a reference and the graph retains its charge
    and valence limits.
- assessment_id: form-nickel-iron-sulfur-nife4s4
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:nickel-iron-sulfur-nife4s4
  evidence_ids:
  - native-nickel-iron-sulfur-nife4s4
  - chemical-nickel-iron-sulfur-nife4s4
  - original-nickel-iron-sulfur-nife4s4
  - primary-11593006
  summary: The structure identifies a NiFe3S4 cubane associated with a mononuclear
    iron and protein coordination. The H3Fe4NiS4 depiction supplies a core reference.
    The hydrogen caps belong to the reference depiction.
- assessment_id: form-nickel-iron-sulfur-nife4s5
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:nickel-iron-sulfur-nife4s5
  evidence_ids:
  - native-nickel-iron-sulfur-nife4s5
  - chemical-nickel-iron-sulfur-nife4s5
  - original-nickel-iron-sulfur-nife4s5
  - primary-11509720
  summary: The reduced enzyme contains a five-sulfur C-cluster with a four-sulfur
    environment around nickel. The H4Fe4NiS5 reference records this stoichiometry.
    The bound hydrogen count and individual metal valences remain unresolved.
- assessment_id: form-pantetheine-4-phosphate
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:pantetheine-4-phosphate
  evidence_ids:
  - native-pantetheine-4-phosphate
  - chemical-pantetheine-4-phosphate
  - original-pantetheine-4-phosphate
  - primary-7559576
  summary: The synthase transfers the phosphopantetheine group from CoA to ACP Ser36.
    Free phosphopantetheine supplies the record reference. The phosphoserine-linked
    arm can be identified in the graph without assigning it a free-compound accession.
- assessment_id: form-pyruvoyl-cofactor
  area: grounding
  topic: Identity of the graph participant
  outcome: supported
  target_ids:
  - CofactorMech:pyruvoyl-cofactor
  evidence_ids:
  - native-pyruvoyl-cofactor
  - chemical-pyruvoyl-cofactor
  - original-pyruvoyl-cofactor
  - primary-8464063
  - xref-pyruvoyl-cofactor
  summary: The histidine decarboxylase structure places the pyruvoyl cofactor formed
    by cleavage of the polypeptide. The corpus’s chemical coverage notes identify
    the pyruvoyl group as CHEBI:45360 and retain pyruvate as the owning reference.
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalamin
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:ferroheme-c
  - CofactorMech:fmn-l-threonine
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:mo-molybdopterin
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:pyruvoyl-cofactor
  rationale: These records share one grounding correction and retain their distinct
    chemical, organism and experimental scopes. Each earlier graph review remains
    separately identifiable.
  evidence_ids:
  - schema
  - audit
scope:
  description: Chemical identity at corrected cofactor nodes and the associated history
    delta.
  selection: Every maintained cofactor record carrying reference_chemical_id at revision
    0f38ac5ea631c471033cb7bec5c7cb12e9c614c9.
  coverage: full
  population_size: 15
  reviewed_target_ids:
  - CofactorMech:cob-iii-alamin
  - CofactorMech:cobalamin
  - CofactorMech:dipyrromethane-cofactor
  - CofactorMech:ferroheme-c
  - CofactorMech:fmn-l-threonine
  - CofactorMech:iron-sulfur-2fe-2s
  - CofactorMech:iron-sulfur-3fe-4s
  - CofactorMech:iron-sulfur-4fe-4s
  - CofactorMech:iron-sulfur-8fe-7s
  - CofactorMech:iron-sulfur-oxygen-4fe-2o-2s
  - CofactorMech:mo-molybdopterin
  - CofactorMech:nickel-iron-sulfur-nife4s4
  - CofactorMech:nickel-iron-sulfur-nife4s5
  - CofactorMech:pantetheine-4-phosphate
  - CofactorMech:pyruvoyl-cofactor
  exclusions:
  - target: Legacy cross-corpus relations and other graph-bearing records
    reason: The correction changes only the selected graph anchors. Prior edge reviews
      remain available at their original immutable inputs.
limitations:
- Primary abstracts, retained structural information and previous independent assessments
  support the bounded chemical-identity checks. Primary-text access varied by source.
  These assessments are limited to the corrected participant assignments.
- The three upstream identity blocks and three exact-form evidence gaps remain outside
  this corrected cohort. Their documented dispositions are preserved.
related_reviews:
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T073416Z-cob-iii-alamin-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261210T085953Z-cobalamin-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T054024Z-dipyrromethane-cofactor-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T073416Z-ferroheme-c-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T055911Z-fmn-l-threonine-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-iron-sulfur-2fe-2s-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-iron-sulfur-3fe-4s-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-iron-sulfur-4fe-4s-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-iron-sulfur-8fe-7s-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-iron-sulfur-oxygen-4fe-2o-2s-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T073416Z-mo-molybdopterin-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T071431Z-nickel-iron-sulfur-nife4s4-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T071431Z-nickel-iron-sulfur-nife4s5-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T073416Z-pantetheine-4-phosphate-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
- repository: CultureBotAI/CofactorMech
  review_id: 20261211T062034Z-pyruvoyl-cofactor-causal-independent
  relationship: Earlier scientific assessment of graph edges and experimental scope
    before the participant-field correction.
links:
- https://github.com/CultureBotAI/CofactorMech/issues/74
```
