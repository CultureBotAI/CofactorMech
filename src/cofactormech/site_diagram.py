"""Lay out recorded nodes and directed edges for the static record diagram."""
from collections import defaultdict
from textwrap import wrap
from unicodedata import east_asian_width


def diagram_layout(graph):
    """Allocate an independent port for each endpoint, including cycle and parallel edges."""
    nodes = graph["nodes"]
    labels = {node["id"]: node["label"] for node in nodes}
    incident = defaultdict(list)
    edges = []
    for position, edge in enumerate(graph["edges"], 1):
        source, target = edge["subject"], edge["object"]
        relation = edge["relation"].replace("_", " ").capitalize()
        edges.append(dict(source=source, target=target, relation=relation, position=position,
                          source_label=labels[source], target_label=labels[target]))
        incident[source].append((position, "source"))
        incident[target].append((position, "target"))

    # The record ordering is stable even when the schema permits cycles.
    boxes, ports = [], {}
    y = 8
    for node in nodes:
        label = node["label"] or node["id"]
        # Wide and ambiguous-width glyphs can occupy two monospace columns.
        line_limit = 11 if any(east_asian_width(char) in {"W", "F", "A"} for char in label) else 22
        lines = wrap(label, width=line_limit) or [label]
        height = max(16 + 18 * len(lines), 16 + 24 * len(incident[node["id"]]))
        boxes.append(dict(id=node["id"], label=node["label"], y=y, height=height, lines=lines))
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
