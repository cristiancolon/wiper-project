"""Install the legal-area-anchored factory-style layout (runs/stock_legal.py) as the 'stock' design."""
import json
nom = json.load(open('runs/stock_legal_nominal.json'))
lo = json.load(open('runs/stock_legal_low.json'))
hi = json.load(open('runs/stock_legal_high.json'))
old = json.load(open('results/baseline_stock.json'))
spec = nom['spec']
spec['name'] = 'Factory-style tandem'
d = {
    'id': 'stock', 'rank': 0, 'kind': 'stock', 'name': 'Factory-style tandem',
    'tag': 'estimated OEM geometry, tuned to pass the legal areas',
    'blurb': ('Two plain pivot arms sweeping the same way, as fitted to the 2016 Civic. Honda does not publish the pivot '
              'positions or arm lengths, so this is the layout inside the photo-scaled ranges that sits closest to the '
              'estimate and wipes the legal vision areas the way production cars do (91 / 95 / 99.5% of areas A / B / C). '
              'Other layouts in the same ranges that also pass wipe {:.0f} to {:.0f}% of the see-through area.'
              ).format(100 * lo['res']['cov_dlo'], 100 * hi['res']['cov_dlo']),
    'spec': spec, 'res': dict(nom['res'], feasible_final=bool(nom['res']['feasible'])),
    'links': 5, 'joints': 7, 'names': nom['names'], 'x': nom['x'],
    'range': {'dlo': [lo['res']['cov_dlo'], nom['res']['cov_dlo'], hi['res']['cov_dlo']],
              'glass': [lo['res']['cov_glass'], nom['res']['cov_glass'], hi['res']['cov_glass']],
              'unanchored_photo_estimate_dlo': old['res']['cov_dlo'],
              'note': 'low / nominal / high see-through coverage of factory-plausible tandem layouts that pass the legal areas'},
}
json.dump(d, open('results/designs/stock.json', 'w'), indent=1)
print('stock dlo', d['res']['cov_dlo'], 'range', d['range']['dlo'])
