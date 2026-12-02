"""Mirror the articulated designs so the long blade's fan serves the driver's side, and re-verify."""
import json, sys
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.linkage import Mechanism, mirror_spec
from wipersim.render import render_design
ws = Windshield(); families.set_windshield(ws)
_evs = {}
for did in sys.argv[1:]:
    d = json.load(open(f'results/designs/{did}.json'))
    key_ = json.dumps(d.get('cfg', {}), sort_keys=True)       # designs that park on the side bands carry cfg = {park_any: 1}
    if key_ not in _evs:
        _evs[key_] = Evaluator(ws, h=2.0, cfg=EvalConfig(n_steps=1440, **d.get('cfg', {})))
    ev = _evs[key_]
    spec = d['spec']
    r0 = ev.evaluate(Mechanism.from_spec(spec))
    r1 = ev.evaluate(Mechanism.from_spec(mirror_spec(spec)))
    key = lambda r: (r['zone_C'] + r['zone_B'] + r['zone_A'], r['cov_dlo_driver_half'])
    print(did, 'as is  A/B/C', [round(100*r0['zone_'+k],1) for k in 'ABC'], ' mirrored A/B/C', [round(100*r1['zone_'+k],1) for k in 'ABC'])
    if d['kind'] != 'stock' and key(r1) > key(r0) + (1e-6, 0):
        spec = mirror_spec(spec)
    m = Mechanism.from_spec(spec)
    r = render_design(ev, m, f'results/{did}.png', title=d['name'])
    res = {k: v for k, v in r.items() if not k.startswith('_')}
    res['feasible_final'] = bool(res['feasible']) if d['kind'] != 'stock' else d['res']['feasible_final']
    d['spec'] = spec; d['res'] = res
    json.dump(d, open(f'results/designs/{did}.json', 'w'), indent=1)
    print(did, 'mirrored' if spec['meta'].get('mirrored') else 'as is', 'dlo', round(100*res['cov_dlo'], 2), 'driver half', round(100*res['cov_dlo_driver_half'], 1),
          'passenger half', round(100*res['cov_dlo_passenger_half'], 1), 'feasible', res['feasible_final'], 'clear', round(res['min_clear_mm'], 1), 'park', round(res['park_viol_mm'], 1))
