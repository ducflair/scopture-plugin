# Architecture (/docs/guides/engineering-toolkit/architecture)



Architectural work in Scopture usually revolves around a building model and the questions asked of it: how big the rooms are, how much light reaches them, how much energy they use, whether an option fits the site. IFC gives every object a stable identity, and Python lets schedules, studies, and new model content be generated from it and joined back to it.

Use this guide as a map. Pair it with the [civil](/docs/guides/engineering-toolkit/civil-engineering) guide for terrain, drainage, and structures, the [mechanical](/docs/guides/engineering-toolkit/mechanical-engineering) guide for components and building services equipment, or the [electrical](/docs/guides/engineering-toolkit/electrical-engineering) guide for power and PV systems.

## How architectural work maps onto Scopture [#how-architectural-work-maps-onto-scopture]

| Work                                         | In Scopture                                                                                                         |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| The building model                           | An IFC file opened as a Model Element, or build123d parts tagged with their IFC class and emitted with `kind="ifc"` |
| Schedules: rooms, doors, finishes, equipment | Table or XLSX outputs keyed by IFC GlobalId                                                                         |
| Plans, sections, elevations                  | DXF from CAD or ezdxf, DWG converted with `dwgdxf`, and non-destructive Model mode sections of the IFC              |
| Massing and design options                   | Parametric build123d models driven by the [Parameters panel](/docs/concepts/model-parameters)                       |
| Site context                                 | GIS and terrain files read with GeoPandas and Rasterio                                                              |
| Environmental studies                        | Images and tables per room, facade, or option                                                                       |
| Room data sheets, reports, presentations     | Typst documents, and plots arranged with the [sheet plotting layouts](/docs/guides/sheet-plotting-layouts)          |
| Review                                       | Issues anchored to a model location; decisions recorded against the charter                                         |

## What you can reach for [#what-you-can-reach-for]

### BIM [#bim]

| Goal                                                          | Libraries                                                                 | Notes                                                                                     |
| ------------------------------------------------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Read and filter IFC by class, property, and spatial structure | `ifcopenshell`, `ifcopenshell.util.element`, `ifcopenshell.util.selector` | IFC2X3, IFC4, and IFC4X3                                                                  |
| Author building elements                                      | `build123d` with an `ifc` tag on each part                                | Shape the parts as solids and let the tag carry class, storey, and properties             |
| Modify IFC, or author spaces and relationships                | `ifcopenshell.api`, `ifcopenshell.util.shape_builder`                     | Spatial structure, products, geometry, property and quantity sets                         |
| Areas, volumes, and footprints from IFC geometry              | `ifcopenshell.geom`, `ifcopenshell.util.shape`                            | Geometry is returned in metres regardless of project units                                |
| Check models against IDS requirements                         | `ifctester`                                                               | Attached `.ids` files or requirements written in Python; HTML, JSON, ODS, and BCF reports |
| Clash and clearance checks                                    | `ifcclash`, `ifcopenshell.geom`, `trimesh`                                | Hard and clearance clashes between models or element groups                               |
| Compare model revisions                                       | `ifcdiff`                                                                 | Added, deleted, and changed elements between two IFC files                                |
| Repair and transform models                                   | `ifcpatch`                                                                | Recipes to extract, merge, offset, reproject, convert units, and optimise                 |
| Classifications and property sets                             | `ifcopenshell.api.classification`, `ifcopenshell.api.pset`                | Enrich exported models with project data                                                  |
| Other XML exchange formats                                    | `lxml`                                                                    | gbXML and similar schemas                                                                 |

### Form, plans, and site [#form-plans-and-site]

