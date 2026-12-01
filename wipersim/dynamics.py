"""Forces in a wiper mechanism over one motor revolution: inverse dynamics, energy cross-check,
motor and worm-gear forward dynamics, and strength sizing of the links.

Model
-----
* Every mechanism is planar, on the flat development of the glass (the same chart the
  kinematics use).  Bodies are rigid; joints are frictionless pins unless ``pin_mu`` > 0;
  the cam drives its follower through one contact force along the common normal.
* Bodies are found from the mechanism spec: crank pins on one motor centre form the motor
  body, each two-bar joint creates two links, rigid points join the body of their frame.
* Loads on the moving parts:
    - inertia of every body (mass and moment of inertia from slender members, point masses
      for joint hardware and arm heads, a disc for the cam);
    - blade friction, distributed along each blade: at each of ``blade_samples`` points the
      force is mu(|v|) * q * ds against the local sliding velocity, with q the arm force per
      metre of blade (minus aerodynamic lift); mu depends on sliding speed (and, wet, on load);
    - gravity, the component of g along the glass (rake ``rake_deg`` from horizontal);
    - aerodynamic drag of the blades, along the airflow up the glass, proportional to the
      blade length seen across the flow.
* Motor torque is found twice: from Newton-Euler equations of every body (which also give
  every joint force and the cam contact force) and from the energy balance
      tau * omega = d(kinetic energy)/dt - (power of the external loads),
  computed from the generalised inertia J(phi).  The two must agree.

Units: SI throughout (positions converted from mm).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

import numpy as np

from .linkage import compile_spec, solve_points

RHO_AIR = 1.225
G = 9.81


# ------------------------------------------------------------------------------------------------
# friction of rubber on glass
# ------------------------------------------------------------------------------------------------
def mu_dooner_dry(v, fn=None):
    """Dry glass, identified from motor current on a real wiper system (Dooner 2016, Table 5-9).
    Steady value 2.31 above about 40 mm/s.  Effective: it also absorbs the system's other losses."""
    vm = np.asarray(v) * 1000.0
    return 0.3186 * np.tanh(0.1238 * vm) + 1.996 * np.tanh(19.96 * vm)


def mu_dooner_wet(v, fn=0.0):
    """Wet glass, identified on the same system (Dooner 2016, Table 5-9): Stribeck rise and fall
    below about 300 mm/s, steady 0.68 falling slowly with speed and normal load.
    Not extrapolated below 0.15 (the identified fit was made below about 1 m/s)."""
    vm = np.asarray(v) * 1000.0
    m = (0.4454 * (np.tanh(4.454 * vm) - np.tanh(7.578e-3 * vm)) + 0.6756 * np.tanh(6.756 * vm)
         - 2.795e-4 * vm - 3.456e-3 * np.asarray(fn))
    return np.maximum(m, 0.15 * np.tanh(6.756 * vm))


def mu_lit_dry(v, fn=None):
    """Dry glass, central curve of the tribology measurements collected by Dooner 2016 (Table 4-1,
    'Friction1', from Bodai, Fujii and Deleau): rises to 1.0 by about 20 mm/s and stays there."""
    vm = np.asarray(v) * 1000.0
    return 0.25 * np.tanh(0.1 * vm) + 0.75 * np.tanh(7.5 * vm)


def mu_constant(value):
    def f(v, fn=None):
        return value * np.tanh(np.asarray(v) * 1000.0 * 7.5)
    return f


def mu_curve(kinetic, start, v_start=0.02, slope=0.0):
    """Friction coefficient that starts at ``start`` near standstill (static friction and the lip
    flipping over at reversal), falls to ``kinetic`` over about v_start (m/s), and changes by
    ``slope`` per m/s above that.  Regularised to zero at zero speed over 2 mm/s."""
    def f(v, fn=None):
        v = np.abs(np.asarray(v, float))
        return (kinetic + slope * v + (start - kinetic) * np.exp(-v / v_start)) * np.tanh(v / 0.002)
    return f


# research/09_forces_and_physical_parameters.md, A7 and Part I: wet 0.6 below 10 mm/s falling to 0.25,
# rising slowly at blade-tip speeds; dry 1.1 (static/kinetic 1.3 at reversal); tacky 1.5 (sizing case).
mu_wet = mu_curve(0.25, 0.60, 0.02, 0.03)
mu_dry = mu_curve(1.10, 1.43, 0.02, 0.0)
mu_tacky = mu_curve(1.50, 1.95, 0.02, 0.0)

FRICTION = {"wet": mu_wet, "dry": mu_dry, "tacky": mu_tacky, "dooner_wet": mu_dooner_wet, "dooner_dry": mu_dooner_dry,
            "none": lambda v, fn=None: 0.0 * np.asarray(v)}


