"""Verify record diagrams against all local source records and probe a representative in Chrome.

Inputs are the project source and generated site; --output receives aggregate verification
counts and a screenshot per viewport and representative diagram. Tracks the record-diagram Pages PR, 2026-12-10.
"""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree

import yaml

from cofactormech.site import PageParser, render_environment

ROOT = Path(__file__).resolve().parents[2]


def verify_target(link, anchor, ids):
    assert link.get("href") == "#" + anchor, (link.get("href"), anchor)
    assert anchor in ids, anchor


def verify_node_name(link, label):
    # XML attribute normalization converts literal tabs and line endings to spaces.
    normalized = re.sub(r"\r\n|[\t\n\r]", " ", label)
    assert link.get("aria-label") == normalized + ". Read node definition."


def verify_label_bounds(figure):
    assert figure.locator(".causal-box").evaluate_all("""nodes => nodes.length && nodes.every(node => {
        const box = node.querySelector('rect').getBBox()
        return [...node.querySelectorAll('text')].every(text => {
            const b = text.getBBox()
            return b.x >= box.x && b.x + b.width <= box.x + box.width
                   && b.y >= box.y && b.y + b.height <= box.y + box.height
        })
    })""")
    assert figure.locator(".causal-arrow").evaluate_all("""links => {
        const paths = links.map(link => link.querySelector('path'))
        const firstBend = Math.min(...paths.map(path => Number(path.getAttribute('d').match(/H([0-9]+)/)[1])))
        return links.every((link, i) => {
            const box = link.querySelector('text').getBBox()
            const start = paths[i].getPointAtLength(0)
            const stroke = parseFloat(getComputedStyle(paths[i]).strokeWidth)
            return box.x + box.width < firstBend - stroke / 2 && box.y + box.height <= start.y - stroke / 2
        })
    }""")


