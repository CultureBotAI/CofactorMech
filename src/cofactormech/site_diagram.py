"""Lay out recorded nodes and directed edges for the static record diagram."""
from collections import defaultdict
from textwrap import wrap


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
        lines = wrap(node["label"], width=22) or [node["id"]]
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
    for edge in sorted(edges, key=lambda item: min(item["start"], item["end"])):
        low, high = sorted((edge["start"], edge["end"]))
        lane = next((i for i, previous in enumerate(lanes) if previous < low), len(lanes))
        if lane == len(lanes):
            lanes.append(high)
        else:
            lanes[lane] = high
        edge["bend"] = first_lane + 18 * lane
    return dict(nodes=boxes, edges=edges, width=first_lane + 18 * len(lanes), height=y)
