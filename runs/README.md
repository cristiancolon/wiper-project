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
| `cam` | The ideal five-harmonic fold (`run_cam.py`, kept as `cam_ideal.json`) turned into a real cam chain: `design_cam.py` (follower, drag link and bell crank for the unchanged motion; `camrelay_chain_*`), `design_cam2.py` (same, with the rig's packaging rules; `camrelay_fit_*`; the result is `camreal_exact.json`, 98.05%), then `finalize.py` with `ELITIST=1 ZT=0.82,0.95,0.995` and the real chain in the loop (`camrelay_seed_a.json`, `camrelay_a.log`). `camreal_b.json` is the same with a 35 degree pressure-angle limit (97.95%). |
| `cam_slow` | The same three steps from the speed-capped ideal fold (`run_cam_speed.py`, kept as `cam_slow_ideal.json`): `camslow_chain_*`, `camslow_fit_*`, `finalize.py` with `MIRROR=1 SPEED_LIMIT=1500` (`camslow_real.log`). |

Every design is re-verified at fine resolution (2 mm grid, 1440 motor positions) by
`mirror_final.py`, which also picks the left-right orientation that serves the legal areas best.

## Checks

| Script | Output |
|---|---|
| `tolerance.py <ids>` | `results/tolerance.json`: Monte-Carlo build-accuracy check. The logs `tol_a.log`, `tol_b.log`, `tol_c.log`, `tol_cam_a.log` use the working names of the time: `tenbar` there is now `tenbar_max`, `tenbar_r` is `tenbar`, `tenbar_r2` is `tenbar_tol`, `camreal_a` is `cam`. |
| `sensitivity.py` | `results/sensitivity.json`: coverage on perturbed glass models |
| `physics.py [ids]` | `results/physics.json`, `results/physics_<id>.png`, `results/physics_summary.png`: force model of every design (motor start-up and steady running, joint and link forces, frozen blade at stall, rod sizing, checks against published data). Logs: `physics.log`, `physics_cams.log`. It replaces an earlier constant-speed estimate (`dynamics.py`, removed). |
| `cam_report.py <id>` | `results/cam_profile_<id>.json/.csv/.png`: cam dimensions, groove coordinates, drawing |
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
| `camreal_chain*`, `camreal_seed_*`, `camreal_a.log` | cam chain with a single lever on the forearm (no bell crank) | the lever's transmission angle falls to 29 degrees for the unchanged motion; re-tuned in the rig it reached 93.5% |

## Other checks

| Script | Output |
|---|---|
| `sliding_blades.py` | `results/sliding_blades.json`, `.png`: upper bound for upright blades parked at the side edges and sliding sideways (together, or one at a time) |
| `pillar_park_view.py` | `results/pillar_park_view.json`, log `pillar_park_view.log`: how far a parked blade shows over clear glass from the driver's eye, at the side edges and in the lower band; which legal areas those strips fall in; how much the glass normal turns across the width |
