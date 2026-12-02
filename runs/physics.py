"""Forces, motor and strength of every final design.

For each design in results/designs:
  1. stiff drive: motor torque at a constant 45 and 70 cycles/min (upper bound; no real motor holds
     its speed);
  2. real motor: start-up and steady running with a typical passenger-car wiper motor (Bosch CEP class)
     and with the same motor geared faster so that the factory-style layout runs at production
     speeds, on low and high, on wet, dry and tacky glass, and at 110 km/h;
  3. forces in every joint and link with the real speed profile; cam contact stress;
  4. a blade frozen to the glass mid-stroke with the motor at stall (the usual sizing case);
  5. steel-tube sizes for the rods (buckling), then everything again with the sized rod masses;
  6. checks of the factory-style layout against published measurements (research/09).
Writes results/physics.json, results/physics_<id>.png and results/physics_summary.png.

usage: physics.py [design ids]
"""
import sys, json, math, glob, time
import numpy as np
from dataclasses import replace
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from wipersim.dynamics import Model, Physics, Motor, stock_motors, simulate, speed_profile, blocked_blade
from wipersim.strength import size_tube, cam_contact

import os
ORDER = [i for i in ('stock', 'plain', 'sixbar', 'tenbar_tol', 'tenbar', 'tenbar_max', 'cam_slow', 'cam', 'plain_free', 'twin', 'twin_toggle', 'twin_max', 'twin_still')
         if os.path.exists(f'results/designs/{i}.json')]
ids = sys.argv[1:] or ORDER
NAMES = {i: json.load(open(f'results/designs/{i}.json'))['name'] for i in ORDER}
CPM = lambda w: w * 60 / (2 * math.pi)
W = lambda c: c * 2 * math.pi / 60

lo, hi = stock_motors()


def production_motors():
    """The stock-class motor geared faster so that the factory-style layout runs at about 70
    cycles/min on high on wet glass (production cars: 68-84 high, 45-54 low; research/08)."""
    m = Model(json.load(open('results/designs/stock.json'))['spec']).kinematics(1440)
    k = 1.2
    for _ in range(4):
        hk = replace(hi, name='production-speed, high', no_load_cpm=hi.no_load_cpm * k, stall_Nm=hi.stall_Nm / k)
        c = simulate(m, hk, Physics(friction='wet'))['cpm']
        k *= 70.0 / c
    ratio = k
    return (replace(lo, name='production-speed, low', no_load_cpm=lo.no_load_cpm * ratio, stall_Nm=lo.stall_Nm / ratio),
            replace(hi, name='production-speed, high', no_load_cpm=hi.no_load_cpm * ratio, stall_Nm=hi.stall_Nm / ratio)), ratio


(plo, phi_), gear_k = production_motors()
MOTORS = [lo, hi, plo, phi_]
FRICTIONS = ['wet', 'dry', 'tacky']
STALL = max(m.stall_Nm for m in MOTORS)


def pivot_torque(model, res):
    """Torque the arm pivot shaft carries: moment about the arm's ground pivot of the drive-rod force on its lever."""
    out = []
    for s in model.spec.get('drive_links', []):
        a, b = s
        g = [p for p in s if p in model.bodies[0] and p != model.motor_center]
        if not g:
            continue
        G = g[0]; K = a if b == G else b
        arm = model.find(G, K)
        carries = any(p in model.bodies[arm] for w in model.spec['wipers'] for p in w['blade'])
        # ... or is a wiper arm that carries the blade on a further link (four-bar arms): a segment of a
        # wiper's body runs from this ground pivot along this part
        is_arm = any(G in seg and all(q in model.bodies[arm] for q in seg) for w in model.spec['wipers'] for seg in w['body'])
        if not (carries or is_arm):
            continue                                   # a lever that does not carry a blade (cam follower, relay lever)
        j = [jj for jj, (p, bs) in enumerate(model.joints) if p == K][0]
        F = res['joint_force'][(j, arm)]
        r = model.X[:, model.idx[K]] - model.X[:, model.idx[G]]
        out.append(r[:, 0] * F[:, 1] - r[:, 1] * F[:, 0])
    return out


