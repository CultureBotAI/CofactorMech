"""Exercise real HTML output, provenance, unsafe inputs and deployment boundaries."""
import hashlib
import json
import re
import shutil
import subprocess
from collections import Counter
from html import unescape
from pathlib import Path

import pytest
import yaml

from cofactormech.claw_facets.facets import verify
from cofactormech.content_facets import PROFILE, record_vector
from cofactormech.site import build, check_site, render_environment, safe_url

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(("reference", "expected"), [
    ("https://doi.org/10.1000/example", "+"),
    ("https://dx.doi.org/10.1000/example", "+"),
    ("https://www.ncbi.nlm.nih.gov/pubmed/12345/", "+"),
    ("https://ncbi.nlm.nih.gov/pmc/articles/PMC12345/", "+"),
    ("ftp://doi.org/10.1000/example", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/12345/", "+"),
    ("https://pmc.ncbi.nlm.nih.gov/articles/PMC12345/", "+"),
    ("https://doi.org/help", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/about/", "-"),
    ("https://pubmed.ncbi.nlm.nih.gov/?term=metadata", "-"),
    ("https://pmc.ncbi.nlm.nih.gov/articles/overview/", "-"),
    ("https://doi.org/10.1000/", "-"),
    ("https://name@doi.org/10.1000/example", "-"),
])
def test_publication_link_requires_an_identified_resource(reference, expected):
    assert record_vector({"evidence": [{"reference": reference}]})[1] == expected


def test_record_metadata_states_use_complete_catalogue_sections():
    assert record_vector({"evidence": []}) == "---"
    assert record_vector({"related_records": [{"identifier": "catalogue:example"}],
                          "research_gaps": [{"reason": "pending attribution"}],
                          "evidence": [{"reference": "https://doi.org/10.1000/example"}]}) == "+++"


def test_built_catalogue_keeps_profile_and_component_assets(built, tmp_path):
    root, output = built
    html = (output / "index.html").read_text()
    profile = re.search(r'<script id="content-profile"[^>]*>(.*?)</script>', html)
    assert profile and json.loads(profile.group(1)) == PROFILE
    assert all(name in html for name in ("content-panel", "content-unavailable", "content-legend"))
    assert html.count("data-content-vector=") == len(list((root / "data/cofactors").glob("*.yaml")))
    source = ROOT / "src/cofactormech/claw_facets"
    for name in ("record-facets.js", "record-facets.css"):
        assert (source / name).read_bytes() == (output / "assets" / name).read_bytes()
    altered = tmp_path / "component"
    shutil.copytree(source, altered)
    (altered / "record-facets.js").write_text("different bytes")
    with pytest.raises(ValueError, match="differ from the pinned release"):
        verify(altered)


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("site-source")
    # A clean miniature Git source with the actual unchanged scientific corpus.
    for name in ("data", "history", "src/cofactormech/schema"):
        shutil.copytree(ROOT / name, root / name)
    shutil.copyfile(ROOT / "LICENSE", root / "LICENSE")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=Site test",
                    "-c", "user.email=site-test@example.invalid", "commit", "-qm", "Fixture"],
                   check=True)
    return root, build(root)


def bytes_tree(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file()}


def test_complete_deterministic_catalogue_and_source_downloads(built):
    root, output = built
    first = bytes_tree(output)
    assert check_site(output)["records"] == len(list((root / "data/cofactors").glob("*.yaml")))
    manifest = json.loads((output / "site-manifest.json").read_text())
    assert len(list((output / "records").glob("*/index.html"))) == manifest["record_count"]
    for source in (root / "data/cofactors").glob("*.yaml"):
        assert (output / "sources" / source.name).read_bytes() == source.read_bytes()
        record = json.loads(source.read_text())
        detail = (output / "records" / source.stem / "index.html").read_text()
        assert record["id"] in detail
        for link in record.get("related_records", []):
            assert link["status"] in detail and link["source_version"] in detail
        graphs = record.get("causal_graphs", [])
        assert detail.count('class="causal-diagram"') == len(graphs)
        for graph_num, graph in enumerate(graphs, 1):
            readable = unescape(detail)
            assert graph["organism"] in readable
            for node in graph["nodes"]:
                anchor = f"record-graph-{graph_num}-node-{node['id']}"
                assert f'href="#{anchor}"' in detail and f'id="{anchor}"' in detail
                definition = detail.split(f'<li id="{anchor}">', 1)[1].split("</li>", 1)[0]
                for field, caption in (("chemical_id", "Participant"), ("reference_chemical_id", "Record reference")):
                    if field in node:
                        assert f"{caption} <code>{node[field]}</code>" in definition
                    else:
                        assert f"{caption} <code>" not in definition
            for edge_num, edge in enumerate(graph["edges"], 1):
                assert f'href="#record-graph-{graph_num}-edge-{edge_num}"' in detail
                assert f'id="record-graph-{graph_num}-edge-{edge_num}"' in detail
                assert edge["statement"] in readable
                for item in edge["evidence"]:
                    assert item["reference"] in readable
            for limitation in graph["limitations"]:
                assert limitation in readable
    build(root)
    assert bytes_tree(output) == first


