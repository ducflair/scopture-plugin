# Civil Engineering (/docs/guides/engineering-toolkit/civil-engineering)



Civil projects combine data at very different scales: a national coordinate system, a survey point cloud, a corridor alignment, a beam, a pipe network. Scopture lets these sit in one drawing and lets Python connect them, so a cut/fill quantity, a structural reaction, or a network pressure can be computed from the same sources a reviewer is looking at.

Use this guide as a map. Pair it with the [architecture](/docs/guides/engineering-toolkit/architecture) guide for buildings on the site, the [mechanical](/docs/guides/engineering-toolkit/mechanical-engineering) guide for connections, bearings, and equipment, or the [electrical](/docs/guides/engineering-toolkit/electrical-engineering) guide for distribution networks.

## How civil work maps onto Scopture [#how-civil-work-maps-onto-scopture]

| Work                                           | In Scopture                                                                                                  |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Survey, terrain, imagery, GIS layers           | GeoTIFF, LAS, GeoPackage, and Shapefile external files, read by file ID                                      |
| Site plans and overlays                        | An image or DXF output in a stated coordinate system, or native elements for markups a reviewer edits        |
| Alignments, plan and profile sheets            | DXF outputs from one alignment module; IFC4X3 alignments with IfcOpenShell                                   |
| Infrastructure models                          | IFC output for roads, rail, bridges, and drainage objects, or parametric solids for corridors and structures |
| Structural, geotechnical, and hydraulic models | Python Model Elements whose results are tables, diagrams, and plan overlays                                  |
| Engineer’s source models                       | EPANET and SWMM `.inp` files, LandXML, and solver results attached as files                                  |
| Quantities and calculation sheets              | Table and XLSX outputs; Typst reports                                                                        |
| Review                                         | Issues anchored where the problem is: a chainage, a pipe, a support                                          |

## What you can reach for [#what-you-can-reach-for]

### Survey, terrain, and site [#survey-terrain-and-site]

| Goal                                                    | Libraries                             | Notes                                                                       |
| ------------------------------------------------------- | ------------------------------------- | --------------------------------------------------------------------------- |
| Coordinate transformations and datums                   | `pyproj`                              | Horizontal CRS and vertical datum transformations where grids are available |
| Parcels, utilities, constraints, buffers, intersections | `geopandas`, `shapely`, `rtree`       | Spatial joins and overlays at site or network scale                         |
| DEMs, imagery, flood depth grids                        | `rasterio`                            | Windowed reads, resampling, reprojection                                    |
| LiDAR and scan data                                     | `laspy`, `open3d`                     | Classification filters, ground extraction, registration                     |
| Terrain surfaces and sections                           | `scipy.spatial`, `trimesh`, `pyvista` | Triangulated surfaces, cross sections, slope and aspect                     |
| Drainage paths on terrain                               | `landlab`                             | Flow routing and accumulation on gridded terrain                            |
| LandXML surfaces and alignments                         | `lxml`                                | Parse into NumPy arrays for analysis                                        |

### Alignments, corridors, and earthworks [#alignments-corridors-and-earthworks]

| Goal                                                  | Libraries                      | Notes                                                                           |
| ----------------------------------------------------- | ------------------------------ | ------------------------------------------------------------------------------- |
| Horizontal and vertical alignment geometry            | `numpy`, `scipy`               | Clothoid transitions through `scipy.special.fresnel`; parabolic vertical curves |
| Corridor solids, retaining walls, culverts, abutments | `build123d`                    | Sweeps and lofts along a path; exact volumes                                    |
| Cut/fill, average end area, mass haul                 | `numpy`, `rasterio`, `shapely` | Grid and section methods; mass haul as cumulative volume                        |
| Plan and profile sheets                               | `ezdxf`                        | Layers, chainage ticks, labels, scaled linework                                 |
| Infrastructure BIM                                    | `ifcopenshell`                 | IFC4X3 alignments, roads, rail, and bridges                                     |

### Structures [#structures]