def analyse(did, phys):
    d = json.load(open(f'results/designs/{did}.json'))
    model = Model(d['spec'], phys).kinematics(1440)
    out = {'name': d['name'], 'moving_mass_kg': float(model.mass[1:].sum()),
           'bodies': [{'name': model.body_names[b], 'mass_kg': float(model.mass[b]), 'I_kgm2': float(model.I[b])} for b in range(1, len(model.bodies))]}
    J, dJ = model.J()
    out['J_kgm2'] = [float(J.min()), float(J.max())]
    # 1. stiff drive
    out['stiff'] = {}
    for fr in FRICTIONS:
        for c in (45, 70):
            r = model.inverse_dynamics(W(c), replace(phys, friction=fr))
            out['stiff'][f'{fr}/{c}'] = {'peak_Nm': float(np.abs(r['tau']).max()),
                                         'parts_peak_Nm': {k: float(np.abs(v).max()) for k, v in r['tau_parts'].items()}}
    # 2. real motor
    out['motor'] = {}
    sims = {}
    cases = [(m, fr, 0.0) for m in MOTORS for fr in FRICTIONS] + [(m, 'wet', 30.6) for m in (hi, phi_)]
    for mot, fr, v in cases:
        ph = replace(phys, friction=fr, vehicle_speed=v)
        sim = simulate(model, mot, ph)
        key = f'{mot.name}/{fr}' + ('/110 km/h' if v else '')
        if sim['stalled'] or 'cpm' not in sim:
            out['motor'][key] = {'stalled': True}
            continue
        sims[key] = (sim, ph)
        out['motor'][key] = {k: float(sim[k]) for k in ('cpm', 'w_min', 'w_max', 'tau_peak', 'current_peak', 'current_mean')}
        out['motor'][key]['speed_swing_pct'] = float(100 * (sim['w_max'] - sim['w_min']) / (0.5 * (sim['w_max'] + sim['w_min'])))
        out['motor'][key]['over_stall_rating'] = float(sim['tau_peak'] / mot.stall_Nm)
    # 3. forces with the real speed profile: envelope over the high-speed cases
    env_joint = np.zeros(len(model.joints)); links = {}; pivot = 0.0; cam_env = None; pin_share = 0.0
    curves = {}
    for key, (sim, ph) in sims.items():
        if 'high' not in key:
            continue
        w, a = speed_profile(model, sim)
        res = model.inverse_dynamics(w, ph, alpha=a)
        env_joint = np.maximum(env_joint, res['joint_mag'].max(1))
        for L in model.two_force_links(res):
            e = links.setdefault(L['name'], {'L_m': L['L'], 'compression_N': 0.0, 'tension_N': 0.0, 'body': L['body']})
            e['compression_N'] = max(e['compression_N'], float(-L['axial'].min()))
            e['tension_N'] = max(e['tension_N'], float(L['axial'].max()))
        for pt in pivot_torque(model, res):
            pivot = max(pivot, float(np.abs(pt).max()))
        if model.cam:
            cc = cam_contact(model, res)
            if cam_env is None or cc['peak_MPa'] > cam_env['peak_MPa']:
                cam_env = {k: v for k, v in cc.items() if k != 'pressure_MPa'}; cam_env['case'] = key
        if 'tau_pin' in res:
            pin_share = max(pin_share, float(np.abs(res['tau_pin']).mean() / max(np.abs(res['tau']).mean(), 1e-9)))
        if key in (f'{hi.name}/wet', f'{hi.name}/dry', f'{phi_.name}/wet'):
            o = np.argsort(sim['phi_last'])
            sel = np.linspace(0, model.n - 1, 180).astype(int)
            curves[key] = {'tau': [round(float(v), 3) for v in res['tau'][sel]],
                           'cpm': [round(float(CPM(v)), 2) for v in w[sel]]}
    curves['phi_deg'] = [round(float(v), 1) for v in np.degrees(model.phis[np.linspace(0, model.n - 1, 180).astype(int)])]
    for c in ('wet', 'dry'):
        r = model.inverse_dynamics(W(70), replace(phys, friction=c))
        curves[f'stiff 70/{c}'] = {'tau': [round(float(v), 3) for v in r['tau'][np.linspace(0, model.n - 1, 180).astype(int)]]}
    out['curves'] = curves
    out['joints_peak_N'] = {p: float(env_joint[j]) for j, (p, bs) in enumerate(model.joints)}
    out['pivot_torque_peak_Nm'] = pivot
    out['cam'] = cam_env
    out['pin_friction_share'] = pin_share
    # 4. frozen blade at stall
    blk = {'stall_Nm': STALL, 'joints_peak_N': {}, 'links': {}}
    for bi, w in enumerate(model.spec['wipers']):
        r = blocked_blade(model, STALL, bi, phys)
        u = r['used']
        for j, (p, bs) in enumerate(model.joints):
            blk['joints_peak_N'][p] = max(blk['joints_peak_N'].get(p, 0.0), float(r['joint_mag'][j][u].max()))
        for L in model.two_force_links(r):
            e = blk['links'].setdefault(L['name'], {'compression_N': 0.0, 'tension_N': 0.0})
            e['compression_N'] = max(e['compression_N'], float(-L['axial'][u].min()))
            e['tension_N'] = max(e['tension_N'], float(L['axial'][u].max()))
        if model.cam:
            blk['cam_force_N'] = max(blk.get('cam_force_N', 0.0), float(np.abs(r['cam_force'][u]).max()))
    out['blocked'] = blk
    # 5. tube sizes: operating peaks with safety factor 3 on buckling, frozen blade with 1.5
    sizes = {}
    for name, e in links.items():
        b = blk['links'].get(name, {'compression_N': 0.0, 'tension_N': 0.0})
        s1 = size_tube(e['L_m'], e['compression_N'], e['tension_N'], sf_buckle=3.0)
        s2 = size_tube(e['L_m'], b['compression_N'], b['tension_N'], sf_buckle=1.5, sf_yield=1.2)
        s = s1 if s1['D_mm'] >= s2['D_mm'] else s2
        s['governed_by'] = 'running' if s1['D_mm'] >= s2['D_mm'] else 'frozen blade at stall'
        sizes[name] = dict(e, **{k: v for k, v in s.items()}, stall_compression_N=b['compression_N'], stall_tension_N=b['tension_N'])
        sizes[name].pop('body', None)
    out['links'] = sizes
    seg = {frozenset(n.split('-')): sizes[n]['kg_per_m'] for n in sizes}
    return out, model, seg