def main():
    if not __debug__:
        raise SystemExit("Diagram verification requires Python without -O or PYTHONOPTIMIZE.")
    from playwright.sync_api import sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--executable", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    counts = dict(records=0, records_with_graphs=0, graphs=0, nodes=0, edges=0, interpreted_edges=0)
    example = None
    interpreted_example = None
    for source in sorted((ROOT / "data/cofactors").glob("*.yaml")):
        record = yaml.safe_load(source.read_text())
        graphs = record.get("causal_graphs", [])
        page = ROOT / "build/site/records" / source.stem / "index.html"
        html = page.read_text()
        parsed = PageParser()
        parsed.feed(html)
        diagrams = re.findall(r'<figure class="causal-diagram">.*?</figure>', html, re.S)
        assert len(diagrams) == len(graphs), source
        counts["records"] += 1
        counts["records_with_graphs"] += bool(graphs)
        for graph_number, (graph, fragment) in enumerate(zip(graphs, diagrams, strict=True), 1):
            prefix = f"record-graph-{graph_number}"
            svg = ElementTree.fromstring(fragment).find("{*}div/{*}svg")
            assert svg.get("aria-labelledby") == prefix + "-title"
            assert svg.get("aria-describedby") == prefix + "-desc"
            assert {prefix + ending for ending in ("-title", "-desc", "-arrow")} <= parsed.ids
            nodes = svg.findall("{*}a[@class='causal-box']")
            edges = svg.findall("{*}a[@class='causal-arrow']")
            assert len(nodes) == len(graph["nodes"]) and len(edges) == len(graph["edges"]), source
            for link, native in zip(nodes, graph["nodes"], strict=True):
                verify_node_name(link, native["label"])
                verify_target(link, f"{prefix}-node-{native['id']}", parsed.ids)
            for position, (link, native) in enumerate(zip(edges, graph["edges"], strict=True), 1):
                verify_target(link, f"{prefix}-edge-{position}", parsed.ids)
                path = link.find("{*}path")
                assert (path.get("data-source"), path.get("data-target")) == (native["subject"], native["object"])
                assert path.get("marker-end") == f"url(#{prefix}-arrow)"
                relation = native["relation"].replace("_", " ").capitalize()
                if native["evidence_type"] == "AUTHOR_INTERPRETATION":
                    relation += " (author interpretation)"
                    counts["interpreted_edges"] += 1
                    if interpreted_example is None:
                        labels = {node["id"]: node["label"] for node in graph["nodes"]}
                        name = f"{labels[native['subject']]} — {relation} → {labels[native['object']]}. Read edge details."
                        interpreted_example = page, graph_number, position, name, relation
                assert link.find("{*}text").text == relation
            counts["graphs"] += 1
            counts["nodes"] += len(nodes)
            counts["edges"] += len(edges)
        if graphs and (example is None or len(graphs) > example[0]):
            example = len(graphs), page, [graph["nodes"][0]["id"] for graph in graphs]
    assert example
    wide_label_graph = {"title": "Wide labels", "nodes": [{"id": "a", "label": "Ａ" * 22},
                                                           {"id": "b", "label": "Ａ123456789e\u0301 👩‍🔬"},
                                                           {"id": "c", "label": "🇨🇦" * 22}],
                        "edges": [{"subject": "a", "object": "b", "relation": "CONVERTED_TO",
                                   "evidence_type": "DIRECT_EXPERIMENT"}]}
    synthetic = render_environment().get_template("causal_diagram.html").render(graph=wide_label_graph, prefix="wide")
    source, target, _ = wide_label_graph["nodes"]
    edge_name = f"{source['label']} — Converted to → {target['label']}. Read edge details."
    styles = (ROOT / "src/cofactormech/site_assets/site.css").read_text()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.executable)
        for width in (1280, 390):
            context = browser.new_context(viewport={"width": width, "height": 850}, java_script_enabled=False)
            page = context.new_page()
            page.set_content(f"<!doctype html><style>{styles}</style>{synthetic}")
            verify_label_bounds(page.locator(".causal-diagram"))
            assert page.get_by_role("link", name=edge_name, exact=True).count() == 1
            if interpreted_example:
                record_page, graph_number, edge_number, name, relation = interpreted_example
                page.goto(record_page.as_uri())
                figure = page.locator(".causal-diagram").nth(graph_number - 1)
                arrow = figure.get_by_role("link", name=name, exact=True)
                assert arrow.get_attribute("href") == f"#record-graph-{graph_number}-edge-{edge_number}"
                assert arrow.locator("text").text_content() == relation
                verify_label_bounds(figure)
            page.goto(example[1].as_uri())
            assert page.evaluate("document.documentElement.scrollWidth") <= width
            figures = page.locator(".causal-diagram")
            assert figures.count() == len(example[2])
            for i, first_node in enumerate(example[2], 1):
                figure = figures.nth(i - 1)
                region = figure.locator(".causal-scroll")
                figure.scroll_into_view_if_needed()
                bounds = region.bounding_box()
                assert bounds["x"] >= 0 and bounds["x"] + bounds["width"] <= width + 1
                verify_label_bounds(figure)
                for previous, target in ((region, f"#record-graph-{i}-node-{first_node}"),
                                         (figure.locator(".causal-box").last, f"#record-graph-{i}-edge-1")):
                    previous.focus()
                    page.keyboard.press("Tab")
                    assert page.evaluate("document.activeElement.getAttribute('href')") == target
                    verify_label_bounds(figure)
                    page.keyboard.press("Enter")
                    assert page.url.endswith(target) and page.locator(target).count() == 1
                suffix = "" if i == 1 else f"-{i}"
                figure.screenshot(path=args.output / f"diagram-{width}{suffix}.png")
            context.close()
        browser.close()
    counts.update(representative=str(example[1].relative_to(ROOT)), widths=[1280, 390], javascript=False)
    if interpreted_example:
        page_path, graph_number, edge_number, _, _ = interpreted_example
        counts["interpreted_example"] = f"{page_path.relative_to(ROOT)}#record-graph-{graph_number}-edge-{edge_number}"
    (args.output / "verification.json").write_text(json.dumps(counts, indent=2) + "\n")
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
