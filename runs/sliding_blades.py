"""Upper bound for two blades that stay upright and slide sideways, parked at the two side edges.

Each blade keeps a fixed orientation (upright, or leaning to match its pillar) and its centre
moves along a horizontal line on the flattened glass, as an ideal straight-line or pantograph
drive would make it.  Nothing about how the motion is produced is modelled: this is the most
such a layout could wipe.  Two ways of sharing the middle are tried:
  together - both blades go in and out at the same time and must stay 30 mm apart (20 mm wide
             blades with 10 mm of air), so each covers about its own half;
  in turn  - one blade crosses while the other waits at its edge, so each may travel until it
             is 30 mm from the other's parked position.
Writes results/sliding_blades.json and results/sliding_blades.png.
"""
import json, math, itertools, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from wipersim.windshield import Windshield
from wipersim.evaluate import _bilinear

ws = Windshield(); g = ws.make_grid(6.0, pad=40.0)
U, V = g.U, g.V
W = g.w * g.dlo; DLO = W.sum()
EDGE = 12.0          # blade centreline at least this far inside the glass edge (same rule as the rig)
GAP = 30.0           # centreline distance between the blades (20 mm wide + 10 mm air)


def inside(cx, vc, d, L, side_margin=EDGE):
    """True if the whole blade with centre (cx, vc) and direction d is at least EDGE inside the glass."""
    for s in np.linspace(-L / 2, L / 2, 15):
        x, y = cx + s * d[0], vc + s * d[1]
        if _bilinear(g.sdf_glass, g.u0, g.v0, g.h, x, y, -1e6) < side_margin:
            return False
    return True


def park_x(vc, d, L, side):
    """Outermost centre position (toward side = -1 driver / +1 passenger) that keeps the blade on the glass."""
    xs = np.arange(0.0, 760.0, 2.0) * side
    ok = [x for x in xs if inside(x, vc, d, L)]
    return max(ok, key=lambda x: abs(x)) if ok else None


def band(vc, d, L, x0, x1):
    """Mask of grid points swept by the blade while its centre moves from x0 to x1."""
    s = (V - vc) / d[1]
    x = U - s * d[0]
    lo, hi = min(x0, x1), max(x0, x1)
    return (np.abs(s) <= L / 2) & (x >= lo) & (x <= hi)


_S41 = np.linspace(-0.5, 0.5, 41)


def seg_dist(c1, d1, L1, c2, d2, L2):
    P = np.asarray(c1)[None, :] + (_S41 * L1)[:, None] * np.asarray(d1)[None, :]
    Q = np.asarray(c2)[None, :] + (_S41 * L2)[:, None] * np.asarray(d2)[None, :]
    return float(np.sqrt(((P[:, None, :] - Q[None, :, :]) ** 2).sum(-1)).min())


def best(mode):
    out = None
    tilts = np.arange(-12, 12.1, 3.0)
    heights = np.arange(250, 800, 50.0)
    cand = {}
    for side, L in ((-1, 650.0), (1, 450.0)):
        lst = []
        for a in tilts:
            d = (math.sin(math.radians(a)), math.cos(math.radians(a)))
            for vc in heights:
                xp = park_x(vc, d, L, side)
                if xp is None:
                    continue
                lst.append((a, vc, d, xp))
        cand[side] = lst
    for (aD, vD, dD, xD), (aP, vP, dP, xP) in itertools.product(cand[-1], cand[1]):
        # how far in each blade can go
        if mode == 'together':
            # both reach the middle at the same moment: largest symmetric-ish split keeping GAP
            lo, hi = xD, xP
            best_split = None
            for mid in np.arange(-150, 151, 50.0):
                xd, xpp = mid - 0.5 * GAP - 20, mid + 0.5 * GAP + 20
                # shrink until clear
                for k in range(60):
                    if seg_dist((xd, vD), dD, 650, (xpp, vP), dP, 450) >= GAP:
                        break
                    xd -= 5; xpp += 5
                cov = (W * (band(vD, dD, 650, xD, xd) | band(vP, dP, 450, xP, xpp))).sum() / DLO
                if best_split is None or cov > best_split[0]:
                    best_split = (cov, xd, xpp)
            cov, xd, xpp = best_split
        else:
            # in turn: each travels until GAP from the other's parked blade
            xd = xP
            while xd > xD and seg_dist((xd, vD), dD, 650, (xP, vP), dP, 450) < GAP:
                xd -= 10
            xpp = xD
            while xpp < xP and seg_dist((xpp, vP), dP, 450, (xD, vD), dD, 650) < GAP:
                xpp += 10
            cov = (W * (band(vD, dD, 650, xD, xd) | band(vP, dP, 450, xP, xpp))).sum() / DLO
        if out is None or cov > out['cov']:
            out = {'cov': float(cov), 'driver': {'tilt_deg': float(aD), 'centre_height_mm': float(vD), 'park_x': float(xD), 'inner_x': float(xd)},
                   'passenger': {'tilt_deg': float(aP), 'centre_height_mm': float(vP), 'park_x': float(xP), 'inner_x': float(xpp)}}
    return out


if __name__ == '__main__':
    res = {m: best(m) for m in ('together', 'in turn')}
    for m, r in res.items():
        print(m, json.dumps(r))
    json.dump(res, open('results/sliding_blades.json', 'w'), indent=1)
    fig, axs = plt.subplots(1, 2, figsize=(14, 5.2))
    for ax, (m, r) in zip(axs, res.items()):
        img = np.ones(U.shape + (3,))
        img[g.glass] = (0.25, 0.27, 0.3)
        img[g.dlo] = (0.85, 0.25, 0.22)
        dD = (math.sin(math.radians(r['driver']['tilt_deg'])), math.cos(math.radians(r['driver']['tilt_deg'])))
        dP = (math.sin(math.radians(r['passenger']['tilt_deg'])), math.cos(math.radians(r['passenger']['tilt_deg'])))
        bD = band(r['driver']['centre_height_mm'], dD, 650, r['driver']['park_x'], r['driver']['inner_x']) & g.glass
        bP = band(r['passenger']['centre_height_mm'], dP, 450, r['passenger']['park_x'], r['passenger']['inner_x']) & g.glass
        img[bD] = (0.42, 0.62, 0.95); img[bP] = (0.98, 0.65, 0.3); img[bD & bP] = (0.6, 0.45, 0.8)
        ax.imshow(img, origin='lower', extent=[g.u0, g.u0 + g.nu * g.h, g.v0, g.v0 + g.nv * g.h])
        for side, L, d in (('driver', 650, dD), ('passenger', 450, dP)):
            c = (r[side]['park_x'], r[side]['centre_height_mm'])
            ax.plot([c[0] - L / 2 * d[0], c[0] + L / 2 * d[0]], [c[1] - L / 2 * d[1], c[1] + L / 2 * d[1]], 'k', lw=4)
        ax.set_title(f"{'Both blades to the middle together' if m == 'together' else 'Blades cross one at a time'}: {100 * r['cov']:.1f}% of the see-through area")
        ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout(); fig.savefig('results/sliding_blades.png', dpi=80)
