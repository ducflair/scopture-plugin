# Mechanical Engineering (/docs/guides/engineering-toolkit/mechanical-engineering)



Mechanical work in Scopture usually starts from exact geometry and branches into everything that depends on it: drawings, fits, mass, stress, motion, heat, and manufacturing. The same applies to machines, robots, and marine equipment. Python Model Elements let one design source drive all of those views, so a change to a dimension reaches the 3D model, the drawing, and the analysis together.

Use this guide as a map. Combine what is here with the [aerospace](/docs/guides/engineering-toolkit/aerospace-engineering) guide for lofted surfaces and mass properties, the [electrical](/docs/guides/engineering-toolkit/electrical-engineering) guide for enclosures and boards, or the [civil](/docs/guides/engineering-toolkit/civil-engineering) guide when a part meets a structure.

## How mechanical work maps onto Scopture [#how-mechanical-work-maps-onto-scopture]

| Work                                             | In Scopture                                                                                                                                           |
| ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| A part, a part family, or an assembly            | A Python Model Element using build123d, emitted with `kind="parametric"`. Top-level dimensions become [parameters](/docs/concepts/model-parameters)   |
| Supplier or legacy CAD                           | A STEP file opened directly as a Model Element, or imported into Python with `import_step(resolve_external_file(id))` to measure, modify, or position |
| Detail drawings, flat patterns, cutting profiles | DXF projected or sectioned from the 3D model, or authored with ezdxf                                                                                  |
| Analysis results                                 | An image for fields and plots, a table for governing values, an XLSX sheet for auditable hand calculations                                            |
| Calculation package                              | A Typst Document Element or a PDF output                                                                                                              |
| Design review                                    | Model mode measurement, sectioning, and saved views; issues anchored to an exact model location                                                       |
| Delivery                                         | STEP from Share or Model mode; STL from `scopture export --format stl` or the MCP `export_asset` tool                                                 |

## What you can reach for [#what-you-can-reach-for]

### Geometry and CAD [#geometry-and-cad]

| Goal                                                                             | Libraries                                                                                     | Notes                                                                                                    |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Solids from sketches, extrusions, revolves, lofts, sweeps, fillets, and chamfers | `build123d`                                                                                   | Builder and algebra styles both work; mix them freely                                                    |
| Standard parts: screws, nuts, washers, bearings, gears, threads, pipes           | `bd_warehouse`                                                                                | ISO and ASME catalogues with clearance and tap-hole data                                                 |
| Assemblies with named parts and joints                                           | `build123d` (`Compound(children=...)`, rigid, revolute, linear, cylindrical, and ball joints) | Part labels appear in the Model mode hierarchy                                                           |
| Freeform and curve-network surfaces                                              | `ocp_gordon`, `nanocct`                                                                       | For skins and blends that lofts cannot describe                                                          |
| Low-level B-Rep work: healing, exact distances, topology queries                 | `nanocct`                                                                                     | build123d exposes nanocct shapes through `.wrapped`. Kernel calls return C++ output parameters in tuples |
| STEP, BREP, and STL exchange                                                     | `build123d`                                                                                   | `import_step`, `export_step`, `export_stl`                                                               |
| Mesh checks, ray casting, mesh mass properties                                   | `trimesh`                                                                                     | Watertightness, wall-thickness probes, interference on meshes                                            |
| Robust mesh booleans                                                             | `manifold3d`                                                                                  | Guaranteed manifold results on tessellated geometry                                                      |
| Sections and 2D views from 3D                                                    | `build123d` (`section`, `drawing_view`, `ExportDXF`, `ExportSVG`)                             | Visible and hidden edges on separate layers                                                              |
| DXF authoring with layers, blocks, dimensions, and hatches                       | `ezdxf`                                                                                       | Read existing drawings with `ezdxf.readfile`                                                             |

### Structures and solids [#structures-and-solids]