def test_missing_address_has_a_way_back_from_any_depth(built):
    _, output = built
    error = output / "404.html"
    html = error.read_text()
    root = "https://culturebotai.github.io/CofactorMech/"
    assert "<h1>Page not found</h1>" in html
    assert f'href="{root}index.html">Browse the cofactor catalogue</a>' in html
    assert f'href="{root}assets/site.css"' in html
    assert f'href="{root}tree.html"' in html


def test_tree_covers_each_native_record_and_its_categories(built):
    root, output = built
    tree = (output / "tree.html").read_text()
    payload = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', tree, re.S)
    assert payload and 'href="tree.html"' in (output / "index.html").read_text()
    expected = {}
    for source in (root / "data/cofactors").glob("*.yaml"):
        record = json.loads(source.read_text())
        expected[record["id"]] = (
            record["name"], "Cofactors",
            Counter(c.replace("_", " ").capitalize() for c in record["categories"]),
            f"records/{source.stem}/index.html",
        )
    rows = json.loads(payload[1])
    assert len(rows) == len(expected)
    assert {row["id"] for row in rows} == expected.keys()
    for row in rows:
        actual = (row["label"], row["group"], Counter(row["categories"]), row["url"])
        assert actual == expected[row["id"]]
        assert (output / row["url"]).is_file()


def test_nested_tree_uses_the_base_prefix_for_assets_catalogue_and_records():
    record = {"id": "CofactorMech:example", "name": "Example", "slug": "example",
              "categories": ["COENZYME"]}
    html = render_environment().get_template("tree.html").render(
        project="CofactorMech", prefix="../", records=[record], count=1)
    for asset in ("mech-tree.css", "mech-tree.js", "portable-adapter.js", "mech-tree-LICENSE.txt"):
        assert f'"../assets/{asset}"' in html
    assert '<noscript><p><a href="../index.html">' in html
    payload = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', html, re.S)
    assert json.loads(payload[1])[0]["url"] == "../records/example/index.html"


@pytest.mark.parametrize("filename", ["tree.html", "404.html"])
def test_site_checker_requires_named_pages_even_with_the_right_page_count(built, tmp_path, filename):
    _, output = built
    site = shutil.copytree(output, tmp_path / "site")
    (site / filename).rename(site / "other.html")
    with pytest.raises(ValueError, match="complete, nonempty catalogue"):
        check_site(site)


@pytest.mark.parametrize("fault", [
    "missing data", "not a list", "missing row", "duplicate id", "unknown id",
    "wrong page", "missing page", "lost category", "repeated category",
])
def test_site_checker_rejects_bad_tree_records_even_with_a_matching_hash(built, tmp_path, fault):
    _, output = built
    site = shutil.copytree(output, tmp_path / "site")
    tree = site / "tree.html"
    html = tree.read_text()
    payload = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', html, re.S)
    rows = json.loads(payload[1])
    row = next(r for r in rows if len(r["categories"]) > 1)
    other = next(r for r in rows if r is not row)
    if fault == "not a list":
        rows = row
    elif fault == "missing row":
        rows.remove(row)
    elif fault != "missing data":
        categories = row["categories"]
        row.update({
            "duplicate id": {"id": other["id"]},
            "unknown id": {"id": "CofactorMech:unknown"},
            "wrong page": {"url": other["url"]},
            "missing page": {"url": "missing.html"},
            "lost category": {"categories": categories[1:]},
            "repeated category": {"categories": categories + categories[:1]},
        }[fault])
    updated = "" if fault == "missing data" else json.dumps(rows)
    tree.write_text(html.replace(payload[1], updated))
    manifest = site / "site-manifest.json"
    data = json.loads(manifest.read_text())
    data["files_sha256"]["tree.html"] = hashlib.sha256(tree.read_bytes()).hexdigest()
    manifest.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="tree records"):
        check_site(site)


