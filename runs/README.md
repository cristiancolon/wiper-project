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
| `twin_still` | `twin_max`'s carrier (arms, carrier bar, blade) with a dwell drive (`TwinDwell`), built in three stages. (1) `dwell_arc.py 140 -1 dwell_arc140m`: a four-bar, at unit crank length, whose coupler point stays on a circle over 140 degrees of crank rotation (while it rests, it strays from the circle by 0.05% of how far it moves off the circle during the rest of the turn). (2) `dwell_place.py runs/dwell_arc140m.json dwell_p140m`: its size, orientation, motor depth and timing against the arm; the link and the arm lever follow from the circle. (3) `free_polish.py TwinDwell` in the rig with `ELITIST=1 KW='{"dwell_tol":0.7,"w_dwell":0.05}'` (`dwell_r140m`: 100.0%, but low and high only 14.3 wipes a minute apart; its design file is kept as `dwell_r140m_design.json`), and again with `SPEED_LIMIT=1560 W_SPEED=1.0` (`dwell_s3`). Then `PARK_ANY=1 finalize.py dwell_s3 twin_still ... 0`. |

The last argument 0 of `finalize.py` skips its own polish: these runs were already polished with the
stricter margins. The descriptive texts of `twin_toggle`, `twin_max` and `twin_still`, and the tag line of `tenbar`,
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
| `rest_motion.py [ids]` | `results/rest_motion.json`, log `rest_motion.log`: how far each parked upright blade moves from its parked position over a motor turn, nominal and in 100 copies built to ±0.1 and ±0.25 mm |
| `plot_rest_motion.py` | `results/rest_motion.png` |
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
| `tol_twin*.log`, `physics_twin*.log`, `pillar_twin*.log` | checks of the four upright designs |
| `dwell_synth.py`, `dwell_s160_*` | the dwell drive's ten dimensions searched directly (differential evolution): stuck at 19 mm of rest motion, replaced by the three stages above |
| `dwell_arc{100,120,140,160,180}{p,m}`, `dwell_p*` | arcs and placements for rest windows of 100 to 180 degrees (p, m: the two assembly branches of the four-bar). 160 degrees placed at 1.5 mm of rest motion, 140 at 0.6 mm. The 100 and 120 degree arcs ran into the four-bar's length bound and placed badly; polished (`dwell_r100*`, `dwell_r120*`, tip-speed cap 1400) they reached 94 to 99.8% and none passed the rig |
| `dwell_q1`, `dwell_q2`, `dwell_q3` | the rest's sensitivity to build errors in the objective (`w_sens` in `TwinDwell`). `dwell_q1` halves the rest motion of copies built to ±0.1 mm (median 1.1 mm, worst 2.3 mm) with a larger drive, but the blades then pass 13 mm apart, the tips move 1.2 times faster and a blade sits 0.01 mm too close to the glass edge. `dwell_q3`, the same with a tip-speed cap: sensitivity down by a third only, 99.9% |
| `dwell_s1`, `dwell_s2` | tip-speed caps of 1350 and 1500 mm/rad on `dwell_r140m`. `dwell_s1`: 99.7%, a parked blade 0.07 mm over its band limit. `dwell_s2`: 99.9%, passes the legal speed spacing (high 50.3, low 35.0 wipes a minute, wet, stock-size motor), but the blades pass 10.5 mm apart (`dwell_s2_design.json`, `dwell_s2.png`, `physics_dwell_s2.png`) |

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
