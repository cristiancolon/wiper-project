import sys, json, time, numpy as np
from wipersim import families, optimize
from wipersim.render import render_design
famname=sys.argv[1]; seed=int(sys.argv[2]); tag=sys.argv[3]
kw=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
maxiter=int(kw.pop('maxiter',300)); pop=int(kw.pop('pop',16)); seeds=kw.pop('seeds',None); cmaf=int(kw.pop('cma',15000))
fam=getattr(families,famname)(**kw)
t=time.time()
x,f=optimize.run_de(fam,popsize=pop,maxiter=maxiter,seed=seed,h=6.0,n_steps=240,seeds=seeds,init_sigma=0.08 if seeds else None)
print('DE done',f,time.time()-t,flush=True)
x,f=optimize.run_cma(fam,x,sigma0=0.03,maxfevals=cmaf,seed=seed)
print('CMA done',f,time.time()-t,flush=True)
ev,m,r=optimize.report(fam,x)
m.spec['name']=tag
json.dump({'family':famname,'kw':kw,'x':x.tolist(),'names':fam.names,'res':{k:v for k,v in r.items() if not k.startswith('_')},'spec':m.spec},open(f'runs/{tag}.json','w'),indent=1)
render_design(ev,m,f'runs/{tag}.png')
print(json.dumps({k:v for k,v in r.items() if not k.startswith('_')}))
print(json.dumps(fam.describe(x)))
