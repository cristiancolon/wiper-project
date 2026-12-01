#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
ELITIST=1 ZT=0.82,0.95,0.995 python3 runs/finalize.py camrelay_seed_a camreal_a 7 "Cam-driven fold (a)" "groove cam, follower and bell crank" "wip" 6000 > runs/camrelay_a.log 2>&1
ELITIST=1 ZT=0.82,0.95,0.995 python3 runs/finalize.py camrelay_seed_b camreal_b 7 "Cam-driven fold (b)" "groove cam, follower and bell crank" "wip" 6000 > runs/camrelay_b.log 2>&1
echo done > runs/queue9.done
