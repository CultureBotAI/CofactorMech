"""Regression checks for cofactor identities, evidence placement and qualified links."""
import json
import re
from pathlib import Path

import pytest

from cofactormech.seed_audit import pointer

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def paper_sources():
    index = json.loads((ROOT / "data/provenance/seed_sources.json").read_text())
    return {s["reference"]: s["data"] for s in index["sources"]}


def record(slug):
    return json.loads((ROOT / "data/cofactors" / f"{slug}.yaml").read_text())


def test_pr23_coverage_addendum_links_to_the_six_initial_findings():
    report = (ROOT / "curation/causal_graphs/2026-12-12-pr23-review.md").read_text()
    destinations = set(re.findall(r"\[[^\]]+\]\(([^)]+)\)", report))
    for number in range(70, 76):
        assert f"https://github.com/CultureBotAI/CofactorMech/issues/{number}" in destinations


@pytest.mark.parametrize("slug,pmid,context", [
    ("copper-sulfur-4cu-s", "24364717", "CuZ*"),
    ("coenzyme-f420", "19761261", "Methanopyrus kandleri"),
    ("coenzyme-f420", "10896222", "CHEBI:43034"),
    ("fo-deazariboflavin", "10896222", "PhrA"),
    ("chlorophyll-c1", "16664694", "Phaeodactylum tricornutum"),
    ("chlorophyll-c2", "16664694", "Phaeodactylum tricornutum"),
    ("chlorophyll-d", "33879791", "P740"),
    ("coenzyme-f430", "20520712", "activates methane"),
    ("ferriheme-b", "14646074", "Proteus mirabilis"),
    ("ferriheme-b", "9479449", "oxoferryl"),
    ("factor-iiim-cobamide", "2821001", "Neomoorella thermoacetica"),
    ("factor-iiim-cobamide", "8449924", "equal efficiency"),
    ("divinyl-chlorophyll-a-prime", "27334004", "four marine Prochlorococcus strains"),
    ("geranylgeranyl-bacteriochlorophyll-a", "34323477", "2.76 A"),
    ("geranylgeranyl-bacteriochlorophyll-a", "24301602", "Rhodospirillum rubrum"),
    ("geranylgeranyl-bacteriochlorophyll-a", "11872709", "bchP variant"),
    ("geranylgeranyl-bacteriochlorophyll-a", "12719425", "functionally substitute"),
    ("adenosylpseudocobalamin", "221006", "Lactobacillus leichmannii"),
    ("adenosylpseudocobalamin", "10940017", "Clostridium cochlearium"),
    ("adenosylpseudocobalamin", "17888910", "Lactobacillus reuteri CRL1098"),
    ("adenosylpseudocobalamin", "19889098", "CbiZ"),
])
def test_chemical_claim_keeps_its_primary_observation(slug, pmid, context, paper_sources):
    data = record(slug)
    url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
    entries = [e for e in data["evidence"] if e["reference"] == url]
    assert entries
    cited = pointer(paper_sources[url], entries[0]["locator"])
    assert cited["source"] == "MED" and cited["id"] == pmid
    assert context in data["description"]


def test_four_copper_one_sulfide_center_has_the_correct_name():
    data = record("copper-sulfur-4cu-s")
    assert data["chemical_id"] == "CHEBI:33730"
    assert "CuZ*" in data["name"]


def test_ferroheme_b_protein_observation_is_scoped_to_its_chemical_form():
    data = record("ferroheme-b")
    assert data["chemical_id"] == "CHEBI:17627"
    assert "CHEBI:60344" in data["description"]
    assert "A0A224AU14" in data["description"]
    assert "https://rest.uniprot.org/uniprotkb/A0A224AU14.json" in {
        e["reference"] for e in data["evidence"]
    }