# ------------------------------------------------------------------------------------------------
# parameters
# ------------------------------------------------------------------------------------------------
@dataclass
class Physics:
    # loads
    arm_force_per_m: float = 14.0        # N per metre of blade, for blades not listed in blade_force_N
    blade_force_N: dict = field(default_factory=lambda: {650: 10.0, 450: 6.5})   # research/09 B1-B2, Part I
    friction: object = "wet"             # key of FRICTION or a function mu(v [m/s], fn [N])
    rake_deg: float = 26.0               # glass angle from horizontal (windshield model)
    gravity: bool = True
    vehicle_speed: float = 0.0           # m/s; airflow up the glass at this speed x flow_factor
    flow_factor: float = 1.0
    cd_h: float = 0.019                  # m, drag coefficient x blade height: 15 N on a 650 mm blade across the flow at 160 km/h
    cl_h: float = 0.0089                 # m, lift coefficient x blade height: 7 N on the same blade (research/09 F1-F2: 12-20 N, 4-10 N)
    blade_samples: int = 24
    # masses
    blade_kg_per_m: float = 0.29         # 650 mm about 0.19 kg, 450 mm about 0.12-0.14 kg (research/09 E1-E2)
    arm_kg_per_m: float = 0.55           # arm channel; with the head, about the 0.50 kg of 76600-TBA-A01
    arm_head_kg: float = 0.15            # cast head, spring and nut at the arm pivot
    link_kg_per_m: float = 0.27          # drive rods: steel tube 12 x 1 mm
    armlink_kg_per_m: float = 0.27       # links carried on the arm
    follower_kg_per_m: float = 0.79      # steel strip 20 x 5 mm
    crank_kg: float = 0.10
    joint_kg: float = 0.015              # ball joint or bushing, per body per joint
    roller_kg: float = 0.03
    cam_thickness: float = 0.008         # m, aluminium disc
    cam_density: float = 2700.0
    seg_kg_per_m: dict = field(default_factory=dict)   # overrides keyed by frozenset({p, q})
    # joints
    pin_mu: float = 0.15                 # pin/ball-joint friction coefficient, POM on steel (post-processed)
    pin_radius: float = 0.005            # m

    def mu(self):
        return FRICTION[self.friction] if isinstance(self.friction, str) else self.friction

    def normal_per_m(self, L):
        """Arm force per metre of blade for a blade of length L (m)."""
        for length, F in self.blade_force_N.items():
            if abs(L * 1000 - length) < 5:
                return F / L
        return self.arm_force_per_m


# ------------------------------------------------------------------------------------------------
# bodies and joints
# ------------------------------------------------------------------------------------------------
def _key(a, b):
    return frozenset((a, b))


