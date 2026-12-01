#!/bin/bash
cd /home/user/wiper-project; export PYTHONPATH=.
ELITIST=1 ZT=0.82,0.95,0.995 python3 runs/finalize.py camreal_seed_a camreal_a 6 "Cam and follower" "groove cam on the motor shaft, rocker follower, drag link" "work in progress" 5000 > runs/camreal_a.log 2>&1
ELITIST=1 ZT=0.82,0.95,0.995 python3 runs/finalize.py camreal_seed_b camreal_b 6 "Cam and follower (b)" "groove cam on the motor shaft, rocker follower, drag link" "work in progress" 5000 > runs/camreal_b.log 2>&1
