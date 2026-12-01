#!/bin/bash
cd /home/user/wiper-project
export PYTHONPATH=.
until [ -f runs/chain_s5.json ] && [ -f runs/chain_s6.json ]; do sleep 5; done
python3 runs/run_sixbar.py chain_s5 sixbar_a 1 260 > runs/sixbar_a.log 2>&1
python3 runs/run_sixbar.py chain_s6 sixbar_b 2 260 > runs/sixbar_b.log 2>&1
python3 runs/run_fam.py SimpleArms 3 simple_s3 '{"maxiter":300,"pop":20}' > runs/simple_s3.log 2>&1
python3 runs/run_fam.py SimpleArms 4 simple_s4 '{"maxiter":300,"pop":20}' > runs/simple_s4.log 2>&1
echo done > runs/queue1.done