| Goal                                                     | Libraries                                    | Notes                                                                                                    |
| -------------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Frames, trusses, plates, and slabs                       | `PyNiteFEA` (`from Pynite import FEModel3D`) | Load combinations, P–Delta, tension- and compression-only members, spring supports                       |
| Reinforced and prestressed concrete sections             | `concreteproperties`                         | Ultimate bending, moment–curvature, interaction diagrams, cracked stresses; AS 3600 and NZS 3101 helpers |
| Section properties, including composite sections         | `sectionproperties`                          | Torsion, warping, plastic moduli, section stresses                                                       |
| Moving loads and influence lines                         | `PyNiteFEA`, `numpy`                         | Step a load along a member and envelope the results                                                      |
| Modes, linear buckling, and custom FEM                   | `scikit-fem`, `scipy`                        | Generalised eigenproblems and bespoke element formulations                                               |
| Nonlinear and seismic response                           | `PyNiteFEA`, `scipy`, `felupe`               | P–Delta and tension-only frames; time histories by direct integration of assembled matrices              |
| Dynamic response: footfall, wind, seismic time histories | `scipy`, `control`                           | Modal superposition and direct integration                                                               |
| Code checks with engineer-approved allowables            | `numpy`, `pint`                              | Write the clauses as functions in a shared module                                                        |

### Geotechnics and groundwater [#geotechnics-and-groundwater]

| Goal                                                             | Libraries                    | Notes                                                                      |
| ---------------------------------------------------------------- | ---------------------------- | -------------------------------------------------------------------------- |
| Bearing, settlement, consolidation, slope stability              | `numpy`, `scipy`             | Closed-form and limit-equilibrium methods are short to implement           |
| Soil–structure interaction                                       | `PyNiteFEA` springs, `scipy` | Winkler foundations and pile springs                                       |
| Seepage and Darcy flow                                           | `scikit-fem`, `FiPy`         | Steady and transient groundwater fields                                    |
| Ground models from boreholes: variograms, kriging, random fields | `gstools`, `pykrige`         | Rockhead, groundwater, and contamination surfaces with estimation variance |
| Groundwater head time series                                     | `pastas`                     | Calibrate responses to rainfall, evaporation, and pumping                  |
| Ground-source heat                                               | `pygfunction`                | Borehole field g-functions                                                 |

### Water, drainage, and flooding [#water-drainage-and-flooding]

| Goal                                                         | Libraries                | Notes                                                                            |
| ------------------------------------------------------------ | ------------------------ | -------------------------------------------------------------------------------- |
| Pressurised networks: pressure, flow, water age, criticality | `wntr`                   | Runs EPANET; reads `.inp` files directly                                         |
| Storm and sewer hydraulics                                   | `pyswmm`, `swmm-toolkit` | Run SWMM models and read node and link results                                   |
| Overland flow on terrain                                     | `landlab`                | Shallow-water routing on gridded terrain                                         |
| Pipes, culverts, and open-channel elements                   | `fluids`                 | Friction, fittings, and losses                                                   |
| Wave loads on coastal and offshore structures                | `capytaine`              | Added mass, radiation damping, and wave excitation for fixed and floating bodies |
| Network topology                                             | `networkx`               | Connectivity, isolation valves, upstream and downstream tracing                  |

### Risk, optimisation, and monitoring [#risk-optimisation-and-monitoring]

| Goal                                            | Libraries                            | Notes                                                                     |
| ----------------------------------------------- | ------------------------------------ | ------------------------------------------------------------------------- |
| Reliability and uncertain inputs                | `openturns`, `SALib`                 | Probability of exceedance, sensitivity of a result to soil or load inputs |
| Sizing and scheduling problems                  | `highspy`, `scipy.optimize`, `pymoo` | Linear and mixed-integer programs, multi-objective trade-offs             |
| Monitoring data: settlement, strain, tilt, flow | `pandas`, `scipy`                    | Filtering, alignment to construction stages, trend fitting                |
| Scan comparison and photo inspection            | `open3d`, `opencv-python`            | Deformation from repeat scans; crack and defect mapping                   |

## Patterns that compose well [#patterns-that-compose-well]

