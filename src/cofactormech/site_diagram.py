"""Lay out recorded nodes and directed edges for the static record diagram."""
from collections import defaultdict
from itertools import groupby
from unicodedata import east_asian_width

import regex

EMOJI = regex.compile(r"[\p{Regional_Indicator}\p{Extended_Pictographic}\u20e3]")


def label_lines(label):
    """Wrap words in 22 monospace columns without splitting a Unicode grapheme."""
    lines, line, width = [], "", 0
    for whitespace, word in groupby(regex.findall(r"\X", label), key=str.isspace):
        if whitespace:
            continue
        clusters = list(word)
        widths = [2 if EMOJI.search(cluster) or any(east_asian_width(c) in {"W", "F", "A"} for c in cluster)
                  else 1 for cluster in clusters]
        if line and width + 1 + sum(widths) > 22:
            lines.append((line, width))
            line, width = "", 0
        if line:
            line += " "
            width += 1
        for cluster, columns in zip(clusters, widths, strict=True):
            if width + columns > 22:
                lines.append((line, width))
                line, width = "", 0
            line += cluster
            width += columns
    return [*lines, (line, width)]


def diagram_layout(graph):
    """Allocate an independent port for each endpoint, including cycle and parallel edges."""
    nodes = graph["nodes"]
    labels = {node["id"]: node["label"] for node in nodes}
    incident = defaultdict(list)
    edges = []
    for position, edge in enumerate(graph["edges"], 1):
        source, target = edge["subject"], edge["object"]
        relation = edge["relation"].replace("_", " ").capitalize()
        if edge["evidence_type"] == "AUTHOR_INTERPRETATION":
            relation += " (author interpretation)"
        edges.append(dict(source=source, target=target, relation=relation, position=position,
                          source_label=labels[source], target_label=labels[target]))
        incident[source].append((position, "source"))
        incident[target].append((position, "target"))

    # The record ordering is stable even when the schema permits cycles.
    boxes, ports = [], {}
    y = 8
    for node in nodes:
        label = node["label"] or node["id"]
        rows = label_lines(label)
        lines = [line for line, _ in rows]
        height = max(16 + 18 * len(lines), 16 + 24 * len(incident[node["id"]]))
        boxes.append(dict(id=node["id"], label=node["label"], y=y, height=height, lines=lines,
                          line_widths=[columns * 8 for _, columns in rows]))
        for port, endpoint in enumerate(incident[node["id"]]):
            ports[endpoint] = y + 17 + 24 * port
        y += height + 14

    # Put labels left of the routing lanes. Only disjoint paths reuse a lane.
    label_width = 8 * max((len(edge["relation"]) for edge in edges), default=0)
    first_lane = 220 + label_width
    for edge in edges:
        edge["start"] = ports[edge["position"], "source"]
        edge["end"] = ports[edge["position"], "target"]
    lanes = []
    for edge in sorted(edges, key=lambda item: max(item["start"], item["end"])):
        low, high = sorted((edge["start"], edge["end"]))
        # Enclosing routes run outside the routes they contain. A lane's last
        # interval tells us whether it is free or holds a nested route.
        first = max((i + 1 for i, (start, _) in enumerate(lanes) if start >= low), default=0)
        lane = next((i for i in range(first, len(lanes)) if lanes[i][1] < low), len(lanes))
        if lane == len(lanes):
            lanes.append((low, high))
        else:
            lanes[lane] = (low, high)
        edge["bend"] = first_lane + 18 * lane
    return dict(nodes=boxes, edges=edges, width=first_lane + 18 * len(lanes), height=y)
