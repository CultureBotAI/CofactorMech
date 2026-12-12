# Causal-graph campaign closeout under the owner's decision

The owner directed this campaign to finish with PR #23 still a draft, the two ChEBI correction requests unposted, three records blocked on upstream identity corrections, and the remaining three exact-form evidence gaps investigated and documented. This decision supersedes the earlier reports' administrative statements that all six gaps prevent campaign completion or that external posting awaits authorization. Their scientific findings remain part of the evidence history.

At input revision `eef6af15f476dfd0e14b935c8c36518bb338eec8`, the corpus has **122 records, 116 records with graphs, 117 graphs and 161 edges**. All 116 graph-bearing records have independent reviews of their causal-graph additions matching their current record bytes. Six records still have no graph. Campaign closeout does not assert complete scientific coverage.

## Three records blocked on upstream identity corrections

| Record | Disposition | Requirement before graph curation resumes |
| --- | --- | --- |
| [Iron–iron cofactor](../../data/cofactors/iron-iron-cofactor.yaml), CHEBI:60504 | **BLOCKED_UPSTREAM_IDENTITY** | Resolve the legacy nitrogen-containing depiction and P-cluster definition against the experimentally identified carbide-containing FeFe catalytic cofactor, then reassess affected mappings. |
| [Iron–vanadium cofactor](../../data/cofactors/iron-vanadium-cofactor.yaml), CHEBI:60357 | **BLOCKED_UPSTREAM_IDENTITY** | Resolve the central-element, sulfur-count and additional-ligand differences between the legacy depiction and the structurally characterized FeV cofactor, then reassess affected mappings. |
| [Factor IIIm cobamide](../../data/cofactors/factor-iiim-cobamide.yaml), CHEBI:157765 | **BLOCKED_UPSTREAM_IDENTITY** | Resolve the native C5-methoxy lower-base identity against the deposited C6 depiction, separately preserving the cobalt coordination uncertainty. |

The [reviewed six-record gap report](2026-12-11-remaining-evidence-gaps.md) supplies the primary structural sources and detailed discrepancies. The owner has decided to keep both reviewed ChEBI requests **UNPOSTED**. No upstream contact, chemical replacement, invented identifier or new mechanistic assertion is part of this closeout. Native record identifiers, chemical groundings, links and histories remain unchanged.

## Exact-form follow-up

### Heme d cis-diol and cis-spirolactone

The additional reduction lead is [Loewen et al. (1993), DOI 10.1021/bi00089a035](https://doi.org/10.1021/bi00089a035). The section “Azide Binding to HPII” (p. 10161) and Figure 8 (p. 10163) report that peroxide treatment of azide-bound HPII in CO-saturated buffer produces a carbonmonoxy ferroenzyme. The caption presents the Fe(II)–CO assignment as presumed. This is positive evidence for a reduced protein-bound preparation; a lack of ferrous HPII observations is not the remaining gap. The paper also distinguishes wild-type and mutant preparations and reports variable protoheme content.

The treated species' ring connectivity is not established by that experiment. The paper uses the older cis-diol model; the later [1996 catalase structures](https://doi.org/10.1074/jbc.271.15.8863) identify the ordinary HPII/Penicillium vitale cofactor as a cis-spirolactone. Those structures do not independently identify the cofactor after the 1993 azide/CO/peroxide treatment. Combining the two preparations would add an unverified chemical-identity assumption.

The earlier [primary-evidence follow-up](2026-12-11-remaining-evidence-followup.md) also distinguishes extracted ferrous pyridine–CO material, ferric intact catalase measurements, and demetalized/esterified derivatives. None jointly establishes the exact Fe(II) cis-diol or Fe(II) cis-spirolactone and a supported relation in the same defined preparation.

The complete primary XML for [van der Velden et al. (2026), DOI 10.1126/sciadv.aec9946](https://doi.org/10.1126/sciadv.aec9946), provides a further identity check. Its Results describe the E. coli cytochrome-bd-I heme-d spirolactone as **trans**, correcting earlier cis models; the authors qualify broader extension to other bd enzymes because of map-resolution limits. This observation cannot be attached to either cis anchor. The assessment uses the authors' text and does not claim an independent reconstruction or visual re-analysis of supplementary Figure S6. Reduced-heme measurements in the study do not convert its trans identity into cis evidence.

Both records therefore remain **UNRESOLVED_EXACT_FORM_EVIDENCE**. For CHEBI:62811, the missing evidence is an intact Fe(II) open cis-diol in a defined microbial assay or protein. For CHEBI:47459, the missing evidence is a defined Fe(II) cis-spirolactone preparation with a supported interaction or transformation. Generic heme-d spectra, ferric catalase structures and trans-heme-d observations are insufficient substitutions.

### Mo-MGD

The original [Kardinahl et al. (1999) study](https://doi.org/10.1046/j.1432-1327.1999.00201.x), inspected as a complete publisher PDF, identifies the guanine-containing pterin component and distinguishes aerobic, anaerobic and reduced enzyme preparations. Its cofactor characterization and EPR discussion (pp. 545–547) do not assign the mono-MGD Mo(VI) dioxo-hydroxo structure represented by CHEBI:71343. “Fully oxidized” fluorescence characterization of the extracted pterin must not be read as a molybdenum oxidation-state determination.

The related [Nunn et al. (2010) study](https://doi.org/10.1074/jbc.M110.146332), inspected through rendered Methods, Table 1 and the Results subsection “Glycolaldehyde Oxidoreductase and Glycolaldehyde Dehydrogenase,” measures cell-extract glycolaldehyde oxidation with DCPIP and attributes it most likely to the previously reported glyceraldehyde oxidoreductase. Those sections supply no joint oxidation-state/terminal-ligand assignment for CHEBI:71343. The study does not close the exact-form gap.

The record remains **UNRESOLVED_EXACT_FORM_EVIDENCE**. A qualifying primary experiment or explicit primary author model must identify both the mono-MGD ligand and the stated Mo(VI) terminal-ligand arrangement and support the graph relation. Activity of a generic molybdenum aldehyde oxidoreductase, Mo(V) EPR, bis-MGD enzymes and MCD structures do not supply that joint assignment.

## Scope, provenance and verification

This is a bounded evidence assessment, not a claim that qualifying experiments do not exist anywhere. The new follow-up covered HPII reduction/CO trapping, heme-d stereochemistry and ring connectivity, and Mo-MGD coordination/biosynthesis searches. CBORG's service quota prevented further Valency calls; web discovery and retained primary sources were used. For Nunn2010, shared-library retrieval failed and the Europe PMC XML endpoint returned errors on both attempts; selected primary text was subsequently inspected through the rendered PMC page. That saved response is not an original HTML/XML/PDF or a claim of complete full-text inspection. Source acquisition and access limits are recorded in the accompanying manifest. Original source bodies remain in private durable storage, outside public Git.

The [coverage inventory](2026-12-11-expansion-coverage.yaml) records all six dispositions without counting them as graph-bearing records. The historical scientific input and reviews remain unchanged; the remote branch's merged diagram-rendering changes are preserved. The full local gates passed: `just check` (309 tests passed, 3 skipped), closed-schema validation, `just check-vendored` (22 artifacts), and catalogue build/check (122 records, 123 pages). The [closeout manifest](2026-12-11-owner-closeout.yaml) binds the validation logs and source registrations; the [independent closeout audit](2026-12-11-owner-closeout-review.json) reviews the report and coverage metadata without claiming a new native-record review. The three new selected sources have verified durable local registrations, with Drive publication pending. PR #23 remains a draft; no merge is authorized.
