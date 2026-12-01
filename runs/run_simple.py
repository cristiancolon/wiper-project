import sys, json, time, numpy as np
from wipersim import families, optimize
from wipersim.render import render_design
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
maxsw=float(sys.argv[2]) if len(sys.argv)>2 else 170.0
tag=sys.argv[3] if len(sys.argv)>3 else f"simple_s{seed}"
fam=families.SimpleArms(max_swing=maxsw)
t=time.time()
x,f=optimize.run_de(fam,popsize=20,maxiter=260,seed=seed,h=6.0,n_steps=240)
print('DE done',f,time.time()-t,flush=True)
x,f=optimize.run_cma(fam,x,sigma0=0.03,maxfevals=12000,seed=seed)
print('CMA done',f,time.time()-t,flush=True)
ev,m,r=optimize.report(fam,x)
m.spec['name']=tag
json.dump({'x':x.tolist(),'names':fam.names,'res':{k:v for k,v in r.items() if not k.startswith('_')},'spec':m.spec},open(f'runs/{tag}.json','w'),indent=1)
render_design(ev,m,f'runs/{tag}.png')
print(json.dumps({k:v for k,v in r.items() if not k.startswith('_')}))
print(json.dumps(fam.describe(x)))
