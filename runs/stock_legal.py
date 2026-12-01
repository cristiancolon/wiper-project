"""Factory-style baseline that passes the legal vision areas, as the real car must.

Honda does not publish the pivot positions, arm lengths or wipe angles.  The photo-scaled
estimate (runs/baseline_stock.py) leaves an unwiped wedge beside the driver's pillar that
fails FMVSS 104 areas B and C in this model, so it understates the real car.  Here a plain
tandem layout is searched inside the same photo-scaled ranges for the geometry closest to
the nominal estimate that wipes what production cars measure in NHTSA compliance tests
(area A 91 %, B 95 %, C 99.5 % or more) and meets the rig's own rules.

usage: stock_legal.py <mode>     mode = nominal | high | low
  nominal  closest to the photo-scaled centre          -> the "factory-style" row
  high/low most / least see-through coverage that still passes -> the quoted range
"""
import json, sys
import numpy as np
from wipersim import families
from wipersim.optimize import run_de, run_cma_elitist, report

mode = sys.argv[1]
fam = families.SimpleArmsFactory()
targets = {"A": 0.91, "B": 0.95, "C": 0.995}
opts = {"zone_targets": targets, "w_zone": 20.0, "w_glass": 0.0}
if mode == "nominal":
    opts.update(w_cov=0.0, anchor=(fam.nominal, 0.5 * (fam.hi - fam.lo)), w_anchor=0.2)
elif mode == "high":
    opts.update(w_cov=1.0)
elif mode == "low":
    opts.update(w_cov=-1.0)
x, f = run_de(fam, seeds=[fam.nominal], popsize=10, maxiter=int(sys.argv[2]) if len(sys.argv) > 2 else 120,
              h=6.0, n_steps=240, opts=opts, init_sigma=0.15, seed=3)
x, f = run_cma_elitist(fam, x, sigmas=(0.02, 0.008), maxfevals=1500, h=4.0, n_steps=480, opts=opts)
ev, m, r = report(fam, x, h=2.0, n_steps=1440)
out = {"mode": mode, "x": [float(v) for v in x], "names": fam.names, "spec": m.spec,
       "res": {k: v for k, v in r.items() if not k.startswith("_")}}
json.dump(out, open(f"runs/stock_legal_{mode}.json", "w"), indent=1)
print(mode, "dlo %.2f glass %.2f" % (100 * r["cov_dlo"], 100 * r["cov_glass"]),
      "A/B/C", [round(100 * r["zone_" + k], 1) for k in "ABC"], "feasible", r["feasible"],
      "clear %.1f park %.1f out %.1f trans %.1f" % (r["min_clear_mm"], r["park_viol_mm"], r["blade_out_mm"], r["min_trans_deg"]))
print(dict(zip(fam.names, [round(float(v), 1) for v in x])))
