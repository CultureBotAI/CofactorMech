"""Regression checks for cofactor identities, evidence placement and qualified links."""
import json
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
