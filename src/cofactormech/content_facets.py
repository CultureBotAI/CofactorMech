"""Reader-facing metadata in complete, validated cofactor records."""

import re
from urllib.parse import unquote, urlsplit

PROFILE = {"version": 1, "features": [
    {"key": "linked-records", "short": "Link", "label": "Linked records"},
    {"key": "publications", "short": "Pub", "label": "Identity evidence with publication links"},
    {"key": "gaps", "short": "Gap", "label": "Documented research gaps"},
]}


def publication_reference(reference: str) -> bool:
    """Match article and DOI resource paths, excluding resolver search and information pages."""
    try:
        url = urlsplit(reference)
        if url.scheme not in {"https", "http"} or url.username is not None or url.password is not None:
            return False
        host = url.hostname
    except ValueError:
        return False
    path = unquote(url.path)
    if host in {"doi.org", "dx.doi.org"}:
        return bool(re.fullmatch(r"/10\.[0-9]{4,9}/[^\s]+", path))
    if host == "pubmed.ncbi.nlm.nih.gov":
        return bool(re.fullmatch(r"/[1-9][0-9]*/?", path))
    if host == "pmc.ncbi.nlm.nih.gov":
        return bool(re.fullmatch(r"/articles/PMC[1-9][0-9]*/?", path))
    if host in {"www.ncbi.nlm.nih.gov", "ncbi.nlm.nih.gov"}:
        return bool(re.fullmatch(r"/(?:pubmed/[1-9][0-9]*|pmc/articles/PMC[1-9][0-9]*)/?", path))
    return False


def record_vector(record):
    """Assess complete records after repository validation; invalid source data is a build error."""
    marked = {
        "linked-records": bool(record.get("related_records")),
        "publications": any(publication_reference(item["reference"]) for item in record.get("evidence", [])),
        "gaps": bool(record.get("research_gaps")),
    }
    return "".join("+" if marked[feature["key"]] else "-" for feature in PROFILE["features"])
