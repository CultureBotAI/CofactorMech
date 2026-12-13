"""Offline cofactor retrieval pilot for the first-map evaluation, 2026-12-13.

Read the frozen corpus, a verified public CLAW pipeline and its cached BGE weights.
Write input JSONL, verified SQLite vectors and a retrieval receipt to --output.
"""

import argparse
import hashlib
import json
import os
import runpy
from pathlib import Path

from evaluate_first_map import REVISION, TERMS, independent_description, read_inputs

PIPELINE_SHA256 = "9ef7708303150938c8f2c2a81885d9184ed0a7af0a78d9acc88c01224339b5fe"
CANARY_ID = "CofactorMech:biotin"


def documents(records, cleaned):
    for r in records:
        slug = r["id"].removeprefix("CofactorMech:")
        description = independent_description(r) if cleaned else r["description"]
        text = (r["name"] + "\n" + description).strip()
        yield {
            "identifier": r["id"], "label": r["name"], "category": "|".join(r["categories"]),
            "source_path": f"data/cofactors/{slug}.yaml", "page": f"records/{slug}/",
            "adapter_version": "cofactor-first-map-clean-v2" if cleaned else "cofactor-first-map-raw-v1",
            "text": text, "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
        }


def ranking(keys, vectors, query, skip=None):
    # CLAW verifies the persisted vectors are unit-normalized. Rank by cosine.
    scores = (
        (sum(x * y for x, y in zip(vector, query, strict=True)), key)
        for key, vector in zip(keys, vectors, strict=True) if key != skip
    )
    return [key for _, key in sorted(scores, key=lambda pair: (-pair[0], pair[1]))[:5]]


def retrieve(args):
    if hashlib.sha256(args.pipeline.read_bytes()).hexdigest() != PIPELINE_SHA256:
        raise ValueError("Use the CLAW embedding_pipeline.py revision documented in the evaluation")
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    pipeline = runpy.run_path(str(args.pipeline))
    records, _ = read_inputs()
    records.sort(key=lambda record: record["id"])
    raw = list(documents(records, False))
    clean = list(documents(records, True))
    if args.mode == "plan":
        return {"revision": REVISION, "records": len(raw), "cleaned_texts_changed": sum(
            a["text"] != b["text"] for a, b in zip(raw, clean, strict=True)
        ), "queries": list(TERMS), "pipeline_sha256": PIPELINE_SHA256}

    args.output.mkdir(parents=True, exist_ok=True)
    database = args.output / "vectors.sqlite"
    profile, encoder = pipeline["local_encoder"]("cpu")
    profile_key = pipeline["profile_id"](profile)

    def read_vectors(rows):
        with pipeline["cache_connection"](database) as db:
            result = []
            digest = hashlib.sha256()
            for row in rows:
                blob = pipeline["cached_vector"](db, profile_key, row, profile["dimension"])
                if blob is None:
                    raise ValueError(f"Missing persisted vector for {row['identifier']}")
                digest.update(blob)
                result.append(pipeline["unpack_vector"](blob, profile["dimension"]))
            return result, digest.hexdigest()

    canary_index = next(i for i, row in enumerate(raw) if row["identifier"] == CANARY_ID)
    canary_rows = {"raw": [raw[canary_index]], "clean": [clean[canary_index]]}
    if args.mode == "full":
        # Reopen both persisted representations, including their digests and normalization.
        for sample in canary_rows.values():
            read_vectors(sample)
    inputs = canary_rows if args.mode == "canary" else {"raw": raw, "clean": clean}
    receipt = {"revision": REVISION, "pipeline_sha256": PIPELINE_SHA256, "profile": profile,
               "sets": {}}
    matrices = {}
    for name, rows in inputs.items():
        path = args.output / f"{name}-{args.mode}.jsonl"
        path.write_bytes(b"".join(pipeline["canonical"](row) + b"\n" for row in rows))
        run = pipeline["populate_cache"](path, database, profile, encoder, batch_size=4)
        matrices[name], digest = read_vectors(rows)
        run["ordered_vector_sha256"] = digest
        receipt["sets"][name] = run

    if args.mode == "full":
        keys = [r["id"] for r in records]
        anchors = {term: {r["id"] for r in records if term in r["description"].lower()}
                   for term in TERMS}
        queries = encoder(list(TERMS)).tolist()
        selected = {}
        query_results = {}
        for name, vectors in matrices.items():
            selected[name] = [ranking(keys, vectors, vector, skip=key)
                              for key, vector in zip(keys, vectors, strict=True)]
            query_results[name] = {}
            for term, query in zip(TERMS, queries, strict=True):
                top = ranking(keys, vectors, query)
                query_results[name][term] = {
                    "ids": top, "literal_matches_in_top5": len(set(top) & anchors[term]),
                    "literal_matches_in_catalogue": len(anchors[term]),
                }
        receipt["query_top5"] = query_results
        pairs = list(zip(selected["raw"], selected["clean"], strict=True))
        receipt["neighbour_comparison"] = {
            "same_first_neighbour": sum(a[0] == b[0] for a, b in pairs),
            "common_top5_slots": sum(len(set(a) & set(b)) for a, b in pairs),
            "total_top5_slots": len(pairs) * 5,
        }
        # The canary exercises a name-only cleaned representation.
        receipt["canary_neighbours"] = {
            "record": CANARY_ID, "raw_top5": selected["raw"][canary_index],
            "clean_top5": selected["clean"][canary_index],
        }
    pipeline["atomic_json"](args.output / f"{args.mode}-receipt.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "canary", "full"))
    parser.add_argument("--pipeline", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    print(json.dumps(retrieve(parser.parse_args()), indent=2))