@pytest.mark.parametrize(
    ("slug", "ambiguous_target", "native_edge"),
    [
        ("heme-d-cis-diol", "MetaCyc:PWY-7545", "e046"),
        ("mo-mcd", "MetaCyc:PWY-6993", "nic-edge-096"),
    ],
)
def test_ambiguous_pathway_chemical_stays_a_gap(slug, ambiguous_target, native_edge):
    cofactor = record(slug)
    assert all(link["identifier"] != ambiguous_target for link in cofactor["related_records"])
    assert any(
        gap["corpus"] == "pathwaymech" and native_edge in gap["reason"]
        and ambiguous_target in gap["reason"]
        for gap in cofactor["research_gaps"]
    )


@pytest.mark.parametrize(
    ("slug", "pmid"),
    [
        ("heme-d-gamma-spirolactone", "8621527"),
        ("pyrroloquinoline-quinol", "10508152"),
        ("myo-inositol-hexakisphosphate", "16141067"),
    ],
)
def test_enzyme_observations_have_their_primary_citation(slug, pmid):
    assert any(
        item["reference"] == f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        for item in record(slug)["evidence"]
    )


def test_prenylation_adds_a_fourth_ring():
    cofactor = record("prenyl-fmn")
    assert "tricyclic" not in cofactor["description"].lower()
    assert any("CHEBI:38163" in item["claim"] for item in cofactor["evidence"])


def test_phosphopantetheine_carrier_does_not_include_citrate_lyase():
    assert "citrate lyase" not in record("pantetheine-4-phosphate")["description"].lower()


def test_nadph_bound_example_matches_the_reviewed_oxidoreductase():
    description = record("nadph")["description"]
    assert "Q9RCG0" in description
    assert "type-2 isopentenyl" not in description.lower()


def test_five_sulfur_codh_description_names_the_measured_exemplar():
    description = record("nickel-iron-sulfur-nife4s5")["description"]
    assert "Q9F8A8" in description and "crystal structure" in description.lower()


def pubmed_ids(evidence):
    prefix = "https://pubmed.ncbi.nlm.nih.gov/"
    return {entry["reference"][len(prefix):].strip("/") for entry in evidence
            if entry["reference"].startswith(prefix)}


def test_dictyostelium_pah_assay_and_in_vivo_evidence():
    cofactor = record("tetrahydrodictyopterin")
    assert {"18835579", "21871890"} <= pubmed_ids(cofactor["evidence"])
    assert all(context in cofactor["description"] for context in ("in vitro", "Ax2", "in vivo"))


def test_zeaxanthin_claim_stops_at_isia_association():
    cofactor = record("zeaxanthin")
    assert {"16086587", "19289052"} <= pubmed_ids(cofactor["evidence"])
    assert "unresolved" in cofactor["description"]


def test_decarboxylated_sam_donates_aminopropyl_group():
    cofactor = record("s-adenosyl-l-methionine")
    assert "17585781" in pubmed_ids(cofactor["evidence"])
    assert "decarboxylated sam" in cofactor["description"].lower()


def test_sam_exemplar_identifies_assayed_strain():
    cofactor = record("s-adenosyl-l-methionine")
    link = next(link for link in cofactor["related_records"] if link["identifier"] == "EC:4.1.99.14")
    assert all(identifier in link["basis"] for identifier in ("Y412MC61", "DSM 13240"))
    assert "16968710" in pubmed_ids(link["evidence"])


def test_dihydrolipoamide_scopes_redox_pair_to_bound_residues():
    cofactor = record("r-dihydrolipoamide")
    assert cofactor["chemical_id"] == "CHEBI:43711"
    assert all(chebi_id in cofactor["description"] for chebi_id in ("CHEBI:83100", "CHEBI:83099"))


def test_sodium_conditional_binding_is_not_a_thermitase_requirement():
    cofactor = record("sodium")
    assert "1993669" in pubmed_ids(cofactor["evidence"])
    assert all(link["identifier"] != "EC:3.4.21.66" for link in cofactor["related_records"])
    assert any("EC:3.4.21.66" in gap["reason"] for gap in cofactor["research_gaps"])