def figure(did, res):
    c = res['curves']
    fig, ax = plt.subplots(1, 2, figsize=(14, 4.6))
    x = c['phi_deg']
    for key, st in ((f'{hi.name}/wet', '-'), (f'{hi.name}/dry', '-'), (f'{phi_.name}/wet', '--')):
        if key in c:
            ax[0].plot(x, c[key]['tau'], st, label=key.replace('stock-class', 'stock motor').replace('production-speed', 'faster motor'))
            ax[1].plot(x, c[key]['cpm'], st, label=key.replace('stock-class', 'stock motor').replace('production-speed', 'faster motor'))
    ax[0].plot(x, c['stiff 70/wet']['tau'], ':', color='grey', label='held at exactly 70 /min, wet (no real motor)')
    ax[0].axhline(hi.stall_Nm, color='k', lw=0.8, ls=':'); ax[0].text(2, hi.stall_Nm * 1.02, 'stall torque, stock motor on high', fontsize=8)
    ax[0].set_ylabel('torque at the motor output shaft (N m)'); ax[1].set_ylabel('instantaneous speed (cycles/min)')
    for a in ax:
        a.set_xlabel('motor angle from park (deg)'); a.grid(alpha=0.3); a.set_xlim(0, 360); a.legend(fontsize=8)
    fig.suptitle(res['name'])
    fig.tight_layout(); fig.savefig(f'results/physics_{did}.png', dpi=80); plt.close(fig)


def validation():
    """Factory-style layout against published numbers (research/09)."""
    d = json.load(open('results/designs/stock.json'))
    model = Model(d['spec']).kinematics(1440)
    v = {}
    # friction torque at the crank, low speed, friction only (ASMO: wet below about 1 N m; half-dry 2-3 N m)
    for fr in ('wet', 'dry', 'tacky'):
        sim = simulate(model, lo, Physics(friction=fr))
        w, a = speed_profile(model, sim)
        r = model.inverse_dynamics(w, Physics(friction=fr), alpha=a)
        f = r['tau_parts']['friction']
        v[f'friction torque at crank, {fr}, low'] = {'mean_abs_Nm': float(np.abs(f).mean()), 'peak_Nm': float(np.abs(f).max()),
                                                     'total_peak_Nm': float(np.abs(r['tau']).max()), 'cpm': sim['cpm']}
    # blade-centre sliding speeds (Bodai: 0.48-0.68 m/s low, 0.93-1.24 m/s high, five cars)
    for mot in (lo, hi, plo, phi_):
        sim = simulate(model, mot, Physics(friction='wet'))
        w, a = speed_profile(model, sim)
        sp = []
        for wp in model.spec['wipers']:
            ia, ib = model.idx[wp['blade'][0]], model.idx[wp['blade'][1]]
            c1 = 0.5 * (model.X1[:, ia] + model.X1[:, ib])
            sp.append(float(np.mean(np.hypot(*c1.T) * w)))
        v[f'mean blade-centre speed, wet, {mot.name}'] = {'m_per_s': sp, 'cpm': sim['cpm']}
    return v


