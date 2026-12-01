"""Static matplotlib renderings of a design (used for reports and quick checks)."""
from __future__ import annotations

import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .linkage import compile_spec

BLADE_COLORS = ["#1f77b4", "#d95f02", "#2ca02c", "#9467bd"]


def render_design(ev, mech, path, title=None, n_ghost=12, show_links=True, dpi=90):
    spec = mech.spec if hasattr(mech, "spec") else mech
    comp = compile_spec(spec)
    res = ev.evaluate(comp, want_masks=True)
    g = ev.grid
    ws = ev.ws
    fig, ax = plt.subplots(figsize=(13, 9.2))
    ext = [g.u0, g.u0 + g.nu * g.h, g.v0, g.v0 + g.nv * g.h]
    img = np.ones((g.nv, g.nu, 4))
    img[..., 3] = 0
    cov = res["_cov"]
    cols = [matplotlib.colors.to_rgb(c) for c in BLADE_COLORS]
    for b in range(cov.shape[0]):
        m = cov[b] & g.glass
        img[m, :3] = cols[b % len(cols)]
        img[m, 3] = 0.33
    both = (cov.sum(0) > 1) & g.glass
    img[both, :3] = (0.35, 0.2, 0.55)
    img[both, 3] = 0.42
    ax.fill(ws.glass_xy[:, 0], ws.glass_xy[:, 1], color="#3a3a3a", zorder=0)
    ax.fill(ws.dlo_xy[:, 0], ws.dlo_xy[:, 1], color="#f3f6f7", zorder=1)
    un = (~cov.any(0)) & g.dlo
    miss = np.zeros((g.nv, g.nu, 4))
    miss[un] = (0.85, 0.1, 0.1, 0.55)
    ax.imshow(miss, origin="lower", extent=ext, zorder=2, interpolation="nearest")
    ax.imshow(img, origin="lower", extent=ext, zorder=3, interpolation="nearest")
    pts = res["_pts"]
    N = pts.shape[0]
    idx = {n: i for i, n in enumerate(comp.names)}
    for wi, w in enumerate(spec["wipers"]):
        c = cols[wi % len(cols)]
        a, b = idx[w["blade"][0]], idx[w["blade"][1]]
        for k in range(0, N, max(1, N // (2 * n_ghost))):
            ax.plot(pts[k, [a, b], 0], pts[k, [a, b], 1], color=c, lw=0.6, alpha=0.5, zorder=4)
        # park pose, bold
        ax.plot(pts[0, [a, b], 0], pts[0, [a, b], 1], color=c, lw=4, zorder=7, solid_capstyle="round")
        for s in w["body"]:
            i0, i1 = idx[s[0]], idx[s[1]]
            ax.plot(pts[0, [i0, i1], 0], pts[0, [i0, i1], 1], color="k", lw=2.2, zorder=6)
            kk = N // 4
            ax.plot(pts[kk, [i0, i1], 0], pts[kk, [i0, i1], 1], color="k", lw=1.0, alpha=0.5, zorder=5)
        ax.plot(pts[N // 4, [a, b], 0], pts[N // 4, [a, b], 1], color=c, lw=2.5, alpha=0.8, zorder=6)
    if show_links:
        for s in spec.get("drive_links", []):
            i0, i1 = idx[s[0]], idx[s[1]]
            ax.plot(pts[0, [i0, i1], 0], pts[0, [i0, i1], 1], color="#555", lw=1.5, zorder=5)
        for n, d in spec["points"].items():
            if d["type"] == "ground":
                ax.plot(*d["xy"], marker="^", color="k", ms=8, zorder=8)
    ax.set_aspect("equal")
    ax.set_xlim(g.u0 - 100, g.u0 + g.nu * g.h + 100)
    ymin = min(g.v0, pts[..., 1].min() - 30)
    ax.set_ylim(ymin, g.v0 + g.nv * g.h + 20)
    t = title or spec.get("name", "")
    ax.set_title(f"{t}\nDLO coverage {100*res['cov_dlo']:.1f}%   glass coverage {100*res['cov_glass']:.1f}%   "
                 f"feasible={res['feasible']}  clear={res['min_clear_mm']:.0f}mm  park_viol={res['park_viol_mm']:.0f}mm  "
                 f"blade_out={res['blade_out_mm']:.0f}mm  trans={res['min_trans_deg']:.0f}deg", fontsize=10)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(path, dpi=dpi)
    plt.close(fig)
    return res