def test_dirty_corpus_cannot_claim_committed_source(built):
    root, _ = built
    source = next((root / "data/cofactors").glob("*.yaml"))
    raw = source.read_bytes()
    try:
        source.write_bytes(raw + b"\n")
        with pytest.raises(ValueError, match="commit source changes"):
            build(root)
    finally:
        source.write_bytes(raw)


def test_changed_artifact_and_broken_link_fail_check(built):
    _, output = built
    index = output / "index.html"
    raw = index.read_bytes()
    try:
        index.write_bytes(raw + b'<a href="records/missing/index.html">Missing</a>')
        with pytest.raises(ValueError, match="missing or escaped"):
            check_site(output)
        index.write_bytes(raw + b"\n")
        with pytest.raises(ValueError, match="artifact changed"):
            check_site(output)
    finally:
        index.write_bytes(raw)


def test_unowned_output_is_preserved(built):
    root, output = built
    marker = output / ".site-generated"
    raw = marker.read_bytes()
    try:
        marker.unlink()
        with pytest.raises(ValueError, match="unowned"):
            build(root)
        assert (output / "index.html").is_file()
    finally:
        marker.write_bytes(raw)


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,hi", "//evil.test",
                                 "https://user:password@example.org", "https://x.test/\nfoo"])
def test_unsafe_reference_never_becomes_link(url):
    assert safe_url(url) is None
    template = render_environment().get_template("evidence.html")
    content = template.module.evidence([dict(title='<img src=x onerror="x">', claim="<script>x</script>",
                                            reference=url, locator="a&b", source_license="CC0")])
    assert "<script>" not in content and "<img" not in content and "href=" not in content
    assert "&lt;script&gt;" in content


def test_evidence_licence_label_requires_a_recorded_licence():
    citation = dict(title="Example", reference="https://example.org/study",
                    locator="Figure 2", claim="Reported observation.")
    evidence = render_environment().get_template("evidence.html").module.evidence
    assert "<span>Figure 2</span></p>" in evidence([citation])
    assert "<span>Figure 2</span> · Source licence: CC0</p>" in evidence(
        [dict(citation, source_license="CC0")])


@pytest.mark.parametrize(("head", "valid"), [
    ("", False), ("<title> \n </title>", False),
    ("<template><title>Template title</title></template>", False), ("<title>Example</title>", True),
])
def test_site_checker_requires_a_document_title_beside_the_diagram_title(tmp_path, head, valid):
    page = '<html lang="en"><head>{}</head><body><main><h1>Example</h1>{}</main></body></html>'
    index = tmp_path / "index.html"
    index.write_text(page.format("<title>Catalogue</title>", ""))
    error = tmp_path / "404.html"
    error.write_text(page.format("<title>Page not found</title>", ""))
    tree = tmp_path / "tree.html"
    row = {"id": "CofactorMech:example", "label": "Example", "group": "Cofactors",
           "categories": ["Coenzyme"], "url": "records/example/index.html"}
    payload = f'<script id="tree-records" type="application/json">{json.dumps([row])}</script>'
    tree.write_text(page.format("<title>Cofactor tree</title>", payload))
    record = tmp_path / row["url"]
    record.parent.mkdir(parents=True)
    record.write_text(page.format(head, "<svg><title>Diagram</title></svg>"))
    source = tmp_path / "sources/example.yaml"
    source.parent.mkdir()
    source.write_text(json.dumps({"id": row["id"], "name": "Example", "categories": ["COENZYME"]}))
    manifest = {"record_count": 1, "files_sha256": {
        path.relative_to(tmp_path).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (record, index, tree, error, source)}}
    (tmp_path / "site-manifest.json").write_text(json.dumps(manifest))
    if valid:
        assert check_site(tmp_path)["pages"] == 4
        tree.write_text(tree.read_text() + "\n")
        with pytest.raises(ValueError, match=r"build artifact changed: tree\.html"):
            check_site(tmp_path)
    else:
        with pytest.raises(ValueError, match="incomplete page landmarks"):
            check_site(tmp_path)