if __name__ == '__main__':
    t0 = time.time()
    try:
        allres = json.load(open('results/physics.json'))
    except Exception:
        allres = {}
    allres['parameters'] = {
        'arm_force_N': {'650 mm blade': 10.0, '450 mm blade': 6.5},
        'friction': {'wet': '0.6 near standstill, 0.25 sliding, +0.03 per m/s', 'dry': '1.43 near standstill, 1.1 sliding', 'tacky': '1.95 near standstill, 1.5 sliding'},
        'motors': {m.name: {'no_load_cpm': m.no_load_cpm, 'stall_Nm': m.stall_Nm, 'K': m.K, 'R': m.R, 'ratio': m.ratio, 'eta_f': m.eta_f, 'eta_b': m.eta_b,
                            'J_armature': m.J_armature, 'volts': m.volts} for m in MOTORS},
        'production_speed_gear_factor': gear_k, 'pin_mu': Physics().pin_mu, 'rake_deg': Physics().rake_deg,
        'aero': {'drag_N_650_blade_across_flow_160kmh': 0.5 * 1.225 * 44.4 ** 2 * Physics().cd_h * 0.65,
                 'lift_N_same': 0.5 * 1.225 * 44.4 ** 2 * Physics().cl_h * 0.65}}
    allres['validation'] = validation()
    print('validation done %.0fs' % (time.time() - t0), flush=True)
    allres.setdefault('designs', {})
    for did in ids:
        phys = Physics()
        res, model, seg = analyse(did, phys)
        res2, model2, seg2 = analyse(did, replace(phys, seg_kg_per_m=seg))      # again with the sized rods
        res2['sizing_pass_1_moving_mass_kg'] = res['moving_mass_kg']
        allres['designs'][did] = res2
        figure(did, res2)
        json.dump(allres, open('results/physics.json', 'w'), indent=1)
        m = res2['motor']
        print(did, 'mass %.2f kg' % res2['moving_mass_kg'],
              '| stock high wet %s dry %s | faster high wet %s' % tuple(('STALL' if m[k].get('stalled') else '%.0f/min %.1f N m' % (m[k]['cpm'], m[k]['tau_peak']))
                                                                      for k in (f'{hi.name}/wet', f'{hi.name}/dry', f'{phi_.name}/wet')),
              '| joint max %.0f N, stall %.0f N' % (max(res2['joints_peak_N'].values()), max(res2['blocked']['joints_peak_N'].values())),
              '| %.0fs' % (time.time() - t0), flush=True)
    # summary figure
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ds = [i for i in ORDER if i in allres['designs']]
    xs = np.arange(len(ds))
    for k, (key, lab) in enumerate(((f'{hi.name}/wet', 'stock motor, high, wet'), (f'{hi.name}/dry', 'stock motor, high, dry'), (f'{phi_.name}/wet', 'faster motor, high, wet'))):
        vals = [allres['designs'][i]['motor'].get(key, {}).get('cpm', 0) for i in ds]
        ax.bar(xs + (k - 1) * 0.27, vals, 0.27, label=lab)
    ax.axhline(45, color='k', ls=':', lw=1); ax.text(-0.4, 46, 'FMVSS 104 minimum on high', fontsize=8)
    ax.set_xticks(xs); ax.set_xticklabels([NAMES[i] for i in ds], rotation=20, ha='right', fontsize=8)
    ax.set_ylabel('wipes per minute achieved'); ax.legend(fontsize=8); ax.grid(alpha=0.3, axis='y')
    fig.tight_layout(); fig.savefig('results/physics_summary.png', dpi=80)
    print('done %.0fs' % (time.time() - t0))
