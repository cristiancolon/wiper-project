"""How the headline numbers move when the uncertain windshield dimensions are varied.

The designs are NOT re-tuned: each is evaluated as-is on a perturbed glass model.
"""
import json, copy
from wipersim.windshield import Windshield, WindshieldParams
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.linkage import Mechanism

cases = {
    "nominal": {},
    "lower band 90 mm": {"frit_bottom": 90.0},
    "lower band 120 mm": {"frit_bottom": 120.0},
    "side band 25 mm": {"frit_side": 25.0},
    "side band 45 mm": {"frit_side": 45.0},
    "top band 60 mm": {"frit_top": 60.0},
    "no mirror patch": {"patch_h": 1.0, "stem_h": 1.0, "patch_top_w": 20.0, "patch_bot_w": 10.0, "stem_w": 5.0},
}
ids = ["stock", "plain", "sixbar", "tenbar_tol", "tenbar", "tenbar_max", "cam"]
out = {}
for cname, kw in cases.items():
    ws = Windshield(WindshieldParams(**kw)); families.set_windshield(ws)
    ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    row = {}
    for i in ids:
        d = json.load(open(f'results/designs/{i}.json'))
        r = ev.evaluate(Mechanism.from_spec(d['spec']))
        row[i] = {"cov_dlo": r["cov_dlo"], "cov_glass": r["cov_glass"], "park_edge_margin_mm": -r["park_viol_mm"],
                  "min_clear_mm": r["min_clear_mm"], "blade_out_mm": r["blade_out_mm"]}
    out[cname] = row
    print(f"{cname:20s} " + "  ".join(f"{i}: {100*row[i]['cov_dlo']:.1f}% park {row[i]['park_edge_margin_mm']:.0f}" for i in ids), flush=True)
json.dump(out, open('results/sensitivity.json', 'w'), indent=1)