def test_metal_exclusions_acknowledge_in_vivo_strontium_substitution():
    provenance = (ROOT / "data" / "provenance" / "README.md").read_text()
    assert "14990562" in provenance
    assert "zero\n    eukaryotic or physiological metalloenzyme roles exist" not in provenance


def test_factor_iiim_discloses_pdb_modeling_caveat_and_uniprot_support(paper_sources):
    cofactor = record("factor-iiim-cobamide")
    assert cofactor["chemical_id"] == "CHEBI:157765"
    assert {"2821001", "8449924", "22419154"} <= pubmed_ids(cofactor["evidence"])
    q07340_locs = {
        e["locator"]
        for e in cofactor["evidence"]
        if e["reference"] == "https://rest.uniprot.org/uniprotkb/Q07340.json"
    }
    assert {"JSON Pointer /comments/0", "JSON Pointer /features/7"} <= q07340_locs
    assert any(
        e["reference"] == "https://rest.uniprot.org/uniprotkb/Q07341.json"
        and e["locator"] == "JSON Pointer /features/2"
        for e in cofactor["evidence"]
    )
    pmc_entry = next(
        e for e in cofactor["evidence"] if e["reference"] == "https://pubmed.ncbi.nlm.nih.gov/22419154/"
    )
    summary = pointer(paper_sources[pmc_entry["reference"]], pmc_entry["locator"])
    assert "thermal disorder" in summary.lower() and "recombinant MeTr" in summary
    assert "MeTr expressed in Escherichia coli" in pmc_entry["claim"]
    desc = cofactor["description"]
    assert "CHEBI:157767" in desc and "base-on" in desc
    assert "thermal disorder" in desc and "5,6-dimethylbenzimidazole" in desc


def test_factor_iiim_regioisomer_discrepancy_has_structural_evidence(paper_sources):
    cofactor = record("factor-iiim-cobamide")
    smiles = {
        e["reference"].split("/")[-1]: pointer(paper_sources[e["reference"]], e["locator"])
        for e in cofactor["evidence"] if e["locator"] == "JSON Pointer /default_structure/smiles"
    }
    assert set(smiles) == {"CHEBI:157765", "CHEBI:157767"}
    assert all(smiles.values())
    assert "32503839" in pubmed_ids(cofactor["evidence"])
    assert "C5-methoxy" in cofactor["description"] and "C6-methoxy" in cofactor["description"]


def test_factor_iiim_coii_reactivation_and_strength_of_spectroscopic_evidence(paper_sources):
    cofactor = record("factor-iiim-cobamide")
    assert "Inactive Co(II) requires reductive reactivation" in cofactor["description"]
    entry = next(e for e in cofactor["evidence"] if e["reference"].endswith("/2821001/"))
    summary = pointer(paper_sources[entry["reference"]], entry["locator"])["abstract_finding"]
    for text in (entry["claim"], summary):
        assert "suggest" in text.lower() and "base-off" in text.lower()


def test_factor_iiim_large_subunit_residues_are_scoped_to_the_selected_feature(paper_sources):
    cofactor = record("factor-iiim-cobamide")
    entry = next(e for e in cofactor["evidence"] if e["locator"] == "JSON Pointer /features/7")
    annotated = pointer(paper_sources[entry["reference"]], entry["locator"])
    assert annotated["location"]["start"]["value"] == annotated["location"]["end"]["value"] == 340
    assert "Thr-340" in entry["claim"] and "ECO:0000305" in entry["claim"]
    assert all(residue not in entry["claim"] for residue in ("346", "370", "373", "433"))


def test_divinyl_chlorophyll_a_prime_scopes_rule_based_uniprot_and_hplc():
    cofactor = record("divinyl-chlorophyll-a-prime")
    assert cofactor["chemical_id"] == "CHEBI:189420"
    assert "27334004" in pubmed_ids(cofactor["evidence"])
    desc = cofactor["description"]
    assert "review" in desc.lower()
    assert "ECO:0000255" in desc and "ECO:0000250" in desc
    assert "His-698" in desc and "remains pending" in desc