def test_link_and_manifest_binding(built):
    _, output = built
    manifest = json.loads((output / "site-manifest.json").read_text())
    for relative, checksum in manifest["files_sha256"].items():
        assert hashlib.sha256((output / relative).read_bytes()).hexdigest() == checksum
    assert 'href="https://culturebotai.github.io/mechs/"' in (output / "index.html").read_text()


def test_pages_pr_jobs_have_no_deployment_authority():
    workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yaml").read_text())
    assert workflow["permissions"] == {"contents": "read"}
    build_job = workflow["jobs"]["build-site"]
    assert "permissions" not in build_job
    assert all("configure-pages" not in step.get("uses", "") for step in build_job["steps"])
    deploy = workflow["jobs"]["deploy"]
    assert deploy["needs"] == "build-site"
    assert deploy["permissions"] == {"pages": "write", "id-token": "write"}
    assert deploy["environment"]["name"] == "github-pages"
    # Both publication-capable paths use exactly the same explicit gate.
    package = next(s for s in build_job["steps"] if "upload-pages-artifact" in s.get("uses", ""))
    assert package["if"] == deploy["if"]
    for condition in (package["if"], deploy["if"]):
        assert "vars.PAGES_DEPLOYMENT_ENABLED == 'true'" in condition
        assert "github.ref == 'refs/heads/main'" in condition
        assert "github.event_name == 'push'" in condition
        assert "github.event_name == 'workflow_dispatch' && inputs.deploy" in condition


def test_deleted_record_cannot_claim_full_committed_corpus(built):
    root, output = built
    source = next((root / "data/cofactors").glob("*.yaml"))
    record = json.loads(source.read_text())
    removed = [source] + [root / event["history_file"] for event in record["curation_history"]]
    originals = {path: path.read_bytes() for path in removed}
    prior = bytes_tree(output)
    try:
        for path in removed:
            path.unlink()
        with pytest.raises(ValueError, match="source inventory"):
            build(root)
        assert bytes_tree(output) == prior
    finally:
        for path, raw in originals.items():
            path.write_bytes(raw)


def test_review_artifact_includes_only_the_complete_generated_site():
    workflow = yaml.safe_load((ROOT / ".github/workflows/pages.yaml").read_text())
    upload = next(step for step in workflow["jobs"]["build-site"]["steps"]
                  if step.get("uses", "").startswith("actions/upload-artifact@"))
    assert upload["with"]["path"] == "build/site"
    assert upload["with"]["include-hidden-files"] is True
    assert upload["with"]["if-no-files-found"] == "error"


def test_local_icon_is_linked_from_catalogue_and_nested_records(built):
    _, output = built
    assert 'href="assets/icon.svg"' in (output / "index.html").read_text()
    for path in (output / "records").glob("*/index.html"):
        assert 'href="../../assets/icon.svg"' in path.read_text()
    assert (output / "assets/icon.svg").is_file()


def test_catalogue_and_records_explain_links_without_project_jargon(built):
    _, output = built
    home = (output / "index.html").read_text()
    assert "links to other Mech projects" in home
    assert "cross-corpus" not in home
    assert "File list and checksums" in home
    detail = next((output / "records").glob("*/index.html")).read_text()
    assert ">Links to other records</h2>" in detail
    assert ">Record history</h2>" in detail


def test_record_link_names_distinguish_sources_in_a_screen_reader(built):
    _, output = built
    for page in (output / "records").glob("*/index.html"):
        targets = {}
        for attrs, text in re.findall(
            r'<a ([^>]+)>(Source reference|Linked source record|History source)</a>', page.read_text()
        ):
            name = re.search(r'aria-label="([^"]+)"', attrs)
            assert name and name[1].startswith(text + " "), (page, text)
            href = re.search(r'href="([^"]+)"', attrs)[1]
            assert targets.setdefault(name[1], href) == href, (page, name[1])
        assert targets
