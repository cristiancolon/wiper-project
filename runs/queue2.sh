#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
until grep -q "exact rig" runs/relay_a.log; do sleep 10; done
python3 runs/run_blend2.py sixbar ideal:trunc_s6:4 six_h4 2 10 14000 3 > runs/six_h4.log 2>&1
python3 runs/run_blend2.py relay ideal:trunc_s6:4 relay_h4 3 8 14000 3 > runs/relay_h4.log 2>&1
echo done > runs/queue2.done
