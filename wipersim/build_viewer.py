"""Assemble viewer/index.html from viewer/template.html and results/designs/*.json."""
from __future__ import annotations

import glob
import json
import os

from .windshield import Windshield

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def count_links(spec):
    """Moving links and revolute joints of the mechanism (for the readout)."""
    pts = spec["points"]
    return spec.get("meta", {}).get("links"), spec.get("meta", {}).get("joints")


def zone_outlines(ws):
    """Outlines of the legal vision areas A, B, C on the flattened glass, for the viewer overlay."""
    import numpy as np
    from shapely.geometry import box
    from shapely.ops import unary_union
    from .evaluate import Evaluator, EvalConfig
    ev = Evaluator(ws, h=4.0, cfg=EvalConfig(n_steps=8))
    g = ev.grid
    out = {}
    for k, mask in ev._zones.items():
        cells = []
        for j in range(g.nv):
            row = mask[j]
            i = 0
            while i < g.nu:
                if row[i]:
                    i0 = i
                    while i < g.nu and row[i]:
                        i += 1
                    cells.append(box(g.u0 + i0 * g.h, g.v0 + j * g.h, g.u0 + i * g.h, g.v0 + (j + 1) * g.h))
                else:
                    i += 1
        poly = unary_union(cells).buffer(0)
        if poly.geom_type == "MultiPolygon":
            poly = max(poly.geoms, key=lambda q: q.area)
        poly = poly.simplify(3.0)
        out[k] = {"poly": [[round(x, 1), round(y, 1)] for x, y in poly.exterior.coords[:-1]],
                  "area_m2": round(float((g.w * mask).sum()) / 1e6, 3), "min": ev.ZONE_MIN[k]}
    return out


def build(order=None, lede="", notes=None, out="viewer/index.html", kpis=None, start=None, extra=None):
    ws = Windshield()
    designs = []
    files = sorted(glob.glob(os.path.join(ROOT, "results/designs/*.json")))
    by_id = {}
    for f in files:
        d = json.load(open(f))
        by_id[d["id"]] = d
    ids = order or sorted(by_id, key=lambda k: by_id[k].get("rank", 99))
    for i in ids:
        d = by_id[i]
        links, joints = count_links(d["spec"])
        designs.append({"id": d["id"], "name": d["name"], "tag": d.get("tag", ""), "blurb": d.get("blurb", ""),
                        "kind": d.get("kind", ""), "spec": d["spec"], "res": d["res"],
                        "links": d.get("links", links), "joints": d.get("joints", joints), "tol": d.get("tol"), "dyn": d.get("dyn"),
                        "cfg": d.get("cfg", {})})
    stock = next((d for d in designs if d["kind"] == "stock"), designs[0])
    data = {"windshield": ws.export(), "designs": designs, "lede": lede, "notes": notes or [],
            "kpis": kpis or [], "start": start or designs[0]["id"], "zones": zone_outlines(ws),
            "stock_tip": max(stock["res"]["max_tip_speed_mm_per_rad"])}
    data.update(extra or {})
    tpl = open(os.path.join(ROOT, "viewer/template.html")).read()
    html = tpl.replace("__DATA__", json.dumps(data, separators=(",", ":")).replace("</", "<\\/"))
    with open(os.path.join(ROOT, out), "w") as f:
        f.write(html)
    return len(html)
