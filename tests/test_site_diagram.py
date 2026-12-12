"""Check the rendered graph, its directed paths and links using neutral examples."""
import runpy
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

import pytest

from cofactormech.site import render_environment
from cofactormech.site_diagram import diagram_layout


def test_graph_links_and_direction():
    nodes = [{"id": key, "label": label} for key, label in
             (("later", "Final <state>"), ("first", "Initial state"), ("other", "Other state"))]
    edges = [{"subject": a, "object": b, "relation": relation, "evidence_type": "DIRECT_EXPERIMENT"} for a, b, relation in
             (("first", "later", "CONVERTED_TO"), ("other", "later", "INHIBITS"),
              ("first", "later", "INHIBITS"), ("later", "first", "CONVERTED_TO"))]
    graph = {"id": "example", "title": "Example graph", "nodes": nodes, "edges": edges}
    markup = render_environment().get_template("causal_diagram.html").render(graph=graph, prefix="sample")
    svg = ElementTree.fromstring(markup).find("{*}div/{*}svg")
    assert svg is not None and svg.get("aria-labelledby") == "sample-title"
    assert svg.get("aria-describedby") == "sample-desc"
    assert graph["title"] in ElementTree.fromstring(markup).find("div").get("aria-label")
    assert "&lt;state&gt;" in markup
    boxes = {node.get("href"): node.find("{*}rect") for node in svg.findall("{*}a[@class='causal-box']")}
    links = svg.findall("{*}a[@class='causal-arrow']")
    assert len(boxes) == len(nodes) and len(links) == len(edges)
    assert [link.get("class") for link in svg.findall("{*}a")] == ["causal-box"] * len(nodes) + ["causal-arrow"] * len(edges)
    marker = svg.find("{*}defs/{*}marker")
    assert (marker.get("markerUnits"), marker.get("orient"), marker.get("refX"), marker.get("refY")) == ("userSpaceOnUse", "auto", "8", "4")
    paths = []
    for position, (link, edge) in enumerate(zip(links, edges, strict=True), 1):
        assert link.get("href") == f"#sample-edge-{position}"
        assert link.get("aria-labelledby") == link.find("{*}title").get("id") == f"sample-edge-title-{position}"
        source, target = edge["subject"], edge["object"]
        path = link.find("{*}path")
        assert (path.get("data-source"), path.get("data-target")) == (source, target)
        assert path.get("marker-end") == "url(#sample-arrow)"
        assert link.find("{*}text").text == edge["relation"].replace("_", " ").capitalize()
        coordinates = path.get("d").replace("M", "").replace("H", "").replace("V", "").split()
        for endpoint, coordinate in ((source, coordinates[1]), (target, coordinates[3])):
            rect = boxes[f"#sample-node-{endpoint}"]
            assert int(rect.get("y")) < int(coordinate) < int(rect.get("y")) + int(rect.get("height"))
        source_box, target_box = boxes[f"#sample-node-{source}"], boxes[f"#sample-node-{target}"]
        assert int(coordinates[0]) == int(source_box.get("x")) + int(source_box.get("width"))
        assert int(coordinates[4]) == int(target_box.get("x")) + int(target_box.get("width"))
        assert int(coordinates[2]) > int(coordinates[4])
        paths.append(path.get("d"))
    assert len(set(paths)) == len(paths)


def test_wide_label_and_nested_relationship_routes():
    nodes = [{"id": key, "label": "Ａ" * 22 if key == "a" else key} for key in "abcd"]
    edges = [{"subject": a, "object": b, "relation": "ENABLES", "evidence_type": "DIRECT_EXPERIMENT"}
             for a, b in (("a", "d"), ("b", "c"), ("a", "b"))]
    layout = diagram_layout({"nodes": nodes, "edges": edges})
    lines = layout["nodes"][0]["lines"]
    assert "".join(lines) == nodes[0]["label"]
    assert all(len(line) <= 11 for line in lines)
    outer, inner, _ = layout["edges"]
    assert outer["bend"] > inner["bend"]


