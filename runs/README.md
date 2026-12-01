# Run scripts and logs

Run everything from the repository root with `PYTHONPATH=.`.

## Where each final design came from

| Design (`results/designs/`) | Produced by |
|---|---|
| `stock` | `stock_legal.py nominal` (plain tandem inside the photo-scaled ranges that passes the legal areas), installed by `adopt_stock.py`. `stock_legal.py high` and `low` give the quoted 68 to 77% range. `baseline_stock.py` is the earlier estimate without the legal-area condition (64%). |
| `plain` | `run_fam.py` on `SimpleArmsReal`, then `finalize.py` |
| `sixbar` | `run_sixbar.py`, then `finalize.py`. `run_legal.py` tried to bring it up to the legal area-B minimum; the attempts (`sixbar_legal*.log`, `sixbar_legal_attempt.json`) reached 93.3% at 81.7% coverage and were not adopted. |
| `tenbar_max` | `fit_relay.py` (two-relay fits of the ideal fold, `relay2_a_fits.json`), `run_polish_fit_m.py relay2` (guided polish, `tenbar_a*`), `finalize.py` with `ELITIST=1` |
| `tenbar` | second candidate of the same guided polish (`tenbar_seed1.json`), `finalize.py` with `ELITIST=1 ROBUST_W=0.001 ZT=0.82,0.95,0.995` (`tenbar_r.log`) |
| `tenbar_tol` | third candidate (`tenbar_seed2.json`), same finalize settings (`tenbar_r2.log`) |
| `cam`, `cam_slow` | `run_cam.py`, `run_cam_speed.py`, `finalize.py` |

Every design is re-verified at fine resolution (2 mm grid, 1440 motor positions) by
`mirror_final.py`, which also picks the left-right orientation that serves the legal areas best.

## Checks

| Script | Output |
|---|---|
| `tolerance.py <ids>` | `results/tolerance.json`: Monte-Carlo build-accuracy check. The logs `tol_a.log`, `tol_b.log`, `tol_c.log` use the working names of the time: `tenbar` there is now `tenbar_max`, `tenbar_r` is `tenbar`, `tenbar_r2` is `tenbar_tol`. |
| `sensitivity.py` | `results/sensitivity.json`: coverage on perturbed glass models |
| `build_site.py` | `viewer/index.html` |

## Searches that did not make the table

| Files | What was tried | Outcome |
|---|---|---|
| `run_eightbar.py`, `fit_rod.py`, `fit_ctrl.py`, `eightrelay_a*` | eight-bar fold drives (coupler-point anchor, rod anchor, control arm, single relay) | 83 to 84% |
| `run_blend*.py`, `blend_a*` | sliding from the cam-steered fold to a linkage with the cam coefficients free | collapsed to 83 to 84% |
| `run_robust.py`, `tenbar_rob_a*` | pushing the maximum-coverage ten-bar's tolerance sensitivity below 8 mm in the exact rig | fell to 76% |
| `run_polish_robust.py`, `tenbar_rob_b*`, `tenbar_rob16*`, `tenbar_rob40*` | guided polish with a sensitivity cap of 8, 16 and 40 mm | 79 to 82% |
| `run_pareto.py`, `tenbar_pareto*` | small sensitivity penalty on the maximum-coverage ten-bar | did not move; the optimum is sharp |
| `scale_stage.py`, `tenbar*_scaled_*` | enlarging the relay stages without changing the motion | sensitivity down by up to about a third, but the larger relay links then show at park or cross the pillars |
| `tenbar_b*` | more two-relay candidates | at most 90.4% |
