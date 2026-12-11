"""Verify record diagrams against all local source records and probe a representative in Chrome.

Inputs are the project source and generated site; --output receives aggregate verification
counts and two screenshots. Tracks the record-diagram Pages PR, 2026-12-10.
"""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree

import yaml
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--executable", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    counts = dict(records=0, records_with_graphs=0, graphs=0, nodes=0, edges=0)
    example = None
    for source in sorted((ROOT / "data/cofactors").glob("*.yaml")):
        record = yaml.safe_load(source.read_text())
        graphs = record.get("causal_graphs", [])
        page = ROOT / "build/site/records" / source.stem / "index.html"
        html = page.read_text()
        diagrams = re.findall(r'<figure class="causal-diagram">.*?</figure>', html, re.S)
        assert len(diagrams) == len(graphs), source
        counts["records"] += 1
        counts["records_with_graphs"] += bool(graphs)
        for graph, fragment in zip(graphs, diagrams, strict=True):
            svg = ElementTree.fromstring(fragment).find("{*}div/{*}svg")
            nodes = svg.findall("{*}a[@class='causal-box']")
            edges = svg.findall("{*}a[@class='causal-arrow']")
            assert len(nodes) == len(graph["nodes"]) and len(edges) == len(graph["edges"]), source
            for link, native in zip(nodes, graph["nodes"], strict=True):
                assert link.get("aria-label") == native["label"] + ". Read node definition."
            for link, native in zip(edges, graph["edges"], strict=True):
                path = link.find("{*}path")
                assert (path.get("data-source"), path.get("data-target")) == (native["subject"], native["object"])
                assert path.get("marker-end") == "url(#" + svg.find("{*}defs/{*}marker").get("id") + ")"
                assert link.find("{*}text").text == native["relation"].replace("_", " ").capitalize()
            for link in nodes + edges:
                anchor = link.get("href").removeprefix("#")
                assert html.count('id="' + anchor + '"') == 1, (page, anchor)
            counts["graphs"] += 1
            counts["nodes"] += len(nodes)
            counts["edges"] += len(edges)
            if example is None or len(graphs) > example[0]:
                example = len(graphs), page
    assert example
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.executable)
        for width in (1280, 390):
            context = browser.new_context(viewport={"width": width, "height": 850}, java_script_enabled=False)
            page = context.new_page()
            page.goto(example[1].as_uri())
            figure = page.locator(".causal-diagram").first
            figure.scroll_into_view_if_needed()
            bounds = figure.locator(".causal-scroll").bounding_box()
            assert bounds["x"] >= 0 and bounds["x"] + bounds["width"] <= width + 1
            assert figure.locator(".causal-box").evaluate_all("""nodes => nodes.every(node => {
                const box = node.querySelector('rect').getBBox()
                return [...node.querySelectorAll('text')].every(text => {
                    const b = text.getBBox()
                    return b.x >= box.x && b.x + b.width <= box.x + box.width
                })
            })""")
            figure.screenshot(path=args.output / f"diagram-{width}.png")
            for links in (".causal-arrow", ".causal-box"):
                link = figure.locator(links).first
                target = link.get_attribute("href")
                link.focus()
                page.keyboard.press("Enter")
                assert page.url.endswith(target) and page.locator(target).count() == 1
            context.close()
        browser.close()
    counts.update(representative=str(example[1].relative_to(ROOT)), widths=[1280, 390], javascript=False)
    (args.output / "verification.json").write_text(json.dumps(counts, indent=2) + "\n")
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