def test_interpreted_edges_qualify_visible_and_accessible_relations():
    graph = {
        "title": "Example", "nodes": [{"id": key, "label": key} for key in "abc"],
        "edges": [
            {"subject": "a", "object": "b", "relation": "ENABLES", "evidence_type": "DIRECT_EXPERIMENT"},
            {"subject": "b", "object": "c", "relation": "ENABLES", "evidence_type": "AUTHOR_INTERPRETATION"},
        ],
    }
    markup = render_environment().get_template("causal_diagram.html").render(graph=graph, prefix="sample")
    arrows = ElementTree.fromstring(markup).findall("{*}div/{*}svg/{*}a[@class='causal-arrow']")
    expected = [("a", "Enables", "b"), ("b", "Enables (author interpretation)", "c")]
    for arrow, (subject, relation, target) in zip(arrows, expected, strict=True):
        assert arrow.find("{*}text").text == relation
        title = arrow.find("{*}title")
        assert arrow.get("aria-labelledby") == title.get("id")
        assert title.text == f"{subject} — {relation} → {target}. Read edge details."
    interpreted_width = diagram_layout(graph)["width"]
    graph["edges"][1]["evidence_type"] = "DIRECT_EXPERIMENT"
    assert interpreted_width > diagram_layout(graph)["width"]


def test_verifier_rejects_swapped_existing_fragments_and_optimized_python(tmp_path):
    verifier = Path(__file__).resolve().parents[1] / "scripts/adhoc/verify_record_diagrams.py"
    verify_target = runpy.run_path(str(verifier))["verify_target"]
    ids = {"graph-node-a", "graph-node-b"}
    link = ElementTree.fromstring('<a href="#graph-node-a"/>')
    verify_target(link, "graph-node-a", ids)
    with pytest.raises(AssertionError):
        verify_target(link, "graph-node-b", ids)
    output = tmp_path / "receipt"
    result = subprocess.run([sys.executable, "-O", str(verifier), "--output", str(output)], capture_output=True, text=True)
    assert result.returncode and "without -O" in result.stderr and not output.exists()


@pytest.mark.parametrize("cluster", ["e\u0301", "👩‍🔬"])
@pytest.mark.parametrize("prefix", ["Ａ123456789", "Ａ" * 10 + "1"])
def test_graphemes_survive_wrapping(cluster, prefix):
    label = prefix + cluster + "XYZ"
    lines = diagram_layout({"nodes": [{"id": "a", "label": label}], "edges": []})["nodes"][0]["lines"]
    assert "".join(lines) == label
    assert any(cluster in line for line in lines)


def test_region_names_distinguish_repeated_graph_titles():
    graph = {"title": "Repeated title", "nodes": [{"id": key, "label": key} for key in "ab"],
             "edges": [{"subject": "a", "object": "b", "relation": "ENABLES", "evidence_type": "DIRECT_EXPERIMENT"}]}
    template = render_environment().get_template("causal_diagram.html")
    regions = [ElementTree.fromstring(template.render(graph=graph, prefix=f"g{i}", diagram_number=i)).find("div")
               for i in (1, 2)]
    assert len({region.get("aria-label") for region in regions}) == 2
    assert "2 nodes and 1 directed relationship." in regions[0].find("{*}svg/{*}desc").text


def test_flags_marked_spaces_and_xml_newlines():
    labels = {"flags": "🇨🇦" * 22, "space": "A" * 22 + " \u0301B", "newline": "First\nstage\tA\r\nB"}
    graph = {"title": "Labels", "nodes": [{"id": key, "label": label} for key, label in labels.items()], "edges": []}
    flags, space, _ = diagram_layout(graph)["nodes"]
    assert flags["lines"] == ["🇨🇦" * 11] * 2
    assert space["lines"] == ["A" * 22, " \u0301B"]
    markup = render_environment().get_template("causal_diagram.html").render(graph=graph, prefix="sample")
    flag_text = ElementTree.fromstring(markup).findall("{*}div/{*}svg/{*}a[@href='#sample-node-flags']/{*}text")
    assert [(element.get("textLength"), element.get("lengthAdjust")) for element in flag_text] == [("176", "spacingAndGlyphs")] * 2
    node = ElementTree.fromstring(markup).find("{*}div/{*}svg/{*}a[@href='#sample-node-newline']")
    verifier = Path(__file__).resolve().parents[1] / "scripts/adhoc/verify_record_diagrams.py"
    runpy.run_path(str(verifier))["verify_node_name"](node, labels["newline"])