| Goal                                                | Libraries                         | Notes                                                        |
| --------------------------------------------------- | --------------------------------- | ------------------------------------------------------------ |
| Building elements, massing, facades, and components | `build123d`                       | Exact solids with volumes and areas, exported to IFC or STEP |
| Plan polygons: areas, setbacks, offsets, overlaps   | `shapely`                         | Gross and net areas, efficiency ratios                       |
| CAD backgrounds and plan linework                   | `ezdxf`, `dwgdxf`                 | Layers, blocks, scaled output                                |
| Site context, zoning layers, terrain                | `geopandas`, `pyproj`, `rasterio` | Reproject everything into the project CRS first              |
| Visibility, overshadowing, solar envelopes          | `trimesh`, `pvlib`                | Ray casting against site and building meshes                 |
| Circulation and travel distances                    | `networkx`, `shapely`             | Graphs of rooms, doors, and routes                           |

### Environment and comfort [#environment-and-comfort]

| Goal                                          | Libraries                  | Notes                                                                        |
| --------------------------------------------- | -------------------------- | ---------------------------------------------------------------------------- |
| Sun position and irradiance                   | `pvlib`                    | Sun paths, shading hours, facade and roof irradiation                        |
| Daylight: illuminance, daylight factor, glare | `pyradiance`               | Runs the Radiance programs bundled with the environment                      |
| Whole-building energy                         | `pyenergyplus-lbnl`        | EnergyPlus API and executable, driven from a prepared model and weather file |
| Quick thermal models                          | `scipy`, `control`         | Resistance–capacitance networks for early options                            |
| Thermal bridges and wall assemblies           | `FiPy`, `scikit-fem`, `ht` | 2D conduction through junctions and layers                                   |
| Psychrometrics and comfort                    | `psychrolib`, `CoolProp`   | Moist-air states, dew points, condensation risk                              |
| Room acoustics                                | `pyroomacoustics`          | Reverberation and impulse responses                                          |
| Ventilation and wind exploration              | `phiflow`, `pylbm`         | 2D and 3D flow prototypes                                                    |
| Ground-source heat                            | `pygfunction`              | Borehole field sizing                                                        |

### Options, cost, and documentation [#options-cost-and-documentation]

| Goal                           | Libraries                        | Notes                                                      |
| ------------------------------ | -------------------------------- | ---------------------------------------------------------- |
| Multi-objective option studies | `pymoo`, `SALib`                 | Daylight against energy against area, and what drives each |
| Schedules and cost plans       | `pandas`, `openpyxl`, `ironcalc` | Formula-driven workbooks that can be checked in the job    |
| Room data sheets and reports   | `typst`                          | Generated from the same schedule data                      |

## Patterns that compose well [#patterns-that-compose-well]

* **IFC as the spine.** Key every schedule, study result, and issue to the IFC GlobalId. Results then stay attached to the right room or element when the model is re-exported.
* **Options as parameters.** A massing module with grid, storey count, and floor-to-floor height can drive the massing model, an area table, and a sun or shadow study together.
* **Add what the export lacks.** When an IFC arrives without spaces, quantities, or classifications, add them in Python and emit a derived IFC. The original file stays untouched as the source.
* **Studies per room, not per model.** Build daylight sensor grids or thermal zones from each `IfcSpace` footprint and report results by GlobalId, so findings land in the room schedule.
* **Requirements as IDS.** Keep the project’s information requirements in an IDS file attached to the drawing and validate every model revision against it. Failures keyed by GlobalId become issues on the elements concerned.
* **Rules as code.** Express minimum room areas, glazing ratios, or travel distances as functions in a shared module and run them against every option. They are review aids that make it obvious where to look.
* **Plans from either direction.** Overlay CAD plans on the IFC, or produce plan linework from model geometry, and use Model mode clipping for sections without cutting the model.

## Worked examples [#worked-examples]

Each example runs as written in the Python sandbox and checks itself before emitting anything.

### Model in build123d, describe it in IFC [#model-in-build123d-describe-it-in-ifc]

Shape every part in build123d, then say what it is with an `ifc` tag. `emit_output(..., kind="ifc")` writes one IFC product per part, and exporting a parametric model to IFC uses the same tags.

