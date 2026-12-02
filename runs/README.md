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
| `twin` | Free blade sizes, side-band parking. `twin_seed.py` (three-position synthesis of the carrier four-bar, `twin_seeds_apart.json`), `free_polish.py TwinMast` with `KW='{"max_depth": 900}'` (`twin_k2`), again with `STRICT=1 MC_T=0.25 MC_N=8 ZT=0.82,0.95,0.995` (`twin_n`), then `PARK_ANY=1 finalize.py twin_n twin ... 0` |
| `twin_toggle` | `toggle_seed.py` (toggle drive added to the staggered ideal motion of `twin_stagger_bound.py`; `toggle_seeds_r1000.json`), `free_polish.py TwinToggle` with `KW='{"max_depth": 900}'` (`toggle_k1`), then with build errors in the objective: `STRICT=1 TRANS=35 MC_T=0.5 MC_N=8` (`toggle_m`, 99.6%, passes at ±0.25 mm) and from there `MC_T=0.7 MC_N=12` (`toggle_r`), then `PARK_ANY=1 finalize.py toggle_r twin_toggle ... 0` |
| `twin_max` | the second depth-capped polish of the same seeds (`toggle_k7`), `PARK_ANY=1 finalize.py toggle_k7 twin_max ... 0`. `toggle_x` is the same with stricter margins (99.9%). |

The last argument 0 of `finalize.py` skips its own polish: these runs were already polished with the
stricter margins. The descriptive texts of `twin_toggle` and `twin_max`, and the tag line of `tenbar`,
were edited in the design files afterwards.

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

## Free blade sizes: bounds and other runs

| Files | What |
|---|---|
| `single_blade_bound.py` | upper bound for one upright blade carried on an arc (87.0% with the centre below the glass, 99.6% with it above, which no linkage below the glass gives) |
| `mast_seed.py`, `mast_seeds.json` | three-position synthesis for one blade crossing from pillar to pillar on a four-bar (`MastFourBar`): no candidate with pivots below the glass |
| `twin_bound.py`, `twin_bound.json` | two mirror-image blades meeting 30 mm apart in the middle: at most 97.1% |
| `twin_alt_bound.py`, `twin_stagger_bound.py` and their `.json` / `.log` | the two blades in exact anti-phase (100%, but no angle at which both are parked) and with staggered strokes and a toggle-like dwell (100.0%, also with arms under 1 m: `twin_stagger_bound_r1000.json`) |
| `twin_p0*`, `twin_p4`, `twin_c4.log` | plain-drive upright blades without the depth limit: 97.1% with 1.25 to 1.4 m arms |
| `toggle_a0`, `toggle_a6` | staggered design without the depth limit: 100% |
| `toggle_b0`, `toggle_b6`, `toggle_d6` | blade-end-movement penalty instead of build errors in the objective: 98.6%, superseded |
| `toggle_c6` | build errors of ±0.5 mm in the objective, no depth limit: 98.8%, passes at ±0.5 mm, but 1.8 m deep |
| `twin_k6`, `twin_m` | other plain-drive polishes; `twin_m` (±0.5 mm in the objective) fell to 91% and fails legal area B |
| `free_de.py`, `plainfree_any`, `plainfree_low` | differential evolution on two plain arms with free blade lengths: stuck on layouts that leave the glass |
| `plainfree_seed.json`, `plainfree_s0`, `plainfree_s1`, `plainfree_z` | the same family polished from the stock-blade optimum: 84.6% (788 and 250 mm blades), legal area C only 92%; forcing the legal areas (`plainfree_z`) did not recover |
| `tol_twin*.log`, `physics_twin*.log`, `pillar_twin*.log` | checks of the three upright designs |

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
| `pillar_park_view.py [ids]` | `results/pillar_park_view.json`, log `pillar_park_view.log`: how far a parked blade shows over clear glass from the driver's eye, at the side edges and in the lower band; which legal areas those strips fall in; how much the glass normal turns across the width. With design ids: the same for the parked blades of those designs as built |
