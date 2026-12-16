# Engineering Toolkit (/docs/guides/engineering-toolkit)



These guides describe Scopture’s Python environment from the point of view of an engineering discipline: what is installed, how it connects to the drawing, and which patterns tend to work well. They are maps, not procedures. Every library in the sandbox is available to every discipline, the patterns combine freely, and real projects cross the boundaries between guides all the time: a bracket bolts to a steel frame, a circuit board sits in an enclosure, a building stands on terrain.

The same environment serves an engineer writing Python in a Model Element and an AI agent working through the [MCP server](/docs/automation/mcp-tool) or the [CLI](/docs/automation/cli-tool). Read the guide closest to the problem, borrow from the others, and treat each list as a starting point rather than a boundary.

<Cards>
  <Card title="Architecture" href="/docs/guides/engineering-toolkit/architecture">
    BIM authoring, queries, and IDS checks, massing, plans and sections, daylight, energy, comfort, and acoustics.
  </Card>

  <Card title="Civil engineering" href="/docs/guides/engineering-toolkit/civil-engineering">
    Survey and terrain, earthworks, steel and concrete structures, ground models, water networks, drainage, and flooding.
  </Card>

  <Card title="Mechanical engineering" href="/docs/guides/engineering-toolkit/mechanical-engineering">
    Parametric parts, standard hardware, drawings from 3D, FEA, mechanisms and robots, thermal and fluid systems.
  </Card>

  <Card title="Electrical engineering" href="/docs/guides/engineering-toolkit/electrical-engineering">
    Circuits as code, SPICE simulation, schematics, PCBs and fabrication outputs, power systems, RF, and batteries.
  </Card>

  <Card title="Aerospace engineering" href="/docs/guides/engineering-toolkit/aerospace-engineering">
    Airframe geometry, mass properties, airfoils and aerodynamics, structures, propulsion, controls, and orbits.
  </Card>
</Cards>

## The building blocks [#the-building-blocks]

Every discipline guide uses the same small set of Scopture mechanisms. Knowing them makes most engineering tasks a matter of choosing libraries.

