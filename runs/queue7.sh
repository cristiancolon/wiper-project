#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
ELITIST=1 ROBUST_W=0.001 ZT=0.82,0.95,0.995 python3 runs/finalize.py tenbar_seed1 tenbar_r 4 "Articulated ten-bar" "all-revolute linkage, 9 moving links" "The same one-post, two-blade arm. The forearm is steered through two relay levers on the arm, driven by a rod from a second crank pin. Each relay swings through its dead centre, which gives the fold four reversals per motor revolution with pin joints only." 7000 > runs/tenbar_r.log 2>&1
ELITIST=1 ROBUST_W=0.001 ZT=0.82,0.95,0.995 python3 runs/finalize.py tenbar_seed2 tenbar_r2 4 "Articulated ten-bar (variant)" "all-revolute linkage, 9 moving links" "Variant of the ten-bar with lower tolerance sensitivity." 7000 > runs/tenbar_r2.log 2>&1
echo done > runs/queue7.done