class Model:
    """Bodies, joints and mass properties of one mechanism spec."""

    def __init__(self, spec, phys: Physics | None = None):
        self.spec = spec
        self.phys = phys or Physics()
        self.comp = compile_spec(spec)
        self.names = list(self.comp.names)
        self.idx = {n: i for i, n in enumerate(self.names)}
        self._bodies()
        self._joints()
        self._masses()

    # -- topology --------------------------------------------------------------------------------
    def _bodies(self):
        P = self.spec["points"]
        bodies = [set()]
        kinds = ["ground"]
        crank_body = {}
        self.folds = []
        self.dyad_links = []

        def find(a, b):
            c = [i for i, s in enumerate(bodies) if a in s and b in s]
            mv = [i for i in c if i != 0]
            if len(mv) > 1:
                raise ValueError(f"points {a}, {b} lie on more than one body")
            if mv:
                return mv[0]
            if c:
                return 0
            raise ValueError(f"no body holds both {a} and {b}")

        for nm in self.names:
            d = P[nm]
            t = d["type"]
            if t == "ground":
                bodies[0].add(nm)
            elif t == "crank":
                key = d["center"]
                if key not in crank_body:
                    bodies.append({d["center"]}); kinds.append("motor"); crank_body[key] = len(bodies) - 1
                bodies[crank_body[key]].add(nm)
            elif t == "dyad":
                bodies.append({d["a"], nm}); kinds.append("link"); self.dyad_links.append((d["a"], nm))
                bodies.append({d["b"], nm}); kinds.append("link"); self.dyad_links.append((d["b"], nm))
            elif t == "rigid":
                bodies[find(d["a"], d["b"])].add(nm)
            elif t == "fold":
                bodies.append({d["center"], nm}); kinds.append("fold")
                self.folds.append((len(bodies) - 1, find(d["a"], d["b"]), nm))
            else:
                raise NotImplementedError(f"dynamics of '{t}' points is not modelled")
        if len(crank_body) != 1:
            raise ValueError("expected exactly one motor centre")
        self.bodies, self.kinds = bodies, kinds
        self.motor = list(crank_body.values())[0]
        self.motor_center = list(crank_body.keys())[0]
        self.find = find
        cam = self.spec.get("meta", {}).get("cam")
        self.cam = None
        if cam:
            fb = [b for b, ref, nm in self.folds if cam["roller"] in bodies[b]]
            if len(fb) != 1:
                raise ValueError("cam roller must sit on the follower")
            self.cam = {"follower": fb[0], "roller": cam["roller"], "dir": float(cam.get("dir", 1.0)),
                        "roller_r": float(cam.get("roller_r", 13.0)) / 1000.0}
        self.body_names = self._name_bodies()

    def _name_bodies(self):
        out = []
        blades = {}
        for w in self.spec["wipers"]:
            blades[w["blade"][0]] = w
        for i, s in enumerate(self.bodies):
            if i == 0:
                out.append("ground"); continue
            if i == self.motor:
                out.append("motor crank" + (" and cam" if self.cam else "")); continue
            if self.cam and i == self.cam["follower"]:
                out.append("cam follower"); continue
            w = [blades[p] for p in s if p in blades]
            if w:
                out.append(f"arm carrying the {w[0].get('blade_len', 0):.0f} mm blade"); continue
            pts = sorted(p for p in s if sum(p in b for b in self.bodies) > 1)
            out.append("link " + "-".join(pts))
        return out

    def _joints(self):
        self.joints = []          # (point, [bodies]) with ground first if present
        allpts = set().union(*self.bodies[1:])
        for p in sorted(allpts, key=lambda n: self.idx[n]):
            bs = [i for i, s in enumerate(self.bodies) if p in s]
            if len(bs) >= 2:
                self.joints.append((p, bs))
        self.nmov = len(self.bodies) - 1

    # -- mass properties -------------------------------------------------------------------------
    def _masses(self):
        ph = self.phys
        role = {}
        for w in self.spec["wipers"]:
            role[_key(*w["blade"])] = ("blade", ph.blade_kg_per_m)
            for s in w.get("body", []):
                role.setdefault(_key(*s), ("arm", ph.arm_kg_per_m))
            for s in w.get("stack", []):
                role.setdefault(_key(*s), ("armlink", ph.armlink_kg_per_m))
        for s in self.spec.get("drive_links", []):
            role.setdefault(_key(*s), ("drive", ph.link_kg_per_m))
        for a, b in self.dyad_links:
            role.setdefault(_key(a, b), ("link", ph.link_kg_per_m))
        for fb, ref, nm in self.folds:
            c = self.spec["points"][nm]["center"]
            role.setdefault(_key(c, nm), ("follower", ph.follower_kg_per_m))
        members = []
        for k, (r, dens) in role.items():
            a, b = tuple(k)
            try:
                body = self.find(a, b)
            except ValueError:
                continue
            if body == 0:
                continue
            if body == self.motor:
                r, dens = "crank", None
            if self.cam and body == self.cam["follower"]:
                r, dens = "follower", ph.follower_kg_per_m
            dens = ph.seg_kg_per_m.get(k, dens)
            members.append({"body": body, "a": a, "b": b, "role": r, "kg_per_m": dens})
        # cranks: fixed mass spread over the crank arms
        cr = [m for m in members if m["role"] == "crank"]
        self.point_masses = []
        for m in cr:
            m["kg"] = ph.crank_kg / max(1, len(cr))
        for p, bs in self.joints:
            for b in bs:
                if b != 0:
                    self.point_masses.append((b, p, ph.joint_kg))
        for w in self.spec["wipers"]:
            for s in w.get("body", []):
                for p in s:
                    if p in self.bodies[0]:
                        self.point_masses.append((self.find(*s), p, ph.arm_head_kg))
        if self.cam:
            self.point_masses.append((self.cam["follower"], self.cam["roller"], ph.roller_kg))
        self.members = members
        self.disc = None
        if self.cam:
            pitch = np.asarray(self.spec["meta"]["cam"]["pitch"], float) / 1000.0
            rd = np.hypot(pitch[:, 0], pitch[:, 1]).max() + self.cam["roller_r"] + 0.010
            m = math.pi * rd ** 2 * ph.cam_thickness * ph.cam_density
            self.disc = {"body": self.motor, "mass": m, "I": 0.5 * m * rd ** 2, "radius": rd}

    def body_mass(self):
        """Mass (kg) of every body."""
        out = np.zeros(len(self.bodies))
        for m in self.members:
            out[m["body"]] += m.get("kg", 0.0) if m["role"] == "crank" else 0.0
        return out

    # -- kinematics ------------------------------------------------------------------------------
    def kinematics(self, n=1440):
        phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
        pts, ok, deficit, trans = solve_points(self.comp.ops, self.comp.par, phis + self.comp.park_phi, self.comp.aux)
        if not ok.all():
            raise ValueError("mechanism does not assemble over the whole revolution")
        X = pts / 1000.0
        self.n = n
        self.phis = phis
        self.X = X
        self.X1 = ddphi(X, 1)
        self.X2 = ddphi(X, 2)
        self._mass_kin()
        return self

    def _mass_kin(self):
        """Body mass, centre of mass and its derivatives, inertia and angle derivatives."""
        nb = len(self.bodies)
        n = self.n
        mass = np.zeros(nb)
        mc = np.zeros((nb, 3, n, 2))            # sum of m * position (and derivatives)
        self.member_geo = []
        for m in self.members:
            ia, ib = self.idx[m["a"]], self.idx[m["b"]]
            L = float(np.hypot(*(self.X[0, ib] - self.X[0, ia])))
            kg = m["kg"] if m["role"] == "crank" else m["kg_per_m"] * L
            m["mass"] = kg
            m["L"] = L
            mass[m["body"]] += kg
            for k, A in enumerate((self.X, self.X1, self.X2)):
                mc[m["body"], k] += kg * 0.5 * (A[:, ia] + A[:, ib])
        for b, p, kg in self.point_masses:
            ip = self.idx[p]
            mass[b] += kg
            for k, A in enumerate((self.X, self.X1, self.X2)):
                mc[b, k] += kg * A[:, ip]
        if self.disc:
            b = self.disc["body"]; ip = self.idx[self.motor_center]
            mass[b] += self.disc["mass"]
            for k, A in enumerate((self.X, self.X1, self.X2)):
                mc[b, k] += self.disc["mass"] * A[:, ip]
        self.mass = mass
        cm = np.zeros((nb, 3, n, 2))
        for b in range(1, nb):
            if mass[b] > 0:
                cm[b] = mc[b] / mass[b]
            else:                                     # massless body: any reference point
                p = sorted(self.bodies[b], key=lambda q: self.idx[q])[0]
                cm[b] = np.stack([self.X[:, self.idx[p]], self.X1[:, self.idx[p]], self.X2[:, self.idx[p]]])
        self.cm = cm
        # angle of each body from its two most distant points
        th = np.zeros((nb, 3, n))
        self.ref_pair = {}
        for b in range(1, nb):
            pts = sorted(self.bodies[b], key=lambda q: self.idx[q])
            best = None
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    d = np.hypot(*(self.X[0, self.idx[pts[j]]] - self.X[0, self.idx[pts[i]]]))
                    if best is None or d > best[0]:
                        best = (d, pts[i], pts[j])
            ia, ib = self.idx[best[1]], self.idx[best[2]]
            dv = self.X[:, ib] - self.X[:, ia]
            t = np.unwrap(np.arctan2(dv[:, 1], dv[:, 0]))
            turns = 2 * np.pi * np.round((t[-1] - t[0]) / (2 * np.pi))     # full turns per revolution (motor: one)
            per = t - turns * self.phis / (2 * np.pi)
            th[b, 0] = t
            th[b, 1] = ddphi(per, 1) + turns / (2 * np.pi)
            th[b, 2] = ddphi(per, 2)
            self.ref_pair[b] = (best[1], best[2])
        self.th = th
        # moment of inertia about the centre of mass (checked constant: rigid bodies)
        I = np.zeros(nb)
        rig = 0.0
        for b in range(1, nb):
            Ib = np.zeros(n)
            for m in self.members:
                if m["body"] != b:
                    continue
                ia, ib = self.idx[m["a"]], self.idx[m["b"]]
                mid = 0.5 * (self.X[:, ia] + self.X[:, ib])
                Ib += m["mass"] * (m["L"] ** 2 / 12.0 + ((mid - cm[b, 0]) ** 2).sum(1))
            for bb, p, kg in self.point_masses:
                if bb == b:
                    Ib += kg * ((self.X[:, self.idx[p]] - cm[b, 0]) ** 2).sum(1)
            if self.disc and self.disc["body"] == b:
                Ib += self.disc["I"] + self.disc["mass"] * ((self.X[:, self.idx[self.motor_center]] - cm[b, 0]) ** 2).sum(1)
            I[b] = Ib.mean()
            if Ib.mean() > 0:
                rig = max(rig, float((Ib.max() - Ib.min()) / Ib.mean()))
        self.I = I
        self.rigidity_error = rig

    # -- generalised inertia ---------------------------------------------------------------------
    def J(self):
        """J(phi) = sum m |d cm / d phi|^2 + I (d theta / d phi)^2, and dJ/dphi."""
        J = np.zeros(self.n)
        dJ = np.zeros(self.n)
        for b in range(1, len(self.bodies)):
            c1, c2 = self.cm[b, 1], self.cm[b, 2]
            t1, t2 = self.th[b, 1], self.th[b, 2]
            J += self.mass[b] * (c1 ** 2).sum(1) + self.I[b] * t1 ** 2
            dJ += 2 * self.mass[b] * (c1 * c2).sum(1) + 2 * self.I[b] * t1 * t2
        return J, dJ

    # -- external loads --------------------------------------------------------------------------
    def blade_samples(self):
        """Positions and position-derivatives of points along each blade, with their length."""
        out = []
        ns = self.phys.blade_samples
        for w in self.spec["wipers"]:
            ia, ib = self.idx[w["blade"][0]], self.idx[w["blade"][1]]
            body = self.find(*w["blade"])
            t = (np.arange(ns) + 0.5) / ns
            P = (1 - t)[None, :, None] * self.X[:, ia][:, None, :] + t[None, :, None] * self.X[:, ib][:, None, :]
            P1 = (1 - t)[None, :, None] * self.X1[:, ia][:, None, :] + t[None, :, None] * self.X1[:, ib][:, None, :]
            L = float(np.hypot(*(self.X[0, ib] - self.X[0, ia])))
            out.append({"body": body, "P": P, "P1": P1, "ds": L / ns, "L": L, "name": w["name"]})
        return out

    def loads(self, omega, phys: Physics | None = None, P1=None):
        """External force (N) and moment about the body centre of mass (N m) on every body, the
        generalised force Q = sum F . dx/dphi (N m), lift-off flags and component powers."""
        ph = phys or self.phys
        nb = len(self.bodies); n = self.n
        F = np.zeros((nb, n, 2)); M = np.zeros((nb, n))
        Q = {"friction": np.zeros(n), "gravity": np.zeros(n), "aero": np.zeros(n)}
        mu = ph.mu()
        U = ph.vehicle_speed * ph.flow_factor
        qdyn = 0.5 * RHO_AIR * U * U
        liftoff = []
        for bs in self.blade_samples():
            b = bs["body"]
            d = bs["P"][:, -1] - bs["P"][:, 0]
            s_hat = d / np.hypot(d[:, 0], d[:, 1])[:, None]
            across = np.abs(s_hat[:, 0])                     # blade length seen across the upward flow
            lift = qdyn * ph.cl_h * across                    # N per metre
            drag = qdyn * ph.cd_h * across
            q0 = ph.normal_per_m(bs["L"])
            q = np.maximum(q0 - lift, 0.0)
            liftoff.append(float((lift >= q0).mean()))
            v = bs["P1"] * np.reshape(omega, (-1, 1, 1))       # (n, ns, 2); omega scalar or per sample
            sp = np.hypot(v[..., 0], v[..., 1])
            fn = (q * bs["L"])[:, None]
            m = mu(sp, fn)
            vhat = v / np.maximum(sp, 1e-12)[..., None]
            f = -(m * q[:, None] * bs["ds"])[..., None] * vhat          # friction force per sample
            fa = np.zeros_like(f); fa[..., 1] = (drag * bs["ds"])[:, None]   # drag up the glass
            for comp, ff in (("friction", f), ("aero", fa)):
                F[b] += ff.sum(1)
                r = bs["P"] - self.cm[b, 0][:, None, :]
                M[b] += (r[..., 0] * ff[..., 1] - r[..., 1] * ff[..., 0]).sum(1)
                Q[comp] += (ff * bs["P1"]).sum((1, 2))
        if ph.gravity:
            gv = np.array([0.0, -G * math.sin(math.radians(ph.rake_deg))])
            for b in range(1, nb):
                F[b] += self.mass[b] * gv
                Q["gravity"] += self.mass[b] * (self.cm[b, 1] @ gv)
        return F, M, Q, liftoff

    # -- Newton-Euler -----------------------------------------------------------------------------
    def inverse_dynamics(self, omega, phys: Physics | None = None, alpha=0.0, ext=None):
        """Motor torque and every joint force at constant motor speed omega (rad/s), or with motor
        acceleration alpha (both scalars or arrays over the revolution).  ``ext`` is a list of
        extra point loads (body, point positions (n, 2) in m, force (n, 2) in N, dx/dphi (n, 2)).
        Returns a dict of arrays over the revolution."""
        ph = phys or self.phys
        n = self.n
        Fe, Me, Q, liftoff = self.loads(omega, ph)
        if ext:
            Q["external"] = np.zeros(n)
            for b, P, Fx, P1 in ext:
                Fe[b] += Fx
                r = P - self.cm[b, 0]
                Me[b] += r[:, 0] * Fx[:, 1] - r[:, 1] * Fx[:, 0]
                Q["external"] += (Fx * P1).sum(1)
        nb = len(self.bodies)
        # unknowns
        cols = []          # (kind, joint index or None, body, component)
        for j, (p, bs) in enumerate(self.joints):
            mv = [b for b in bs if b != 0]
            sel = mv if 0 in bs else mv[1:]
            for b in sel:
                cols += [("pin", j, b, 0), ("pin", j, b, 1)]
        cols.append(("motor", None, self.motor, 0))
        extra = []
        if self.cam:
            cols.append(("cam", None, self.cam["follower"], 0))
        else:
            for fb, ref, nm in self.folds:
                cols.append(("fold", None, fb, ref))
        nu = len(cols)
        neq = 3 * (nb - 1)
        row = {b: 3 * (b - 1) for b in range(1, nb)}
        sol = np.zeros((n, nu))
        resid = np.zeros(n)
        # cam normal from the relative velocity of the roller centre against the cam
        if self.cam:
            iR = self.idx[self.cam["roller"]]; iM = self.idx[self.motor_center]
            w = self.cam["dir"]
            rel = self.X1[:, iR] - w * np.stack([-(self.X[:, iR, 1] - self.X[:, iM, 1]), self.X[:, iR, 0] - self.X[:, iM, 0]], 1)
            tn = rel / np.hypot(rel[:, 0], rel[:, 1])[:, None]
            cam_n = np.stack([-tn[:, 1], tn[:, 0]], 1)
        acc = {}
        w2 = np.broadcast_to(np.asarray(omega, float) ** 2, (n,))
        al = np.broadcast_to(np.asarray(alpha, float), (n,))
        for b in range(1, nb):
            acc[b] = (self.cm[b, 2] * w2[:, None] + self.cm[b, 1] * al[:, None], self.th[b, 2] * w2 + self.th[b, 1] * al)
        for i in range(n):
            A = np.zeros((neq, nu))
            rhs = np.zeros(neq)
            for b in range(1, nb):
                r0 = row[b]
                acm, ath = acc[b][0][i], acc[b][1][i]
                rhs[r0:r0 + 2] = self.mass[b] * acm - Fe[b, i]
                rhs[r0 + 2] = self.I[b] * ath - Me[b, i]
            cmx = self.cm[:, 0, i]
            for k, (kind, j, b, c) in enumerate(cols):
                if kind == "pin":
                    p, bs = self.joints[j]
                    rp = self.X[i, self.idx[p]]
                    e = np.zeros(2); e[c] = 1.0
                    self._add_force(A, row, b, k, e, rp - cmx[b])
                    if 0 not in bs:
                        b0 = [q for q in bs if q != 0][0]
                        self._add_force(A, row, b0, k, -e, rp - cmx[b0])
                elif kind == "motor":
                    A[row[b] + 2, k] += 1.0
                elif kind == "cam":
                    rp = self.X[i, self.idx[self.cam["roller"]]]
                    e = cam_n[i]
                    self._add_force(A, row, b, k, e, rp - cmx[b])
                    self._add_force(A, row, self.motor, k, -e, rp - cmx[self.motor])
                elif kind == "fold":
                    A[row[b] + 2, k] += 1.0
                    if c != 0:
                        A[row[c] + 2, k] -= 1.0
            x, res, rank, sv = np.linalg.lstsq(A, rhs, rcond=None)
            sol[i] = x
            resid[i] = float(np.abs(A @ x - rhs).max())
            if rank < nu:
                resid[i] = max(resid[i], 1e9)
        out = {"phis": self.phis, "omega": omega, "cols": cols, "sol": sol, "resid": resid, "Q": Q, "liftoff": liftoff}
        k = [i for i, c in enumerate(cols) if c[0] == "motor"][0]
        # torque in the motor's own turning direction (a mirrored mechanism turns clockwise)
        self.motor_dir = float(np.sign(self.th[self.motor, 1].mean()))
        out["tau"] = sol[:, k] * self.motor_dir
        if self.cam:
            out["cam_force"] = sol[:, [i for i, c in enumerate(cols) if c[0] == "cam"][0]]
            out["cam_normal"] = cam_n
        # joint forces: force each body receives at each joint
        jf = {}
        for kk, (kind, j, b, c) in enumerate(cols):
            if kind == "pin":
                jf.setdefault((j, b), np.zeros((n, 2)))[:, c] = sol[:, kk]
        for j, (p, bs) in enumerate(self.joints):
            if 0 not in bs:
                mv = [q for q in bs if q != 0]
                tot = sum(jf[(j, q)] for q in mv[1:])
                jf[(j, mv[0])] = -tot
        out["joint_force"] = jf
        out["joint_mag"] = np.array([np.max([np.hypot(*jf[(j, b)].T) for b in bs if b != 0], axis=0) for j, (p, bs) in enumerate(self.joints)])
        # pin friction (post-processed): power lost in each joint, as extra motor torque
        if ph.pin_mu > 0:
            loss = np.zeros(n)
            for j, (p, bs) in enumerate(self.joints):
                mv = [q for q in bs if q != 0]
                w_rel = max((np.abs(self.th[a, 1] - (self.th[c, 1] if c != 0 else 0)) for a in mv for c in bs if c != a), key=lambda v: v.max())
                loss += ph.pin_mu * ph.pin_radius * out["joint_mag"][j] * w_rel
            out["tau_pin"] = loss
            out["tau"] = out["tau"] + out["tau_pin"]
        # energy method: tau = J phi'' + 1/2 J' omega^2 - Q
        Jv, dJ = self.J()
        out["J"] = Jv
        out["tau_energy"] = Jv * al + 0.5 * dJ * w2 - sum(Q.values()) + (out.get("tau_pin", 0.0))
        out["tau_parts"] = {"inertia": Jv * al + 0.5 * dJ * w2, "friction": -Q["friction"], "gravity": -Q["gravity"], "aero": -Q["aero"]}
        if ph.pin_mu > 0:
            out["tau_parts"]["pin friction"] = out["tau_pin"]
        return out

    @staticmethod
    def _add_force(A, row, b, k, e, r):
        if b == 0:
            return
        r0 = row[b]
        A[r0, k] += e[0]
        A[r0 + 1, k] += e[1]
        A[r0 + 2, k] += r[0] * e[1] - r[1] * e[0]

    # -- link forces -----------------------------------------------------------------------------
    def two_force_links(self, res):
        """Binary links (two joints, no other load points): axial force (tension positive)."""
        out = []
        for b in range(1, len(self.bodies)):
            if b == self.motor or (self.cam and b == self.cam["follower"]):
                continue
            js = [j for j, (p, bs) in enumerate(self.joints) if b in bs]
            if len(js) != 2 or any(p in self.bodies[b] for w in self.spec["wipers"] for p in w["blade"]):
                continue
            pa, pb = self.joints[js[0]][0], self.joints[js[1]][0]
            A = self.X[:, self.idx[pa]]; B = self.X[:, self.idx[pb]]
            L = np.hypot(*(B - A).T)
            u = (A - B) / L[:, None]
            fa = res["joint_force"][(js[0], b)]
            fb = res["joint_force"][(js[1], b)]
            T = 0.5 * ((fa * u).sum(1) - (fb * u).sum(1))
            out.append({"body": b, "a": pa, "b": pb, "L": float(L.mean()), "axial": T,
                        "name": f"{pa}-{pb}", "mass": float(self.mass[b])})
        return out