```python
from build123d import Align, Box, Color, Compound, Cylinder, GeomType, Pos, fillet

BASE = (Align.MIN, Align.MIN, Align.MIN)
length, thickness, height = 6000, 300, 3000  # millimetres

wall = Box(length, thickness, height, align=BASE)
wall -= Pos(1800, 0, 900) * Box(1500, thickness, 1200, align=BASE)
wall.label, wall.color = "South wall", Color("Bisque")
wall.ifc = {
    "class": "IfcWall",
    "properties": {"Pset_WallCommon": {"IsExternal": True, "LoadBearing": True, "FireRating": "REI 60"}},
}

column = Pos(length + 600, thickness / 2, 0) * Cylinder(150, height, align=(Align.CENTER, Align.CENTER, Align.MIN))
column = fillet(column.edges().filter_by(GeomType.CIRCLE), 20)
column.label, column.ifc = "Column C1", {"class": "IfcColumn"}

slab = Pos(-300, -300, -250) * Box(length + 1500, 4000, 250, align=BASE)
slab.label, slab.ifc = "Ground slab", {"class": "IfcSlab"}

ground_floor = Compound(label="Ground floor", children=[slab, wall, column])
ground_floor.ifc = {"storey": "Ground floor"}

emit_output(ground_floor, kind="ifc", filename="ground-floor.ifc")
```

| Tag key      | Meaning                                                                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------- |
| `class`      | Any IFC4 element class, such as `IfcWall`, `IfcDoor`, or `IfcBeam`. Parts without one become `IfcBuildingElementProxy` |
| `storey`     | Storey name. Set it on an assembly to place everything inside it                                                       |
| `properties` | Property sets as `{"Pset_WallCommon": {"FireRating": "REI 60"}}`                                                       |
| `name`       | Product name. Defaults to the part’s `label`                                                                           |

A `class` on an assembly makes the whole assembly one product, which suits a stair or a window made of several solids. Set the tag after the last boolean or fillet, because those operations return a new shape. Model in millimetres.

Curved surfaces are written as fine facets, and other BIM tools open the parts as fixed shapes. Use native IfcOpenShell geometry, as below, when someone must edit wall lengths or profiles in another tool.

### Author a small IFC model [#author-a-small-ifc-model]

Rooms are defined as data, then written as `IfcSpace` objects with geometry and quantities in a proper spatial structure. IfcOpenShell’s default project length unit is the millimetre, so this model assigns metres explicitly to match its coordinates.

```python
import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.context
import ifcopenshell.api.geometry
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.api.unit
from ifcopenshell.util.shape_builder import ShapeBuilder

storey_height_m = 3.2
rooms = [  # name, x, y, width, depth (m)
    ("Studio", 0.0, 0.0, 6.0, 4.5),
    ("Meeting", 6.0, 0.0, 3.5, 4.5),
    ("Corridor", 0.0, 4.5, 9.5, 1.8),
]

model = ifcopenshell.file(schema="IFC4")
project = ifcopenshell.api.root.create_entity(model, ifc_class="IfcProject", name="Studio fit-out")
metre = ifcopenshell.api.unit.add_si_unit(model, unit_type="LENGTHUNIT")
square_metre = ifcopenshell.api.unit.add_si_unit(model, unit_type="AREAUNIT")
ifcopenshell.api.unit.assign_unit(model, units=[metre, square_metre])  # the default is millimetres
model_context = ifcopenshell.api.context.add_context(model, context_type="Model")
body = ifcopenshell.api.context.add_context(
    model, context_type="Model", context_identifier="Body", target_view="MODEL_VIEW", parent=model_context)

site = ifcopenshell.api.root.create_entity(model, ifc_class="IfcSite", name="Site")
building = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBuilding", name="Building")
storey = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBuildingStorey", name="Level 1")
ifcopenshell.api.aggregate.assign_object(model, products=[site], relating_object=project)
ifcopenshell.api.aggregate.assign_object(model, products=[building], relating_object=site)
ifcopenshell.api.aggregate.assign_object(model, products=[storey], relating_object=building)

builder = ShapeBuilder(model)
for name, x, y, width, depth in rooms:
    space = ifcopenshell.api.root.create_entity(model, ifc_class="IfcSpace", name=name)
    outline = builder.polyline([(x, y), (x + width, y), (x + width, y + depth), (x, y + depth)], closed=True)
    solid = builder.extrude(builder.profile(outline), magnitude=storey_height_m)
    ifcopenshell.api.geometry.assign_representation(
        model, product=space, representation=builder.get_representation(body, [solid]))
    ifcopenshell.api.aggregate.assign_object(model, products=[space], relating_object=storey)
    quantities = ifcopenshell.api.pset.add_qto(model, product=space, name="Qto_SpaceBaseQuantities")
    ifcopenshell.api.pset.edit_qto(model, qto=quantities, properties={
        "NetFloorArea": width * depth, "Height": storey_height_m})

print(f"{len(model.by_type('IfcSpace'))} spaces, {sum(r[3] * r[4] for r in rooms):.2f} m² total")
emit_output(model, kind="ifc", filename="studio-fit-out.ifc")
```