| Goal                                                                      | Libraries                                    | Notes                                                                           |
| ------------------------------------------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------- |
| Section properties and section stresses                                   | `sectionproperties`                          | Arbitrary and composite sections, torsion and warping constants, plastic moduli |
| Frames, trusses, and plates                                               | `PyNiteFEA` (`from Pynite import FEModel3D`) | Load combinations, P–Delta, tension- or compression-only members, springs       |
| Custom finite elements: 2D and 3D elasticity, modal, buckling, conduction | `scikit-fem`, `scipy`                        | Write the weak form you need; assemble and solve sparse systems                 |
| Large deformation and hyperelastic materials                              | `felupe`                                     | Seals, rubber mounts, snap fits                                                 |
| Meshes from STEP                                                          | `gmsh`, `netgen-mesher`                      | Physical groups, size fields, local refinement                                  |
| Large sparse solves                                                       | `pyamg`, `scipy.sparse`                      | Algebraic multigrid preconditioning                                             |
| Field visualisation                                                       | `pyvista`                                    | Off-screen screenshots, slices, contours, warped shapes                         |
| Topology and shape exploration                                            | `scikit-fem`, `pymoo`                        | Candidate layouts to inform a design                                            |

### Motion, vibration, and control [#motion-vibration-and-control]

| Goal                                                         | Libraries                             | Notes                                                                         |
| ------------------------------------------------------------ | ------------------------------------- | ----------------------------------------------------------------------------- |
| Multibody dynamics with joints, contact, and flexible bodies | `exudyn`                              | Linkages, cams, mechanisms, deployable structures                             |
| Kinematics and equations of motion                           | `sympy`, `scipy.integrate`            | Derive symbolically, integrate numerically                                    |
| Robot arms: kinematics, Jacobians, trajectories, dynamics    | `roboticstoolbox-python`              | Built-in models such as the Puma 560 and Panda, or your own DH and ETS chains |
| Servo loops and drives                                       | `control`                             | Transfer functions, state space, Bode and step responses                      |
| Vibration and measured signals                               | `scipy.signal`, `numpy.fft`, `pandas` | Spectra, filters, order tracking                                              |

### Thermal and fluid systems [#thermal-and-fluid-systems]

| Goal                                            | Libraries            | Notes                                                                   |
| ----------------------------------------------- | -------------------- | ----------------------------------------------------------------------- |
| Pipe and duct networks, fittings, valves, pumps | `fluids`             | Friction factors, loss coefficients, compressible flow                  |
| Heat exchangers and convection                  | `ht`                 | Effectiveness–NTU, correlations, insulation                             |
| Fluid, refrigerant, and humid-air properties    | `CoolProp`, `thermo` | Real-fluid states for cycles and sizing                                 |
| Conduction and transport in parts               | `FiPy`, `scikit-fem` | Transient heating, cooling, diffusion                                   |
| Flow fields                                     | `phiflow`, `pylbm`   | Incompressible flow and lattice Boltzmann studies                       |
| Floating and submerged bodies in waves          | `capytaine`          | Added mass, radiation damping, and wave excitation by boundary elements |
| Combustion and reacting mixtures                | `cantera`            | Equilibrium, kinetics, reactors                                         |

### Durability, variability, and optimisation [#durability-variability-and-optimisation]

| Goal                                | Libraries                             | Notes                                               |
| ----------------------------------- | ------------------------------------- | --------------------------------------------------- |
| Fatigue from load histories         | `rainflow`, `pylife`                  | Cycle counting, S–N curves, cumulative damage       |
| Tolerance stack-ups and reliability | `numpy`, `openturns`                  | Monte Carlo, distributions, FORM and SORM           |
| Which parameters matter             | `SALib`                               | Sobol and Morris sensitivity                        |
| Design optimisation                 | `scipy.optimize`, `pymoo`, `openmdao` | Single and multi-objective searches, coupled models |

### Inspection and manufacturing [#inspection-and-manufacturing]