def test_geranylgeranyl_bchla_distinguishes_native_r_rubrum_and_bchp_substitution(paper_sources):
    cofactor = record("geranylgeranyl-bacteriochlorophyll-a")
    assert cofactor["chemical_id"] == "CHEBI:91131"
    assert {"34323477", "24301602", "11872709", "12719425"} <= pubmed_ids(cofactor["evidence"])
    qian = next(
        e for e in cofactor["evidence"] if e["reference"] == "https://pubmed.ncbi.nlm.nih.gov/12719425/"
    )
    assert qian["title"].startswith("Qian et al. (2003)")
    desc = cofactor["description"]
    assert "CHEBI:30033" in desc and "Rhodobacter sphaeroides bchP" in desc
    assert "16 alpha-beta units" in desc
    for pmid in ("34323477", "12719425"):
        entry = next(e for e in cofactor["evidence"] if e["reference"].endswith(f"/{pmid}/"))
        summary = pointer(paper_sources[entry["reference"]], entry["locator"])["abstract_finding"]
        assert "16 LH1 alpha-beta units" in entry["claim"]
        assert "16 LH1 alpha-beta units" in summary


def test_adenosylpseudocobalamin_scopes_n7_structure_and_ortholog_selectivity(paper_sources):
    cofactor = record("adenosylpseudocobalamin")
    assert cofactor["chemical_id"] == "CHEBI:48573"
    assert cofactor["categories"] == ["COENZYME"]
    assert {"221006", "10940017", "17888910", "31551329", "19889098", "27040778"} <= pubmed_ids(
        cofactor["evidence"]
    )
    pmc_entry = next(
        e for e in cofactor["evidence"] if e["reference"] == "https://pubmed.ncbi.nlm.nih.gov/31551329/"
    )
    summary = pointer(paper_sources[pmc_entry["reference"]], pmc_entry["locator"])
    assert "CN[Ade]Cba" in summary and "Ado[2-MeAde]Cba" in summary
    desc = cofactor["description"]
    assert "alpha-N7-glycosidic" in desc and "N9-adenyl" in desc
    assert "cob(II)amide" in desc
    assert "Ado[Ade]Cba" in desc and "CN[Ade]Cba" in desc and "Ado[2-MeAde]Cba" in desc


def test_adenosylpseudocobalamin_scopes_growth_rescue_to_the_assay(paper_sources):
    cofactor = record("adenosylpseudocobalamin")
    entry = next(e for e in cofactor["evidence"] if e["reference"].endswith("/27040778/"))
    source = paper_sources[entry["reference"]]
    assert source["pmcid"] == "PMC4850488"
    summary = pointer(source, entry["locator"])
    for text in (summary, cofactor["description"]):
        assert "cyanopseudocobalamin" in text
        assert "inferred" in text.lower()
    assert "five axenic marine Synechococcus strains" in cofactor["description"]
    assert "No corrinoid was detectable" in cofactor["description"]


@pytest.mark.parametrize("anchors", [
    ("121 distinct ChEBI identifiers", "135 distinct comment texts"),
    ("C20H22MoN10O15P2S2", "34183818"),
    ("reassigned to D-monapterin", "1782220"),
    ("Mht1 and Sam4", "17264075", "20421295"),
    ("CHEBI:83094", "CHEBI:83099", "2121129"),
])
def test_followup_coverage_preserves_search_units_and_exclusion_evidence(anchors):
    provenance = (ROOT / "data/provenance/README.md").read_text()
    followup = provenance.split("## Microbiology-domain follow-up expansion", 1)[1]
    normalized = " ".join(followup.replace("*", "").split())
    for anchor in anchors:
        assert anchor in normalized
