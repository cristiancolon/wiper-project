#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
until ! pgrep -f "run_polish_fit_m.py relay2 relay2_a_fits tenbar_b" >/dev/null; do sleep 10; done
python3 runs/run_legal.py sixbar sixbar 2 "Articulated six-bar" "all-revolute, same link count as factory" "One post, both blades on one articulated arm. A drag link from a second pin on the motor crank folds the short blade, so the out and return strokes wipe different glass. Five moving links, as many as the factory system." 4000 > runs/sixbar_legal.log 2>&1
python3 runs/run_legal.py tenbar tenbar_slow 4 "Ten-bar, slower blade" "all-revolute, short-blade tip speed capped" "The ten-bar re-tuned with the short blade's tip speed capped at about twice the factory blade's. Same nine links and thirteen pin joints." 4000 1500 > runs/tenbar_slow.log 2>&1
echo done > runs/queue5.done