* **Reconcile coordinates once.** Keep the CRS, vertical datum, units, site origin, and chainage reference in a logic-only module and import it everywhere. Check it against independent control points before any overlay is trusted.
* **Treat existing and proposed as surfaces.** Rasters or triangulated surfaces on a common grid make differences, slopes, sections at chainages, and volumes one array operation each.
* **Derive plan, profile, and model from one alignment.** An alignment module that returns stations, offsets, and levels can feed a DXF plan, a DXF profile, a corridor solid, and an IFC alignment, so they cannot disagree.
* **Run the engineer’s own network file.** Attach the EPANET or SWMM model, load it with `wntr.network.WaterNetworkModel(resolve_external_file(id))` or `pyswmm`, and run scenarios such as demand growth, fire flow, pipe failure, or a design storm. Put the results on a site plan with GeoPandas.
* **Expose scenarios as parameters.** A return period, demand factor, or load combination as a top-level value lets a reviewer switch scenarios from the Parameters panel.
* **Ground models with their uncertainty.** Krige borehole levels into a surface and keep the estimation variance beside it, so a reviewer sees where the ground model is well constrained and where another borehole would help.
* **Compare monitoring with prediction.** Plot measured settlement or flow against the design prediction and raise an issue where it exceeds a trigger level.

## Worked examples [#worked-examples]

Each example runs as written in the Python sandbox and checks itself against an independent result before emitting anything.

### Continuous beam against closed-form reactions [#continuous-beam-against-closed-form-reactions]

Two equal spans under a uniform load have reactions of 3wL/8, 10wL/8, and 3wL/8, a hogging moment of wL²/8 over the middle support, and a sagging moment of 9wL²/128 in each span. Checking the moments also confirms the solver’s sign convention before larger models rely on it.

```python
from math import isclose
from Pynite import FEModel3D

# Two equal spans under a uniform load. Units: m, kN, kPa.
span_m = 6.0
line_load_kn_m = 12.0
modulus_kpa, shear_kpa = 200e6, 77e6
area_m2, iy_m4, iz_m4, j_m4 = 7.6e-3, 1.0e-5, 1.2e-4, 2.0e-7

beam = FEModel3D()
supports = ["A", "B", "C"]
for index, name in enumerate(supports):
    beam.add_node(name, index * span_m, 0, 0)
beam.add_material("Steel", modulus_kpa, shear_kpa, 0.3, 78.5)
beam.add_section("Beam", area_m2, iy_m4, iz_m4, j_m4)
for start, end in zip(supports, supports[1:]):
    beam.add_member(start + end, start, end, "Steel", "Beam")
    beam.add_member_dist_load(start + end, "FY", -line_load_kn_m, -line_load_kn_m, case="Dead")
beam.def_support("A", True, True, True, True, False, False)
for name in supports[1:]:
    beam.def_support(name, False, True, True, False, False, False)
beam.add_load_combo("1.0D", {"Dead": 1.0})
beam.analyze_linear()

reactions = {name: beam.nodes[name].RxnFY["1.0D"] for name in supports}
wl = line_load_kn_m * span_m
expected = {"A": 3 * wl / 8, "B": 10 * wl / 8, "C": 3 * wl / 8}
for name in supports:
    assert isclose(reactions[name], expected[name], rel_tol=1e-6), (name, reactions[name])
# Check the sign convention too: hogging over B, sagging within the span.
hogging = beam.members["AB"].max_moment("Mz", "1.0D")
sagging = beam.members["AB"].min_moment("Mz", "1.0D")
assert isclose(hogging, line_load_kn_m * span_m**2 / 8, rel_tol=1e-6)
assert isclose(-sagging, 9 * line_load_kn_m * span_m**2 / 128, rel_tol=1e-3)

emit_output([
    {"Support": name, "Reaction (kN)": round(reactions[name], 2), "Closed form (kN)": round(expected[name], 2)}
    for name in supports
], kind="table")
```

From here, the same model grows into frames, multiple load combinations, and spring supports. Plot moment and shear diagrams with `member.moment_array` and Matplotlib for a diagram output.

### Reinforced concrete beam against the stress block [#reinforced-concrete-beam-against-the-stress-block]