The same approach adds walls, slabs, and openings with the `ifcopenshell.api` geometry and modelling functions, or adds spaces to an exported model that lacks them.

### Space schedule from any IFC [#space-schedule-from-any-ifc]

Attach an IFC, list it as an input, and replace `building-ifc` with its file ID. The schedule compares the exported area quantity with the area measured from geometry, so missing or stale quantities are visible immediately.

```python
import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as element
import ifcopenshell.util.shape as shape
import ifcopenshell.util.unit as unit

model = ifcopenshell.open(resolve_external_file("building-ifc"))
spaces = model.by_type("IfcSpace")
if not spaces:
    raise ValueError("No IfcSpace objects: check the authoring tool's IFC export settings.")

area_to_m2 = unit.calculate_unit_scale(model, "AREAUNIT")  # exported quantities use project units
settings = ifcopenshell.geom.settings()
settings.set("use-world-coords", True)

rows = []
for space in spaces:
    storey = element.get_aggregate(space) or element.get_container(space)
    exported = element.get_psets(space, qtos_only=True).get("Qto_SpaceBaseQuantities", {}).get("NetFloorArea")
    exported = exported * area_to_m2 if exported is not None else None
    geometry = ifcopenshell.geom.create_shape(settings, space).geometry  # always SI metres
    measured = shape.get_footprint_area(geometry)
    rows.append({
        "IFC GlobalId": space.GlobalId,
        "Storey": storey.Name if storey else "",
        "Name": space.Name or "",
        "Exported area (m²)": round(exported, 2) if exported is not None else None,
        "Geometry area (m²)": round(measured, 2),
        "Check": "OK" if exported and abs(exported - measured) <= 0.02 * measured else "Review",
    })

rows.sort(key=lambda row: (row["Storey"], row["Name"]))
emit_output(rows, kind="table", filename="space-schedule.json")
```

Run against the model from the previous example, every row reports matching areas. Swap `IfcSpace` for `IfcDoor`, `IfcWindow`, or any other class and read the property sets you need; emit an XLSX workbook instead when the schedule feeds a cost plan.

### Check a model against information requirements [#check-a-model-against-information-requirements]

Requirements written with `ifctester` follow the buildingSMART IDS standard, so the same checks can be exchanged as an `.ids` file. Attach one and load it with `ids.open(resolve_external_file(file_id))` instead of defining it in code.

