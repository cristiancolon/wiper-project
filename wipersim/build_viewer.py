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


def build(order=None, lede="", notes=None, out="viewer/index.html", kpis=None, start=None):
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
                        "links": d.get("links", links), "joints": d.get("joints", joints)})
    stock = next((d for d in designs if d["kind"] == "stock"), designs[0])
    data = {"windshield": ws.export(), "designs": designs, "lede": lede, "notes": notes or [],
            "kpis": kpis or [], "start": start or designs[0]["id"],
            "stock_tip": max(stock["res"]["max_tip_speed_mm_per_rad"])}
    tpl = open(os.path.join(ROOT, "viewer/template.html")).read()
    html = tpl.replace("__DATA__", json.dumps(data, separators=(",", ":")).replace("</", "<\\/"))
    with open(os.path.join(ROOT, out), "w") as f:
        f.write(html)
    return len(html)
