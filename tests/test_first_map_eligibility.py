"""Regression checks for the frozen first-map evaluation (PR 88)."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_frozen_map_eligibility():
    output = subprocess.check_output(
        [sys.executable, ROOT / "scripts/adhoc/evaluate_first_map.py"], cwd=ROOT
    )
    result = json.loads(output)
    assert result["eligible_name_and_description"] == 122
    assert result["records_with_independent_description"] == 109
    assert len(result["label_only_ids"]) == 13
    assert "CofactorMech:biotin" in result["label_only_ids"]
    assert "CofactorMech:cobalamin" not in result["label_only_ids"]
    assert result["records_using_seed_qualification"] == 14
    assert result["literal_queries"]["covalently"]["description"] == 9
    assert set(result["negated_covalently_ids"]) == {
        "CofactorMech:3-hydroxyechinenone", "CofactorMech:dmrl-cofactor"
    }

    receipt = json.loads((ROOT / "docs/evidence/first-map-retrieval.json").read_text())
    label_only = set(result["label_only_ids"])
    clean = receipt["query_top5"]["clean"]
    assert sum(rid in label_only for query in clean.values() for rid in query["ids"]) == 15
    assert set(clean["reduced"]["ids"]) <= label_only
