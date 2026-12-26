# Aerospace Engineering (/docs/guides/engineering-toolkit/aerospace-engineering)



Aerospace design is a web of coupled numbers: the planform sets the reference area, the reference area sets the loads, the loads set the structure, and the structure feeds back into mass and balance. Scopture lets the geometry, the budgets, and the analyses that depend on them sit in one drawing, and lets Python Model Elements share a single vehicle definition so those couplings stay explicit.

Use this guide as a map, for aircraft, rotorcraft, launchers, and spacecraft alike. Pair it with the [mechanical](/docs/guides/engineering-toolkit/mechanical-engineering) guide for parts, FEA, and mechanisms, or the [electrical](/docs/guides/engineering-toolkit/electrical-engineering) guide for power systems and avionics boards.

## How aerospace work maps onto Scopture [#how-aerospace-work-maps-onto-scopture]

| Work                                                     | In Scopture                                                                         |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Vehicle definition: planform, sections, stations, frames | A logic-only Model Element imported by every geometry and analysis model            |
| Outer mould lines, structure, packaging                  | Parametric build123d models; supplier STEP files opened directly                    |
| Mass, balance, and inertia                               | Tables per configuration, computed from item lists or from solids                   |
| Aerodynamic, structural, and thermal analyses            | Plots and tables labelled by flight condition, load case, or mission phase          |
| Trades and optimisation                                  | Parameter sweeps and OpenMDAO problems whose results are plots and tables           |
| Interface control                                        | Assemblies with an agreed coordinate frame; Model mode measurement and sections     |
| Review                                                   | Issues anchored to model locations; decisions recorded against charter requirements |

## What you can reach for [#what-you-can-reach-for]

### Geometry and packaging [#geometry-and-packaging]

| Goal                                                   | Libraries                          | Notes                                                                                    |
| ------------------------------------------------------ | ---------------------------------- | ---------------------------------------------------------------------------------------- |
| Wings, fuselages, nacelles, and fairings from sections | `build123d`                        | Lofts, sweeps, and mirrors with exact volumes                                            |
| Freeform skins from curve networks                     | `ocp_gordon`, `nanocct`            | Gordon surfaces where a loft is not enough                                               |
| Airfoils                                               | `numpy`, attached coordinate files | Analytic NACA families or Selig-format `.dat` files                                      |
| Packaging, interfaces, and clearances                  | `build123d` assemblies             | Named parts and an agreed vehicle frame                                                  |
| Mass properties of solids                              | `build123d`                        | `volume`, `center()`, and `matrix_of_inertia` in g·mm² when material density is assigned |
| Mesh checks and exchange                               | `trimesh`, `meshio`                | Watertightness and conversion for external solvers                                       |

### Aerodynamics and atmosphere [#aerodynamics-and-atmosphere]

