"""Evaluate first-map coverage for the fleet map plan (2026-12-13).

Read the published record and source blobs from Git. Print the text eligibility,
literal-search comparison and exact ChEBI structure snapshot coverage as JSON.
"""

import io
import json
import subprocess
import tarfile
from pathlib import Path

REVISION = "73e633bd2986ccc0cb46804cb11a8e74d60fc20d"
ROOT = Path(__file__).resolve().parents[2]
CORPUS = "data/cofactors"
SOURCES = "data/provenance/seed_sources.json"
TERMS = ("oxidized", "reduced", "covalently", "stereoisomer")
IDENTITY_PHRASE = "is represented by the precise ChEBI entity"
QUALIFICATION = (
    "Cofactor roles are organism- and enzyme-context annotations and do not establish "
    "bioavailability or a universal requirement."
)
SEED_QUALIFICATION = (
    "Cofactor roles are chemical-context annotations; ingredient links describe chemical "
    "supply and do not establish uptake, bioavailability or a requirement for every organism."
)


def independent_description(record):
    """Remove exact catalogue templates. An empty result retains the label only."""
    intro = f"{record['name']} {IDENTITY_PHRASE} {record['chemical_id']}."
    text = record["description"].removeprefix(intro)
    for sentence in (QUALIFICATION, SEED_QUALIFICATION):
        text = text.replace(sentence, "")
    return text.strip()



def read_inputs():
    archive = subprocess.check_output(
        ["git", "archive", REVISION, "--", CORPUS, SOURCES], cwd=ROOT
    )
    records = []
    with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
        for blob in tree:
            if blob.name.startswith(CORPUS + "/") and blob.name.endswith(".yaml"):
                # The native history writer emits JSON as YAML.
                records.append(json.load(tree.extractfile(blob)))
        sources = json.load(tree.extractfile(SOURCES))["sources"]
    return records, sources


def evaluate():
    records, sources = read_inputs()
    ids = [r["id"] for r in records]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Expected a nonempty catalogue with distinct record IDs")
    text_candidates = [
        r for r in records if r["name"].strip() and r["description"].strip()
    ]
    query_results = {}
    for term in TERMS:
        # Frozen catalogue.html data-search fields, matched as in catalogue.js.
        native_hits = {
            r["id"] for r in records
            if term in " ".join([r["name"], r["id"], r["chemical_id"]]).lower()
        }
        narrative_hits = {
            r["id"] for r in text_candidates if term in r["description"].lower()
        }
        query_results[term] = {
            "native": len(native_hits),
            "description": len(narrative_hits),
            "additional_in_description": len(narrative_hits - native_hits),
        }

    structures = set()
    for source in sources:
        data = source["data"]
        smiles = (data.get("default_structure") or {}).get("smiles")
        if isinstance(smiles, str) and smiles.strip():
            accession = data["chebi_accession"]
            if source["reference"] != f"https://www.ebi.ac.uk/chebi/{accession}":
                raise ValueError(f"Structure-source identity mismatch: {accession}")
            structures.add(accession)
    chemical_ids = {r["chemical_id"] for r in records}
    return {
        "revision": REVISION,
        "catalogue_records": len(records),
        "eligible_name_and_description": len(text_candidates),
        "unique_descriptions": len({r["description"] for r in text_candidates}),
        "records_using_identity_phrase": sum(
            IDENTITY_PHRASE in r["description"] for r in text_candidates
        ),
        "records_using_qualification": sum(
            QUALIFICATION in r["description"] for r in text_candidates
        ),
        "records_using_seed_qualification": sum(
            SEED_QUALIFICATION in r["description"] for r in text_candidates
        ),
        "records_with_independent_description": sum(
            bool(independent_description(r)) for r in text_candidates
        ),
        "label_only_ids": sorted(
            r["id"] for r in text_candidates if not independent_description(r)
        ),
        "negated_covalently_ids": sorted(
            r["id"] for r in records if "non-covalently" in r["description"].lower()
        ),
        "literal_queries": query_results,
        "distinct_chemical_ids": len(chemical_ids),
        "record_ids_with_exact_structure_snapshot": sorted(
            r["id"] for r in records if r["chemical_id"] in structures
        ),
        "snapshot_accessions_outside_catalogue": sorted(structures - chemical_ids),
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))