`concreteproperties` finds the ultimate moment by strain compatibility. For a singly reinforced section whose bars yield, it must agree with the Whitney rectangular stress block, so the job checks one against the other.

```python
from math import isclose, pi
from concreteproperties.concrete_section import ConcreteSection
from concreteproperties.material import Concrete, SteelBar
from concreteproperties.pre import add_bar_rectangular_array
from concreteproperties.stress_strain_profile import ConcreteLinear, RectangularStressBlock, SteelElasticPlastic
from sectionproperties.pre.library import rectangular_section

# Singly reinforced beam. Units: mm, N, MPa.
width, depth, cover = 300.0, 500.0, 40.0
bar_diameter, bar_count = 20.0, 3
fc, fy, alpha, gamma = 32.0, 500.0, 0.85, 0.80

concrete = Concrete(
    name=f"{fc:g} MPa concrete", density=2.4e-6,
    stress_strain_profile=ConcreteLinear(elastic_modulus=30_100),
    ultimate_stress_strain_profile=RectangularStressBlock(
        compressive_strength=fc, alpha=alpha, gamma=gamma, ultimate_strain=0.003),
    flexural_tensile_strength=3.4, colour="lightgrey",
)
steel = SteelBar(name=f"{fy:g} MPa bar", density=7.85e-6, colour="grey",
                 stress_strain_profile=SteelElasticPlastic(yield_strength=fy, elastic_modulus=200_000, fracture_strain=0.05))

bar_area = pi * bar_diameter**2 / 4
edge = cover + bar_diameter / 2
section = add_bar_rectangular_array(
    geometry=rectangular_section(d=depth, b=width, material=concrete), area=bar_area, material=steel,
    n_x=bar_count, x_s=(width - 2 * edge) / (bar_count - 1), n_y=1, y_s=0, anchor=(edge, edge))
capacity_knm = ConcreteSection(section).ultimate_bending_capacity().m_x / 1e6

# Whitney stress block, assuming the bars yield: Mu = As·fy·(d − a/2), a = As·fy / (α·f'c·b).
steel_area = bar_count * bar_area
block_depth = steel_area * fy / (alpha * fc * width)
hand_knm = steel_area * fy * (depth - edge - block_depth / 2) / 1e6
assert block_depth / gamma < 0.375 * (depth - edge), "Bars may not yield; use the strain-compatibility result"
assert isclose(capacity_knm, hand_knm, rel_tol=0.01), (capacity_knm, hand_knm)

emit_output([
    {"Method": "Strain compatibility (concreteproperties)", "Mu (kN·m)": round(capacity_knm, 1)},
    {"Method": "Whitney stress block (hand)", "Mu (kN·m)": round(hand_knm, 1)},
], kind="table")
```

Both methods give 198.5 kN·m. Swap the materials for a design code’s, such as `AS3600().create_concrete_material(...)`, or call `moment_interaction_diagram()` and `moment_curvature_analysis()` on the same section.

### Cut and fill between two surfaces [#cut-and-fill-between-two-surfaces]

Attach the existing-ground and design-surface DEMs and list them as inputs of the Model Element. The job refuses to compare surfaces on different grids or in non-metric units instead of silently producing a wrong volume.

