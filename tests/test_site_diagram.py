"""Check the rendered graph, its directed paths and links using neutral examples."""
from xml.etree import ElementTree

from cofactormech.site import render_environment


def test_graph_links_and_direction():
    nodes = [{"id": key, "label": label} for key, label in
             (("later", "Final <state>"), ("first", "Initial state"), ("other", "Other state"))]
    edges = [{"subject": a, "object": "later", "relation": relation} for a, relation in
             (("first", "ENABLES"), ("other", "INHIBITS"), ("first", "INHIBITS"))]
    graph = {"id": "example", "title": "Example graph", "nodes": nodes, "edges": edges}
    markup = render_environment().get_template("causal_diagram.html").render(graph=graph, prefix="sample")
    svg = ElementTree.fromstring(markup).find("{*}div/{*}svg")
    assert svg is not None and svg.get("aria-labelledby") == "sample-title sample-desc"
    assert "&lt;state&gt;" in markup
    boxes = {node.get("href"): node.find("{*}rect") for node in svg.findall("{*}a[@class='causal-box']")}
    links = svg.findall("{*}a[@class='causal-arrow']")
    assert len(boxes) == len(nodes) and len(links) == len(edges)
    paths = []
    for position, (link, edge) in enumerate(zip(links, edges, strict=True), 1):
        assert link.get("href") == f"#sample-edge-{position}"
        source, target = edge["subject"], edge["object"]
        path = link.find("{*}path")
        assert (path.get("data-source"), path.get("data-target")) == (source, target)
        assert path.get("marker-end") == "url(#sample-arrow)"
        assert link.find("{*}text").text == edge["relation"].capitalize()
        coordinates = path.get("d").replace("M", "").replace("H", "").replace("V", "").split()
        for endpoint, coordinate in ((source, coordinates[1]), (target, coordinates[3])):
            rect = boxes[f"#sample-node-{endpoint}"]
            assert int(rect.get("y")) < int(coordinate) < int(rect.get("y")) + int(rect.get("height"))
        paths.append(path.get("d"))
    assert len(set(paths)) == len(paths)