| Goal                                            | Libraries                                                                           | Notes                                                                                                                       |
| ----------------------------------------------- | ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Standard atmosphere                             | `fluids` (`ATMOSPHERE_1976`)                                                        | Temperature, pressure, density, and viscosity by altitude                                                                   |
| Preliminary aerostructural wing design          | [`openaerostruct`](https://mdolab-openaerostruct.readthedocs-hosted.com/en/latest/) | Vortex-lattice aerodynamics coupled with a beam model in OpenMDAO                                                           |
| Airfoil polars and conceptual aircraft design   | `aerosandbox`, `neuralfoil`                                                         | NeuralFoil polars in milliseconds; vortex-lattice, lifting-line, and build-up aerodynamics; design optimisation with CasADi |
| Lifting-line, vortex-lattice, and panel methods | `numpy`, `scipy`                                                                    | Short to write as a shared module when a custom method fits better                                                          |
| 2D and 3D flow exploration                      | `phiflow`, `pylbm`                                                                  | Incompressible and lattice Boltzmann studies                                                                                |
| Compressible relations and nozzles              | `fluids`, `cantera`                                                                 | Isentropic and shock relations, equilibrium expansion                                                                       |

### Structures and loads [#structures-and-loads]

| Goal                                      | Libraries             | Notes                                          |
| ----------------------------------------- | --------------------- | ---------------------------------------------- |
| Wing box and stiffened section properties | `sectionproperties`   | Bending, torsion, shear centre, and warping    |
| Beam and frame idealisations              | `PyNiteFEA`           | Spars, frames, and support structures          |
| Modes, buckling, and custom FEM           | `scikit-fem`, `scipy` | Panels, brackets, and modal surveys            |
| Large deformation and hyperelastic parts  | `felupe`              | Seals, dampers, and flexible elements          |
| Fatigue and damage tolerance screening    | `rainflow`, `pylife`  | Spectra to cycles to damage                    |
| Load envelopes                            | `pandas`, `numpy`     | V–n diagrams, gust loads, and load case tables |

### Propulsion, thermal, and power [#propulsion-thermal-and-power]

| Goal                                              | Libraries            | Notes                                                    |
| ------------------------------------------------- | -------------------- | -------------------------------------------------------- |
| Combustion, equilibrium, and propellant chemistry | `cantera`            | Flame temperatures, species, and equilibrium performance |
| Propellant, coolant, and cryogen properties       | `CoolProp`, `thermo` | Real-fluid states for tanks, lines, and cycles           |
| Heat exchangers and cooling                       | `ht`, `fluids`       | Correlations, pressure drops, and effectiveness          |
| Transient component temperatures                  | `FiPy`, `scikit-fem` | Conduction with radiation and convection boundaries      |
| Batteries for electric aircraft and spacecraft    | `pybamm`             | Cell models through a mission profile                    |

### Flight dynamics, controls, and missions [#flight-dynamics-controls-and-missions]

| Goal                                                  | Libraries          | Notes                                                                                         |
| ----------------------------------------------------- | ------------------ | --------------------------------------------------------------------------------------------- |
| Linear models, stability modes, and controller design | `control`, `scipy` | State space, eigenvalues, root locus, LQR                                                     |
| Trajectories and 6-DOF simulation                     | `scipy.integrate`  | Write the equations of motion and integrate them                                              |
| Satellite orbits from TLEs                            | `sgp4`, `skyfield` | SGP4 propagation, ground tracks, passes, and Sun and Moon geometry from an attached ephemeris |
| Custom orbit and attitude dynamics                    | `numpy`, `scipy`   | Perturbed propagation, manoeuvres, quaternion kinematics                                      |
| Mechanisms: landing gear, deployables, separation     | `exudyn`           | Multibody dynamics with joints and contact                                                    |

### Trades, optimisation, and uncertainty [#trades-optimisation-and-uncertainty]

| Goal                                              | Libraries                                                                 | Notes                                                       |
| ------------------------------------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Coupled multidisciplinary models with derivatives | [`openmdao`](https://www.openmdao.org/newdocs/versions/latest/index.html) | Aero, structures, propulsion, and mission in one problem    |
| Multi-objective searches                          | `pymoo`                                                                   | Pareto fronts for range, mass, and cost                     |
| Sensitivity and uncertainty                       | `SALib`, `openturns`                                                      | Which assumptions drive the result, and how far it can move |
| Units across disciplines                          | `pint`                                                                    | Mixed SI and imperial sources without silent errors         |

## Patterns that compose well [#patterns-that-compose-well]

* **One vehicle definition.** Keep the planform, stations, frames, and reference values in a logic-only module. The loft, the mass model, the aerodynamic mesh, and the constraint diagram all import it, so a change to span reaches all of them.
* **Mass properties by configuration.** Maintain item masses and locations as data, compute mass, CG, and inertia for each configuration, and check them against the CG envelope in the same job.
* **Size from constraints.** A constraint diagram turns requirements into a feasible design space and a design point. The design point then becomes the input to geometry and performance models.
* **Prove the method, then run the trade.** Check a vortex-lattice or OpenAeroStruct model against an analytic case, such as the lift slope of an elliptical wing, before comparing configurations or flight conditions.
* **Trades as sweeps.** Expose the assumption under study as a parameter, sweep it in a drawing-level job, and plot the result with the governing constraint marked.
* **Airfoils by the hundred.** NeuralFoil returns a polar in milliseconds, so sweep thickness, camber, Reynolds number, or the whole airfoil family inside a trade study instead of choosing one section up front.
* **Missions as code.** Breguet range, energy budgets, and orbit propagation are short scripts. Check them against an invariant such as Kepler’s period or the energy integral, then publish the timeline as a table or plot.

## Worked examples [#worked-examples]

Each example runs as written in the Python sandbox and checks itself before emitting anything.

### A lofted wing from NACA sections [#a-lofted-wing-from-naca-sections]

The half wing is lofted through NACA 4-digit sections with sweep, taper, and dihedral, then mirrored. The volume is checked against the analytic integral, because a NACA section’s area is about 0.6851·t·c².

```python
import numpy as np
from build123d import Plane, Polyline, Pos, loft, make_face, mirror

# NACA 4-digit half wing; metres. Editable in the Parameters panel.
root_chord_m = 1.6
tip_chord_m = 0.8
semi_span_m = 5.0
sweep_le_deg = 8.0
dihedral_deg = 3.0
camber = 0.02      # NACA m: maximum camber / chord
camber_pos = 0.4   # NACA p: chordwise position of maximum camber
thickness = 0.12   # NACA t: thickness / chord

def naca4(chord, points=80):
    beta = np.linspace(0, np.pi, points)
    x = 0.5 * (1 - np.cos(beta))  # cosine spacing clusters points at the edges
    yt = 5 * thickness * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1036 * x**4)
    yc = np.where(x < camber_pos, camber / camber_pos**2 * (2 * camber_pos * x - x**2),
                  camber / (1 - camber_pos)**2 * (1 - 2 * camber_pos + 2 * camber_pos * x - x**2))
    upper = np.column_stack([x, yc + yt])[::-1]
    lower = np.column_stack([x, yc - yt])[1:]
    return chord * np.vstack([upper, lower])

def section(chord, y):
    x_le = y * np.tan(np.radians(sweep_le_deg))
    z = y * np.tan(np.radians(dihedral_deg))
    outline = Polyline(*[tuple(p) for p in naca4(chord)], close=True)
    return Pos(x_le, y, z) * (Plane.XZ * make_face(outline))

stations = np.linspace(0, semi_span_m, 6)
chords = np.interp(stations, [0, semi_span_m], [root_chord_m, tip_chord_m])
half = loft([section(c, y) for c, y in zip(chords, stations)], ruled=True)
wing = half + mirror(half, Plane.XZ)
wing.label = "Wing"

# Volume check: a NACA section's area is ≈ 0.6851·t·c², so V = 0.6851·t·∫c² dy.
y = np.linspace(0, semi_span_m, 2001)
expected_m3 = 2 * 0.6851 * thickness * np.trapezoid(np.interp(y, [0, semi_span_m], [root_chord_m, tip_chord_m])**2, y)
assert abs(wing.volume / expected_m3 - 1) < 0.01, (wing.volume, expected_m3)
area_m2 = 2 * np.trapezoid(chords, stations)
print(f"Reference area {area_m2:.2f} m², aspect ratio {(2 * semi_span_m)**2 / area_m2:.2f}, volume {wing.volume:.3f} m³")
emit_output(wing, kind="parametric")
```

Move the planform values into a shared module and the same numbers can feed an OpenAeroStruct mesh, a fuel-volume estimate, and the constraint diagram below. Twist and washout are a rotation of each section about its quarter-chord.

### Mass properties by configuration [#mass-properties-by-configuration]

Items are point masses in the vehicle frame. Each configuration reports mass, CG, and the inertia tensor about its own CG, and is checked against the longitudinal CG limits. A two-mass reference case verifies the parallel-axis implementation.

```python
import numpy as np
import pandas as pd

# Items as point masses in the vehicle frame: x aft, y right, z up, metres from the datum.
items = pd.DataFrame([
    ("Structure",      620.0, 3.10, 0.00, 0.20, "both"),
    ("Propulsion",     210.0, 1.20, 0.00, 0.10, "both"),
    ("Avionics",        45.0, 1.80, 0.00, 0.35, "both"),
    ("Fuel",           160.0, 3.00, 0.00, 0.00, "loaded"),
    ("Payload",        120.0, 3.60, 0.00, 0.30, "loaded"),
], columns=["item", "mass_kg", "x_m", "y_m", "z_m", "config"])
configurations = {"Empty": ["both"], "Loaded": ["both", "loaded"]}
cg_limits_x_m = (2.55, 2.95)

def mass_properties(table):
    mass = table.mass_kg.to_numpy()
    position = table[["x_m", "y_m", "z_m"]].to_numpy()
    total = mass.sum()
    cg = mass @ position / total
    r = position - cg  # parallel-axis contribution of each point mass about the CG
    inertia = sum(m * (np.dot(v, v) * np.eye(3) - np.outer(v, v)) for m, v in zip(mass, r))
    return total, cg, inertia

rows = []
for name, groups in configurations.items():
    total, cg, inertia = mass_properties(items[items.config.isin(groups)])
    assert np.allclose(inertia, inertia.T) and np.all(np.linalg.eigvalsh(inertia) >= 0)
    rows.append({
        "Configuration": name, "Mass (kg)": round(total, 1),
        "CG x (m)": round(cg[0], 3), "CG z (m)": round(cg[2], 3),
        "Ixx (kg·m²)": round(inertia[0, 0], 1), "Iyy (kg·m²)": round(inertia[1, 1], 1),
        "Izz (kg·m²)": round(inertia[2, 2], 1), "Ixz (kg·m²)": round(inertia[0, 2], 1),
        "Within CG limits": bool(cg_limits_x_m[0] <= cg[0] <= cg_limits_x_m[1]),
    })

# Reference case: two equal masses 2 m apart have Iyy = Izz = 2·m·1² about their midpoint.
_, _, pair = mass_properties(pd.DataFrame({"mass_kg": [5.0, 5.0], "x_m": [-1.0, 1.0], "y_m": [0.0, 0.0], "z_m": [0.0, 0.0]}))
assert np.allclose(np.diag(pair), [0.0, 10.0, 10.0])

emit_output(rows, kind="table")
```

Point masses ignore each item’s own inertia. Add it from the item’s solid with build123d’s `matrix_of_inertia`, or from supplier data, when attitude dynamics or handling qualities depend on it. Attach the item list as a spreadsheet to keep the budget owned by the team that maintains it.

### Constraint diagram [#constraint-diagram]

Requirements for stall speed, climb, cruise, and a sustained turn become thrust-to-weight boundaries against wing loading, using the 1976 standard atmosphere. The job prints the thrust-to-weight each constraint requires at the design point and whether the point is feasible.

```python
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from fluids.atmosphere import ATMOSPHERE_1976

g = 9.80665
cruise = ATMOSPHERE_1976(3000.0)
sea_level = ATMOSPHERE_1976(0.0)
assert abs(sea_level.rho - 1.225) < 1e-3  # ISA sea-level density

# Requirements and aerodynamic assumptions (supplied values, not derived here).
stall_speed_ms, cl_max = 31.0, 1.8
cruise_speed_ms, cd0, aspect_ratio, oswald = 80.0, 0.025, 8.3, 0.8
climb_rate_ms, climb_speed_ms = 5.0, 45.0
turn_load_factor, turn_speed_ms = 2.0, 60.0
k = 1 / (np.pi * oswald * aspect_ratio)

wing_loading = np.linspace(300, 1800, 400)  # N/m²
q_cruise = 0.5 * cruise.rho * cruise_speed_ms**2
q_climb = 0.5 * sea_level.rho * climb_speed_ms**2
q_turn = 0.5 * sea_level.rho * turn_speed_ms**2
constraints = {
    "Cruise": q_cruise * cd0 / wing_loading + k * wing_loading / q_cruise,
    "Climb": climb_rate_ms / climb_speed_ms + q_climb * cd0 / wing_loading + k * wing_loading / q_climb,
    "Sustained turn": q_turn * cd0 / wing_loading + k * turn_load_factor**2 * wing_loading / q_turn,
}
stall_limit = 0.5 * sea_level.rho * stall_speed_ms**2 * cl_max  # maximum W/S

design = (1000.0, 0.30)  # (W/S, T/W) under review
required = {name: np.interp(design[0], wing_loading, curve) for name, curve in constraints.items()}
feasible = design[0] <= stall_limit and all(design[1] >= value for value in required.values())
print({name: round(value, 3) for name, value in required.items()}, "feasible:", feasible)

fig, ax = plt.subplots(figsize=(7, 4.5))
for name, curve in constraints.items():
    ax.plot(wing_loading, curve, label=name)
ax.axvline(stall_limit, color="black", linestyle="--", label="Stall speed")
ax.fill_between(wing_loading, np.max(list(constraints.values()), axis=0), 1.0,
                where=wing_loading <= stall_limit, alpha=0.12, label="Feasible")
ax.plot(*design, "k*", markersize=12, label="Design point")
ax.set(xlabel="Wing loading W/S (N/m²)", ylabel="Thrust-to-weight T/W", ylim=(0, 0.6))
ax.legend(frameon=False)
buffer = io.BytesIO()
fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
plt.close(fig)
emit_output(buffer.getvalue(), kind="image", mime_type="image/png", filename="constraint-diagram.png")
```

These boundaries assume the same weight and thrust at every condition. Add thrust lapse with altitude, the weight fraction at each condition, and further constraints such as take-off distance and service ceiling as the design matures.

### Satellite ground track from a TLE [#satellite-ground-track-from-a-tle]

SGP4 propagates a two-line element set through Skyfield, and the propagated speed is checked against the vis-viva equation for the TLE’s semi-major axis. Jobs cannot download catalogues or ephemerides, so paste the TLE or attach it as a file.

```python
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from skyfield.api import EarthSatellite, load, wgs84

# Paste a TLE or read an attached file; jobs cannot download catalogues.
line1 = "1 25544U 98067A   19343.69339541  .00001764  00000-0  38792-4 0  9991"
line2 = "2 25544  51.6439 211.2001 0007417  17.6667  85.6398 15.50103472202482"

timescale = load.timescale(builtin=True)
satellite = EarthSatellite(line1, line2, "ISS (ZARYA)", timescale)
period_min = 2 * np.pi / satellite.model.no_kozai
times = timescale.utc(2019, 12, 9, 12, np.arange(0, 3 * period_min, 0.5))
state = satellite.at(times)

# Vis-viva check: the propagated speed matches the two-body speed for the TLE's semi-major axis.
mu_km3_s2 = 398600.8  # WGS72, the model SGP4 uses
a_km = satellite.model.a * 6378.135
r_km = np.linalg.norm(state.position.km, axis=0)
v_km_s = np.linalg.norm(state.velocity.km_per_s, axis=0)
assert np.allclose(v_km_s, np.sqrt(mu_km3_s2 * (2 / r_km - 1 / a_km)), rtol=5e-3)

ground = wgs84.subpoint_of(state)
height_km = wgs84.height_of(state).km
print(f"Period {period_min:.1f} min, altitude {height_km.min():.0f}–{height_km.max():.0f} km")

longitude = ground.longitude.degrees
breaks = np.where(np.abs(np.diff(longitude)) > 180)[0] + 1
fig, ax = plt.subplots(figsize=(8, 4))
for lon, lat in zip(np.split(longitude, breaks), np.split(ground.latitude.degrees, breaks)):
    ax.plot(lon, lat, color="tab:blue")
ax.set(xlim=(-180, 180), ylim=(-90, 90), xlabel="Longitude (°)", ylabel="Latitude (°)",
       title=f"{satellite.name}: three orbits from 2019-12-09 12:00 UTC")
ax.grid(alpha=0.3)
buffer = io.BytesIO()
fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
plt.close(fig)
emit_output(buffer.getvalue(), kind="image", mime_type="image/png", filename="ground-track.png")
```

For Sun, Moon, and planet positions, such as eclipse seasons or solar array pointing, attach a JPL ephemeris like `de421.bsp` and load it with `skyfield.api.load_file(resolve_external_file(file_id))`.

## Specialist tools in the same review [#specialist-tools-in-the-same-review]

Validated compressible CFD, aeroelastic clearance, certified flight dynamics, and orbit determination run in dedicated, verified tools. [SU2](https://su2code.github.io/docs_v7/Physical-Definition/), for example, provides compressible flow solvers whose results `meshio` and `pyvista` can read. Attach their case files and results, render them beside the geometry and budgets they affect, and compare them with the preliminary models built here.

## Related guides [#related-guides]

* [Mechanical engineering](/docs/guides/engineering-toolkit/mechanical-engineering) for the geometry-to-FEA pipeline, mechanisms, and drawings from 3D.
* [Electrical engineering](/docs/guides/engineering-toolkit/electrical-engineering) for power networks, batteries, and avionics boards.
* [Civil engineering](/docs/guides/engineering-toolkit/civil-engineering) for ground infrastructure and test facilities.
* [Engineering Toolkit](/docs/guides/engineering-toolkit) for the building blocks shared by every discipline.