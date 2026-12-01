#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
until grep -q "exact rig" runs/tenbar_a.log; do sleep 10; done
python3 runs/run_polish_fit_m.py relay relay_a_fits eightrelay_a 2 5 9000 > runs/eightrelay_a.log 2>&1
echo done > runs/queue3.done