```python
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import rasterio

with rasterio.open(resolve_external_file("existing-ground")) as existing, \
     rasterio.open(resolve_external_file("design-surface")) as design:
    same_grid = (existing.crs == design.crs and existing.transform == design.transform
                 and existing.shape == design.shape)
    if not same_grid:
        raise ValueError("Resample one surface onto the other's grid with rasterio.warp.reproject first.")
    if existing.crs.linear_units not in ("metre", "meter"):
        raise ValueError(f"Expected a metric CRS, got {existing.crs.linear_units}.")
    ground = existing.read(1, masked=True)
    target = design.read(1, masked=True)
    cell_area_m2 = abs(existing.transform.a * existing.transform.e)
    left, bottom, right, top = existing.bounds

change_m = target - ground
fill_m3 = float(change_m.clip(min=0).sum() * cell_area_m2)
cut_m3 = float((-change_m).clip(min=0).sum() * cell_area_m2)
print(f"Cut {cut_m3:,.0f} m³, fill {fill_m3:,.0f} m³, net {fill_m3 - cut_m3:+,.0f} m³")

limit = float(np.abs(change_m).max())
fig, ax = plt.subplots(figsize=(8, 4.5))
image = ax.imshow(change_m, cmap="RdBu", vmin=-limit, vmax=limit, extent=(left, right, bottom, top))
fig.colorbar(image, ax=ax, label="Fill (+) / cut (−), m")
ax.set(title=f"Cut {cut_m3:,.0f} m³ · Fill {fill_m3:,.0f} m³", xlabel="Easting (m)", ylabel="Northing (m)")
ax.ticklabel_format(useOffset=False, style="plain")
buffer = io.BytesIO()
fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
plt.close(fig)
emit_output(buffer.getvalue(), kind="image", mime_type="image/png", filename="cut-fill.png")
```

On a planar test pair (a 5% slope against a level platform) the result matches the analytic volumes exactly. Mask the result with a site boundary from GeoPandas, or apply bulking and shrinkage factors in a following table.

### Water network against a hand calculation [#water-network-against-a-hand-calculation]

A reservoir feeds two junctions in series. EPANET’s Hazen–Williams pressures are checked against a hand calculation of the same formula.

```python
import wntr

# Reservoir feeding two junctions in series. SI units: m, m³/s.
network = wntr.network.WaterNetworkModel()
network.options.hydraulic.headloss = "H-W"
network.add_reservoir("Source", base_head=60.0)
network.add_junction("J1", base_demand=0.015, elevation=12.0)
network.add_junction("J2", base_demand=0.010, elevation=18.0)
network.add_pipe("P1", "Source", "J1", length=800.0, diameter=0.20, roughness=130)
network.add_pipe("P2", "J1", "J2", length=600.0, diameter=0.15, roughness=130)

results = wntr.sim.EpanetSimulator(network).run_sim()
pressure_m = results.node["pressure"].iloc[0]
flow_m3s = results.link["flowrate"].iloc[0]

def hazen_williams_loss(length, flow, diameter, c=130):
    return 10.667 * length * flow**1.852 / (c**1.852 * diameter**4.871)

head_j1 = 60.0 - hazen_williams_loss(800.0, 0.025, 0.20)
head_j2 = head_j1 - hazen_williams_loss(600.0, 0.010, 0.15)
assert abs(flow_m3s["P1"] - 0.025) < 1e-6
assert abs(pressure_m["J1"] - (head_j1 - 12.0)) < 0.05
assert abs(pressure_m["J2"] - (head_j2 - 18.0)) < 0.05

emit_output([
    {"Junction": name, "Pressure (m)": round(float(pressure_m[name]), 2),
     "Hand check (m)": round(head - elevation, 2)}
    for name, head, elevation in (("J1", head_j1, 12.0), ("J2", head_j2, 18.0))
], kind="table")
```

For a real network, replace the construction with `wntr.network.WaterNetworkModel(resolve_external_file("network-inp"))` and keep a small known sub-network as the regression check.

## Specialist tools in the same review [#specialist-tools-in-the-same-review]

Advanced geotechnical constitutive models, calibrated 2D flood models, and formal code-based design are often run in dedicated packages. Attach their exports, such as result grids, member forces, or report tables, and use the sandbox to place them on the site plan, compare them with the screening models built here, and track the decisions they support. ANUGA is packaged separately from the shared runtime; Landlab covers overland-flow studies inside it.

## Related guides [#related-guides]

* [Architecture](/docs/guides/engineering-toolkit/architecture) for buildings, IFC schedules, and site daylight.
* [Mechanical engineering](/docs/guides/engineering-toolkit/mechanical-engineering) for the geometry-to-FEA pipeline and detailed components.
* [Electrical engineering](/docs/guides/engineering-toolkit/electrical-engineering) for distribution networks and power flow.
* [Engineering Toolkit](/docs/guides/engineering-toolkit) for the building blocks shared by every discipline.