```python
import ifcopenshell
from ifctester import ids

requirements = ids.Ids(title="Room data requirements")
for name, facet in (
    ("Spaces are named", ids.Attribute(name="Name", cardinality="required")),
    ("Spaces carry a net floor area", ids.Property(
        propertySet="Qto_SpaceBaseQuantities", baseName="NetFloorArea", cardinality="required")),
    ("Spaces state whether they are external", ids.Property(
        propertySet="Pset_SpaceCommon", baseName="IsExternal", cardinality="required")),
):
    specification = ids.Specification(name=name, ifcVersion=["IFC4"])
    specification.applicability.append(ids.Entity(name="IFCSPACE"))
    specification.requirements.append(facet)
    requirements.specifications.append(specification)

model = ifcopenshell.open(resolve_external_file("building-ifc"))
requirements.validate(model)

rows = []
for specification in requirements.specifications:
    passed, failed = specification.passed_entities, specification.failed_entities
    assert len(passed) + len(failed) == len(model.by_type("IfcSpace"))
    rows.append({
        "Requirement": specification.name, "Passed": len(passed), "Failed": len(failed),
        "Failing GlobalIds": ", ".join(sorted(entity.GlobalId for entity in failed)),
    })
emit_output(rows, kind="table", filename="ids-check.json")
```

Run against the model authored above, the first two requirements pass and the third fails for every space, listing the GlobalIds to fix. Use `ifctester.reporter.Html` or `reporter.Bcf` for a report that other BIM tools can open.

### Sun path for a site [#sun-path-for-a-site]

Solstice and equinox sun paths are the base for shading, overshadowing, and facade studies. The job checks that the equinox noon altitude is close to 90° minus the latitude.

```python
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pvlib

latitude, longitude, timezone = 38.72, -9.14, "Europe/Lisbon"
dates = {"June solstice": "2026-06-21", "Equinox": "2026-03-20", "December solstice": "2026-12-21"}

fig, ax = plt.subplots(subplot_kw={"projection": "polar"}, figsize=(6, 6))
ax.set(theta_zero_location="N", theta_direction=-1, rlim=(90, 0), rlabel_position=225)
for label, day in dates.items():
    times = pd.date_range(f"{day} 04:00", f"{day} 22:00", freq="10min", tz=timezone)
    sun = pvlib.solarposition.get_solarposition(times, latitude, longitude)
    up = sun[sun.apparent_elevation > 0]
    ax.plot(np.radians(up.azimuth), up.apparent_elevation, label=label)

noon = pvlib.solarposition.get_solarposition(pd.date_range("2026-03-20", periods=1440, freq="1min", tz=timezone), latitude, longitude)
peak = noon.apparent_elevation.max()
assert abs(peak - (90 - latitude)) < 1.0, peak  # equinox noon altitude ≈ 90° − latitude

ax.set_title(f"Sun path, {latitude:.2f}° N")
ax.legend(loc="lower left", bbox_to_anchor=(-0.1, -0.12), frameon=False)
buffer = io.BytesIO()
fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
plt.close(fig)
emit_output(buffer.getvalue(), kind="image", mime_type="image/png", filename="sun-path.png")
```

Feed the same solar vectors into `trimesh` ray casts against site and building meshes for sunlight hours or overshadowing, or into `pvlib` irradiance models for facade and roof studies.

## Specialist tools in the same review [#specialist-tools-in-the-same-review]

Formal energy compliance models, certified daylight and fire assessments, and regulatory checks depend on project-specific rules and accepted tools. Run them in those tools, attach their models and reports, and use the sandbox to connect their results to rooms by GlobalId, compare options, and track the decisions they inform.

## Related guides [#related-guides]

* [Civil engineering](/docs/guides/engineering-toolkit/civil-engineering) for terrain, earthworks, drainage, and structural frames.
* [Mechanical engineering](/docs/guides/engineering-toolkit/mechanical-engineering) for components, FEA, and thermal-fluid sizing.
* [Electrical engineering](/docs/guides/engineering-toolkit/electrical-engineering) for distribution, PV, and storage.
* [Engineering Toolkit](/docs/guides/engineering-toolkit) for the building blocks shared by every discipline.