def ddphi(f, order=1):
    """Spectral derivative over one revolution (uniform samples along axis 0)."""
    n = f.shape[0]
    k = np.fft.fftfreq(n, d=1.0 / n).reshape((-1,) + (1,) * (f.ndim - 1))
    if order == 1:
        k = k.copy(); k[n // 2] = 0.0 if n % 2 == 0 else k[n // 2]
    return np.fft.ifft((1j * k) ** order * np.fft.fft(f, axis=0), axis=0).real


# ------------------------------------------------------------------------------------------------
# motor, worm gear and forward dynamics
# ------------------------------------------------------------------------------------------------
@dataclass
class Motor:
    """Permanent-magnet DC wiper motor with a worm gear, described at the output shaft.

    no_load_cpm: output speed (cycles = output revolutions per minute) with nothing attached,
    stall_Nm: output torque with the output held, both at ``volts``.  From these and the gear
    ratio the motor constant and resistance follow:  K = V / (N w0),  R = eta_f N K V / T_stall.
    The worm gear passes torque with efficiency eta_f when the motor drives and eta_b when the
    load drives the motor (eta_b > 0: not self-locking).  The armature inertia is reflected to
    the output as J_a N^2.
    """
    name: str = "stock-class, high"
    no_load_cpm: float = 63.0            # Bosch CEP 12 V: about 56 rpm, scaled to 13.5 V (research/09 C1)
    stall_Nm: float = 25.9               # Bosch CEP: 23 N m at 12 V on high, scaled to 13.5 V
    ratio: float = 63.0
    eta_f: float = 0.50                  # worm gear, motor driving (research/09 C5, Part I)
    eta_b: float = 0.10                  # worm gear, load driving the motor (near self-locking)
    J_armature: float = 5.5e-5           # kg m2 (Dooner 2016, weighed armature)
    volts: float = 13.5

    @property
    def K(self):
        return self.volts / (self.ratio * self.no_load_cpm * 2 * math.pi / 60.0)

    @property
    def R(self):
        return self.eta_f * self.ratio * self.K * self.volts / self.stall_Nm

    def torque_em(self, w_out):
        """Electromagnetic torque on the armature (N m) and current (A) at output speed w_out."""
        I = (self.volts - self.K * self.ratio * w_out) / self.R
        return self.K * I, I


class LoadTable:
    """J(phi), dJ/dphi and the generalised external force Q(phi, omega) on a grid, for fast
    evaluation inside a time integration."""

    def __init__(self, model: Model, phys: Physics | None = None, pin_loss=None):
        ph = phys or model.phys
        self.m = model
        self.pin_loss = pin_loss                              # resisting torque from joint friction, per phi sample
        self.ph = ph
        self.n = model.n
        self.J, self.dJ = model.J()
        Fe, Me, Q, lo = model.loads(1.0, replace(ph, friction="none"))
        self.Qfix = Q["gravity"] + Q["aero"]                 # independent of speed
        self.liftoff = lo
        self.samples = []
        U = ph.vehicle_speed * ph.flow_factor
        qdyn = 0.5 * RHO_AIR * U * U
        for bs in model.blade_samples():
            d = bs["P"][:, -1] - bs["P"][:, 0]
            across = np.abs(d[:, 0]) / np.hypot(d[:, 0], d[:, 1])
            q = np.maximum(ph.normal_per_m(bs["L"]) - qdyn * ph.cl_h * across, 0.0)
            sp = np.hypot(bs["P1"][..., 0], bs["P1"][..., 1])          # |dx/dphi| (m/rad)
            self.samples.append((q, sp, bs["ds"], bs["L"]))
        self.mu = ph.mu()

    def at(self, phi, w):
        x = (phi % (2 * np.pi)) / (2 * np.pi) * self.n
        i0 = int(x) % self.n; i1 = (i0 + 1) % self.n; f = x - int(x)
        lin = lambda a: (1 - f) * a[i0] + f * a[i1]
        J, dJ, Q = lin(self.J), lin(self.dJ), lin(self.Qfix)
        if self.pin_loss is not None:
            Q -= lin(self.pin_loss) * np.sign(w)
        for q, sp, ds, L in self.samples:
            qq = lin(q); s = (1 - f) * sp[i0] + f * sp[i1]
            Q -= float((self.mu(s * abs(w), qq * L) * qq * ds * s).sum()) * np.sign(w)
        return J, dJ, Q


def simulate(model: Model, motor: Motor, phys: Physics | None = None, cycles=4, dt=5e-4, t_max=30.0, pin_friction=True):
    """As simulate_once; with ``pin_friction`` the joint-friction loss (which depends on the joint
    forces, hence on the speed profile) is found from a first run and the run is repeated with it."""
    ph = phys or model.phys
    sim = simulate_once(model, motor, ph, cycles, dt, t_max)
    if not pin_friction or ph.pin_mu <= 0 or sim["stalled"] or "w_last" not in sim:
        return sim
    w, a = speed_profile(model, sim)
    res = model.inverse_dynamics(w, ph, alpha=a)
    sim2 = simulate_once(model, motor, ph, cycles, dt, t_max, pin_loss=np.abs(res["tau_pin"]))
    sim2["pin_loss_mean_Nm"] = float(np.abs(res["tau_pin"]).mean())
    return sim2


def simulate_once(model: Model, motor: Motor, phys: Physics | None = None, cycles=4, dt=5e-4, t_max=30.0, pin_loss=None):
    """Start from rest at park and run the motor for ``cycles`` output revolutions.

    Equations at the output shaft (phi = output angle, w = d phi / dt):
        J(phi) phi'' + 1/2 J'(phi) w^2 = tau_out + Q(phi, w)
        tau_out = eta_f (N tau_em - J_m phi'')   while the motor drives (that bracket > 0)
        tau_out = (N tau_em - J_m phi'') / eta_b  while the load drives the motor
    with J_m = J_armature N^2.  Returns time histories and per-cycle summaries; ``stalled`` is
    set if the output stops for more than 0.5 s.
    """
    lt = LoadTable(model, phys, pin_loss)
    N, Jm = motor.ratio, motor.J_armature * motor.ratio ** 2

    def acc(phi, w):
        J, dJ, Q = lt.at(phi, w)
        tem, I = motor.torque_em(w)
        drive = N * tem
        a = (motor.eta_f * drive - 0.5 * dJ * w * w + Q) / (J + motor.eta_f * Jm)
        s = drive - Jm * a
        if s < 0:
            a2 = (drive / motor.eta_b - 0.5 * dJ * w * w + Q) / (J + Jm / motor.eta_b)
            if drive - Jm * a2 < 0:
                a, s = a2, drive - Jm * a2
        tau_out = motor.eta_f * s if s >= 0 else s / motor.eta_b
        return a, tau_out, I

    t, phi, w = 0.0, 0.0, 0.0
    T, PHI, W, TAU, CUR = [], [], [], [], []
    still = 0.0
    stalled = False
    while phi < 2 * np.pi * cycles and t < t_max:
        k1p, (k1w, tau, I) = w, acc(phi, w)
        k2p, k2w = w + 0.5 * dt * k1w, acc(phi + 0.5 * dt * k1p, w + 0.5 * dt * k1w)[0]
        k3p, k3w = w + 0.5 * dt * k2w, acc(phi + 0.5 * dt * k2p, w + 0.5 * dt * k2w)[0]
        k4p, k4w = w + dt * k3w, acc(phi + dt * k3p, w + dt * k3w)[0]
        T.append(t); PHI.append(phi); W.append(w); TAU.append(tau); CUR.append(I)
        phi += dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        w += dt / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
        t += dt
        still = still + dt if w < 0.05 else 0.0
        if still > 0.5:
            stalled = True
            break
    T, PHI, W, TAU, CUR = map(np.array, (T, PHI, W, TAU, CUR))
    out = {"t": T, "phi": PHI, "w": W, "tau_out": TAU, "current": CUR, "stalled": stalled, "motor": motor.name}
    if not stalled and PHI[-1] >= 2 * np.pi * (cycles - 1):
        sel = PHI >= 2 * np.pi * (cycles - 1)
        tc = T[sel]
        out["cycle_s"] = float(tc[-1] - tc[0] + dt)
        out["cpm"] = 60.0 / out["cycle_s"]
        out["w_min"], out["w_max"] = float(W[sel].min()), float(W[sel].max())
        out["tau_peak"] = float(np.abs(TAU[sel]).max())
        out["current_peak"] = float(np.abs(CUR[sel]).max())
        out["current_mean"] = float(np.mean(CUR[sel]))
        out["phi_last"] = PHI[sel] - 2 * np.pi * (cycles - 1)
        out["w_last"] = W[sel]
        out["tau_last"] = TAU[sel]
    return out


def speed_profile(model: Model, sim):
    """Output speed and acceleration on the model's phi grid, from the last cycle of a simulation."""
    phi, w = sim["phi_last"], sim["w_last"]
    order = np.argsort(phi)
    wg = np.interp(model.phis, phi[order], w[order], period=2 * np.pi)
    # d w / dt = w dw/dphi
    ag = wg * ddphi(wg, 1)
    return wg, ag


def stock_motors(volts=13.5):
    """Low and high speed of a typical passenger-car front wiper motor: Bosch CEP F 006 B20 048
    (12 V, 63:1; stall 30 / 23 N m; no-load about 35 / 56 rpm, research/09 C1), at ``volts``."""
    k = volts / 12.0
    return (Motor("stock-class, low", no_load_cpm=35.0 * k, stall_Nm=30.0 * k, volts=volts),
            Motor("stock-class, high", no_load_cpm=56.0 * k, stall_Nm=23.0 * k, volts=volts))


def blocked_blade(model: Model, stall_Nm, blade=0, phys: Physics | None = None, min_motion=0.5):
    """A blade frozen to the glass with the motor at stall: static forces (gravity on, no
    friction) with a blocking force at the blade centre against its direction of motion, sized so
    that the motor torque equals ``stall_Nm``.  Positions where that blade's centre barely moves
    (|dx/dphi| below ``min_motion`` of its maximum: the default keeps the middle of the stroke) are left out:
    there the crank pushes through a toggle and the force is limited only by the compliance of the
    parts.  Returns the Newton-Euler result plus a mask of the positions used."""
    ph = replace(phys or model.phys, friction="none", pin_mu=0.0)
    w = model.spec["wipers"][blade]
    ia, ib = model.idx[w["blade"][0]], model.idx[w["blade"][1]]
    body = model.find(*w["blade"])
    P = 0.5 * (model.X[:, ia] + model.X[:, ib])
    P1 = 0.5 * (model.X1[:, ia] + model.X1[:, ib])
    sp = np.hypot(P1[:, 0], P1[:, 1])
    use = sp >= min_motion * sp.max()
    base = model.inverse_dynamics(0.0, ph)
    tau_g = base["tau"]
    u = P1 / np.maximum(sp, 1e-12)[:, None]
    s = np.where(use, (stall_Nm - tau_g) / np.maximum(sp, 1e-12), 0.0)
    res = model.inverse_dynamics(0.0, ph, ext=[(body, P, -s[:, None] * u, P1)])
    res["used"] = use
    res["block_force"] = s
    return res