| Goal                           | Libraries                            | Notes                                                                |
| ------------------------------ | ------------------------------------ | -------------------------------------------------------------------- |
| Compare a scan with the design | `open3d`, `laspy`, `trimesh`         | Registration and deviation maps                                      |
| Manufacturability checks       | `build123d`, `trimesh`, `manifold3d` | Minimum thickness, draft against a pull direction, overhangs         |
| BOMs and calculation sheets    | `pandas`, `openpyxl`, `ironcalc`     | `ironcalc` evaluates formulas so the sheet can be checked in the job |
| Reports                        | `typst`, `python-docx`               | Reference the tables and images the models produce                   |

## Patterns that compose well [#patterns-that-compose-well]

* **A part family from one module.** Keep dimensions, materials, and the function that builds the geometry in a logic-only Model Element. Every view imports it, so the Parameters panel drives the whole family.
* **Drawings that follow the model.** Project or section the same solid into DXF views. When a hole moves, the drawing moves with it, and hidden-line layers stay consistent.
* **Prove the solver, then point it at the part.** Run the analysis pipeline on a case with a known answer, assert agreement, then swap in the module’s geometry and real loads. The [FEA example](#fea-proved-on-a-reference-case) does exactly this.
* **Hardware from catalogues.** Pull screws, bearings, and gears from `bd_warehouse` sized by the same parameters as the part, so hole diameters, fits, and the BOM follow the hardware.
* **Fit and motion in one assembly.** Name parts and joints, step a joint through its range, and record minimum clearances with exact shape distances. Use Model mode clipping to inspect sections without cutting the geometry.
* **Explore a design space.** A drawing-level job can sweep the module’s parameters, evaluate each case, and emit a trade-off plot or table. Writing chosen values back is a normal drawing update to the parameter element’s source.
* **Treat variability as data.** Sample tolerances, loads, or material properties, run the model per sample, and publish percentiles rather than one nominal value.
* **Keep a calculation package live.** A Typst document can reference the tables and images that the models regenerate, so the report always matches the design.

## Worked examples [#worked-examples]

The five Model Elements below form one dependency graph: a shared module and four rendering roots. Each runs as written in the Python sandbox. The module is labelled `bracket` here; use the editor’s import completion to insert its stable module name in your drawing.

### Shared bracket module [#shared-bracket-module]

This element emits nothing. It exposes parameters, a geometry function, and an independent expected value for checking.

```python
from math import pi
from build123d import Align, Box, Cylinder, GridLocations, Pos, Rot

width_mm = 50.0
base_length_mm = 70.0
flange_height_mm = 50.0
thickness_mm = 5.0
hole_diameter_mm = 6.6
hole_pitch_mm = 30.0

MIN = (Align.MIN, Align.CENTER, Align.MIN)


def build_bracket():
    base = Box(base_length_mm, width_mm, thickness_mm, align=MIN)
    flange = Box(thickness_mm, width_mm, flange_height_mm, align=MIN)
    hole = Cylinder(hole_diameter_mm / 2, thickness_mm, align=(Align.CENTER, Align.CENTER, Align.MIN))
    base_holes = [Pos(base_length_mm * 0.6, 0, 0) * loc * hole
                  for loc in GridLocations(0, hole_pitch_mm, 1, 2)]
    flange_holes = [Pos(0, 0, flange_height_mm * 0.6) * loc * Rot(0, 90, 0) * hole
                    for loc in GridLocations(0, hole_pitch_mm, 1, 2)]
    bracket = base + flange - base_holes - flange_holes
    bracket.label = "Angle bracket"
    return bracket


def expected_volume_mm3():
    section_mm2 = base_length_mm * thickness_mm + (flange_height_mm - thickness_mm) * thickness_mm
    holes_mm3 = 4 * pi * (hole_diameter_mm / 2) ** 2 * thickness_mm
    return section_mm2 * width_mm - holes_mm3
```

### 3D model [#3d-model]

```python
from math import isclose
from duc_model.bracket import build_bracket, expected_volume_mm3

bracket = build_bracket()
assert isclose(bracket.volume, expected_volume_mm3(), rel_tol=1e-6), bracket.volume
emit_output(bracket, kind="parametric")
```

### Assembly with standard fasteners [#assembly-with-standard-fasteners]

ISO 4762 socket-head screws from `bd_warehouse` go into the bracket’s holes. The job checks the holes against the screw’s normal clearance fit and confirms that no screw interferes with the bracket.

```python
from build123d import Compound, Pos, Rot
from bd_warehouse.fastener import SocketHeadCapScrew
from duc_model.bracket import (base_length_mm, build_bracket, flange_height_mm, hole_diameter_mm,
                               hole_pitch_mm, thickness_mm)

screw = SocketHeadCapScrew(size="M6-1", length=16, fastener_type="iso4762", simple=True)
assert hole_diameter_mm >= screw.clearance_hole_diameters["Normal"], "Holes are tighter than the normal clearance fit"

bracket = build_bracket()
rows = (-hole_pitch_mm / 2, hole_pitch_mm / 2)
# Heads seat on the inside faces; shanks run through the base and the flange.
screws = [Pos(base_length_mm * 0.6, y, thickness_mm) * screw for y in rows]
screws += [Pos(thickness_mm, y, flange_height_mm * 0.6) * Rot(0, 90, 0) * screw for y in rows]
for index, placed in enumerate(screws, 1):
    assert (bracket & placed).volume < 1e-3, f"Screw {index} interferes with the bracket"
    placed.label = f"M6x16 ISO 4762 ({index})"

emit_output(Compound(label="Bracket assembly", children=[bracket, *screws]), kind="parametric")
```

Each screw appears as a named part in the Model mode hierarchy. Swap in `HexNut`, `PlainWasher`, or a bearing from `bd_warehouse.bearing`, and list the parts in a table for the BOM.

### Orthographic views as DXF [#orthographic-views-as-dxf]

Each camera looks at the part’s centre along an axis, so the views are true orthographic projections. The views are arranged in third-angle layout, with visible and hidden edges on separate layers.

```python
from build123d import Compound, ExportDXF, LineType, Pos, Unit, Vector
from duc_model.bracket import build_bracket

bracket = build_bracket()
center = bracket.bounding_box().center()
gap_mm = 20.0

# Third-angle layout: front view at the origin, top view above it, right view beside it.
views = {"Front": ((0, -1, 0), (0, 0, 1)), "Top": ((0, 0, 1), (0, 1, 0)), "Right": ((1, 0, 0), (0, 0, 1))}
projected = {
    name: bracket.drawing_view(center + Vector(*direction) * 1000, up=up, look_at=center)
    for name, (direction, up) in views.items()
}

def bounds(name):
    visible, _ = projected[name]
    return Compound(children=visible).bounding_box()

front = bounds("Front")
offsets = {
    "Front": (0, 0),
    "Top": (front.min.X - bounds("Top").min.X, front.max.Y - bounds("Top").min.Y + gap_mm),
    "Right": (front.max.X - bounds("Right").min.X + gap_mm, front.min.Y - bounds("Right").min.Y),
}

dxf = ExportDXF(unit=Unit.MM)
dxf.add_layer("Visible")
dxf.add_layer("Hidden", line_type=LineType.HIDDEN)
for name, (visible, hidden) in projected.items():
    shift = Pos(*offsets[name])
    dxf.add_shape([shift * edge for edge in visible], layer="Visible")
    dxf.add_shape([shift * edge for edge in hidden], layer="Hidden")
dxf.write("bracket-views.dxf")
emit_output(kind="dxf", path="bracket-views.dxf")
```

Add a section view with `section(bracket, Plane.XZ)`, an isometric with a diagonal camera direction, or dimensions and a title block with `ezdxf` after loading the written file.

### FEA proved on a reference case [#fea-proved-on-a-reference-case]

This study runs the full chain from exact geometry to a field image: build123d, STEP, Gmsh, scikit-fem, and PyVista. It analyses a slender cantilever first because beam theory gives its tip deflection. On the default mesh the result is within 1% of the reference.

```python
import numpy as np
import gmsh
import pyvista as pv
from build123d import Align, Box, export_step
from skfem import (Basis, ElementTetP2, ElementVector, FacetBasis, LinearForm, MeshTet,
                   asm, condense, solve)
from skfem.models.elasticity import lame_parameters, linear_elasticity

# Reference case: steel cantilever, millimetres, newtons, megapascals.
length, width, height = 200.0, 20.0, 10.0
modulus, poisson, tip_load = 210_000.0, 0.3, 100.0

bar = Box(length, width, height, align=(Align.MIN, Align.CENTER, Align.CENTER))
export_step(bar, "bar.step")

gmsh.initialize()
gmsh.option.setNumber("General.Terminal", 0)
gmsh.model.occ.importShapes("bar.step")
gmsh.model.occ.synchronize()
gmsh.option.setNumber("Mesh.MeshSizeMax", 4.0)
gmsh.model.mesh.generate(3)
gmsh.write("bar.msh")
gmsh.finalize()

mesh = MeshTet.load("bar.msh")
basis = Basis(mesh, ElementVector(ElementTetP2()))
stiffness = asm(linear_elasticity(*lame_parameters(modulus, poisson)), basis)

tip = FacetBasis(mesh, basis.elem, facets=mesh.facets_satisfying(lambda x: np.isclose(x[0], length)))
@LinearForm
def shear_traction(v, w):
    return -tip_load / (width * height) * v[2]

load = asm(shear_traction, tip)
clamped = basis.get_dofs(lambda x: np.isclose(x[0], 0.0))
u = solve(*condense(stiffness, load, D=clamped))

uz = u[basis.nodal_dofs[2]]
tip_nodes = np.isclose(mesh.p[0], length)
fem_mm = uz[tip_nodes].mean()
beam_mm = -tip_load * length**3 / (3 * modulus * width * height**3 / 12)
print(f"FEM {fem_mm:.4f} mm, beam theory {beam_mm:.4f} mm, ratio {fem_mm / beam_mm:.3f}")
assert abs(fem_mm / beam_mm - 1) < 0.03

displacement = np.stack([u[basis.nodal_dofs[i]] for i in range(3)], axis=1)
grid = pv.UnstructuredGrid({pv.CellType.TETRA: mesh.t.T}, mesh.p.T)
grid.point_data["Displacement (mm)"] = np.linalg.norm(displacement, axis=1)
grid.point_data["u"] = displacement
plotter = pv.Plotter(off_screen=True, window_size=(1200, 600))
plotter.add_mesh(grid.warp_by_vector("u", factor=20), scalars="Displacement (mm)", show_edges=True)
plotter.view_isometric()
plotter.screenshot("cantilever.png")
emit_output(kind="image", path="cantilever.png", mime_type="image/png")
```

To study the bracket, import `build_bracket` in place of `bar`, select the bolt-hole faces for the supports and loads, and halve `Mesh.MeshSizeMax` once to confirm the result has settled. The same chain also produces modal shapes through `scipy.sparse.linalg.eigsh` on the stiffness and mass matrices, or temperature fields with a scalar element.

## Specialist solvers in the same review [#specialist-solvers-in-the-same-review]

Contact-rich assemblies, plasticity and fracture, crash, and validated turbulent CFD are usually run in dedicated, qualified solvers. Bring them into the same review: attach their result files, read them with `meshio` or `pyvista`, render the fields next to the geometry they describe, and compare them with the screening models built here. Disagreement between the two is often the most useful review finding.

## Related guides [#related-guides]

* [Civil engineering](/docs/guides/engineering-toolkit/civil-engineering) for frames, connections to structures, and foundations.
* [Electrical engineering](/docs/guides/engineering-toolkit/electrical-engineering) for board-to-enclosure fit with KiCad STEP output.
* [Aerospace engineering](/docs/guides/engineering-toolkit/aerospace-engineering) for lofted surfaces and inertia tensors.
* [Engineering Toolkit](/docs/guides/engineering-toolkit) for the building blocks shared by every discipline.