| When you want to…                                | Use                                                                                                                             | Notes                                                                                                                                                       |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keep a design source that can regenerate         | A Python Model Element                                                                                                          | Top-level literals become controls in the [Parameters panel](/docs/concepts/model-parameters)                                                               |
| Share values, rules, or geometry between outputs | A logic-only Model Element imported as `duc_model.<element-id>`                                                                 | Dependants are marked stale and regenerate when it changes. See [Model Element Modularization](https://duc.ducflair.com/docs/concepts/model-modularization) |
| Show a result                                    | `emit_output(...)`, once per rendering root                                                                                     | The `kind` selects the viewer. See [choosing an output](#choosing-an-output)                                                                                |
| Work from files authored elsewhere               | External files, read with `resolve_external_file(id)` or `get_external_files(*ids)`                                             | See [working with files from other tools](#working-with-files-from-other-tools)                                                                             |
| Change the drawing itself                        | A drawing-level job that calls `update_drawing(patch)`                                                                          | Adds or updates elements, layers, blocks, Model Elements, and attached files                                                                                |
| Query records across elements or drawings        | The [SQLite Runner](/docs/automation/sqlite-runner)                                                                             | Relational questions about the `.duc` without writing Python                                                                                                |
| Write a report, calculation, or data sheet       | A Typst [Document Element](https://duc.ducflair.com/docs/concepts/elements/document-element), or `emit_output(..., kind="pdf")` | Typst can reference drawing assets and embed Mermaid diagrams                                                                                               |
| Present the work                                 | Plots arranged with the [sheet plotting layouts](/docs/guides/sheet-plotting-layouts)                                           | One plot per sheet or slide; PDF export follows the plots                                                                                                   |
| Record intent and outcomes                       | [Charter, issues, and decisions](/docs/concepts/charter-issues-and-decisions)                                                   | Issues can anchor to a canvas region or an exact model location                                                                                             |
| Check what you made                              | Model mode, `get_drawing_screenshot`, or `scopture render`                                                                      | Screenshots accept model camera, display, and clipping settings                                                                                             |

The [Python sandbox reference](/docs/automation/python-sandbox) lists every injected helper, the output contract, the runtime limits, and the full [capability table](/docs/automation/python-sandbox#capability-mapping) of installed packages.

## Choosing an output [#choosing-an-output]

A Model Element can change its output kind at any time without losing its identity, so choose by what the reviewer needs to do with the result.

| `kind`       | Good for                                                                              | What the reviewer gets                                                    |
| ------------ | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `parametric` | Exact solids and assemblies from build123d or OCP, and tessellated meshes             | Model mode with hierarchy, measurement, sectioning, and saved viewpoints  |
| `ifc`        | Building and infrastructure objects with classes, properties, and quantities          | The IFC file plus a 3D preview with its spatial structure                 |
| `dxf`, `dwg` | Scaled 2D geometry: plans, sections, profiles, flat patterns, views projected from 3D | Layered CAD linework on the canvas and a file for CAD exchange            |
| `svg`        | Vector diagrams: schematics, single-line diagrams, Mermaid flows, annotated sketches  | Sharp artwork at any zoom, with PDF and PNG renditions in Share           |
| `image`      | Plots, contour and field plots, renders, charts                                       | An inline raster                                                          |
| `table`      | Results keyed by an identifier, schedules, check outcomes                             | Structured rows that stay readable when values change                     |
| `xlsx`       | Calculation sheets with live formulas that others will audit or extend                | Inline workbook sheets and a native spreadsheet                           |
| `pdf`        | Reports, data sheets, multi-page documents                                            | Inline pages                                                              |
| `kicad`      | A `.kicad_pcb` board                                                                  | Board views on the canvas, 3D in Model mode, fabrication outputs in Share |

When a reviewer needs to select, restyle, move, or dimension individual items, such as room tags, gridlines, labels, or markups, create native DUC elements from a drawing-level job instead. See the [`ducpy` reference](https://duc.ducflair.com/docs/python/overview) for element builders. Interactive HTML (Plotly) and video (ImageIO with FFmpeg) are not Model Element outputs, but a drawing-level job can attach them to the drawing as files.

## One source, many views [#one-source-many-views]

The pattern that scales best is a dependency graph: one logic-only Model Element holds the parameters and the functions that build the design, and several small rendering roots each import it and emit one view of it.

```text
bracket          parameters, build_bracket(), expected values      no output
├── bracket-3d   from duc_model.bracket import build_bracket        parametric
├── bracket-dxf  projected front, top, and side views              dxf
├── bracket-fea  meshed study of the governing load case            image
└── bracket-bom  mass, material, and fastener table                 table
```

A change in the Parameters panel marks every dependant stale and regenerates it, so the 3D model, the drawing, the analysis, and the schedule cannot drift apart. Each root owns its assumptions and output; the shared module owns the design intent. The [mechanical guide](/docs/guides/engineering-toolkit/mechanical-engineering#worked-examples) builds this graph end to end.

## Working with files from other tools [#working-with-files-from-other-tools]

Most projects already have authoritative files. Attach them to the drawing, list them as inputs of the Model Element that uses them, and read them by file ID. A change to the attached revision regenerates the dependent output.

| Source                                                                | Read it with                                   |
| --------------------------------------------------------------------- | ---------------------------------------------- |
| STEP, BREP                                                            | `build123d.import_step`, OCP                   |
| IFC (IFC2X3, IFC4, IFC4X3)                                            | `ifcopenshell`                                 |
| DXF, DWG                                                              | `ezdxf`; `dwgdxf` converts DWG to DXF first    |
| STL, OBJ, PLY, 3MF                                                    | `trimesh`                                      |
| Meshes and solver results (VTK, VTU, Gmsh, Abaqus, Nastran, and more) | `meshio`, `pyvista`                            |
| GeoTIFF and other rasters; Shapefile, GeoPackage, GeoJSON             | `rasterio`; `geopandas`                        |
| LAS and LAZ point clouds                                              | `laspy`, `open3d`                              |
| LandXML, gbXML, and other XML exchange formats                        | `lxml`                                         |
| EPANET and SWMM `.inp` models                                         | `wntr`; `pyswmm`                               |
| Touchstone S-parameters                                               | `scikit-rf`                                    |
| Gerber and Excellon; `.kicad_pcb`                                     | `gerbonara`; `emit_output(path, kind="kicad")` |
| CSV, XLSX, PDF                                                        | `pandas`, `openpyxl`, `pypdf`                  |

This is also how specialist tools join the workflow. Run a validated CFD, crash, or code-checking package where it lives, attach its result files, and use the sandbox to compare, plot, and connect those results to the geometry and requirements they describe.

## Going beyond the installed stack [#going-beyond-the-installed-stack]

The sandbox has no network access and runs no arbitrary programs, so `pip install` and downloads are not available inside a job. That rarely blocks real work:

* **Write the method.** NumPy, SciPy, SymPy, and Numba cover a large part of engineering computation. A panel method, a standard atmosphere, a code-check formula, or an orbit propagator is a few dozen lines. Put it in a logic-only Model Element and every other model in the drawing can import it.
* **Attach data instead of fetching it.** Weather files, survey exports, catalogues, and measured data become external files that jobs read by ID.
* **Run the bundled executables.** Radiance, EnergyPlus, and FFmpeg ship with the environment and can be called from Python. `kicad-cli` and ngspice come with the cloud worker, and with KiCad 9 or later when it is installed on the desktop.
* **Size jobs to the worker.** Cloud jobs allow 870 seconds. Desktop jobs run on the local machine. Split a long study into parameterised cases, or attach expensive intermediate results to the drawing through `update_drawing` so lighter Model Elements can read them.
* **Check platform-specific packages.** A few native packages are unavailable on some platforms, such as Windows on Arm. Confirm a package on the worker that will run the job before building on it.

## Making results trustworthy [#making-results-trustworthy]

The examples in these guides follow a few habits that make a result safe to act on. They are cheap and work in any discipline.

* **Carry units explicitly.** Suffix names (`span_m`, `load_kn`) or use `pint`. Most silent errors in engineering scripts are unit errors.
* **Reproduce a known answer in the same job.** A closed-form solution, a hand calculation, or a published benchmark, asserted next to the model. If the reference case fails, the job fails, and nothing misleading reaches the canvas.
* **Probe sensitivity where the method depends on resolution.** Mesh size, time step, sensor grid, or sample count.
* **Look at the result.** Open the model, take a screenshot, label axes with units, and compare against the source drawing.
* **Keep the evidence attached.** Source files stay with the drawing, assumptions go into table columns or charter constraints, and automated changes are recorded in the [version history](/docs/concepts/versions-and-revisions).

## Working through MCP or the CLI [#working-through-mcp-or-the-cli]

For an agent, a typical engineering task runs in a loop: read the charter and the relevant elements, mount only the files the task needs, run a narrow job, poll its ID until it completes, then inspect the result with a screenshot or Model mode before reporting it. Record open questions as issues and settled ones as decisions. The [MCP Tool](/docs/automation/mcp-tool#execution-model) and [CLI](/docs/automation/cli-tool) pages document the job and patch contracts.