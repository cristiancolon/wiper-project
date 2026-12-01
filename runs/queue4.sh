#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
until [ -f runs/queue3.done ]; do sleep 10; done
python3 runs/run_polish_fit_m.py relay2 relay2_a_fits tenbar_b 5 8 9000 6 > runs/tenbar_b.log 2>&1
python3 runs/run_speedcap.py tenbar tenbar_slow 5 1500 "Ten-bar, slower blade" "all-revolute, tip speed capped near 1.9x factory" "The ten-bar re-tuned with the short blade's tip speed capped at about 1.9 times the factory blade's." 6000 > runs/tenbar_slow.log 2>&1
echo done > runs/queue4.done
