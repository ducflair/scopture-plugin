# Sheet Plotting Layout Content Organization (/docs/guides/sheet-plotting-layouts)







A sheet plotting layout defines how **plot elements** are spatially organized to communicate a design, system, or engineering process.
Each rectangle in the following templates represents an individual. Plot elements containing a specific engineering representation.
The illustrated compositions are adaptable starting points. Plot quantities, proportions, and orientations may vary according to the project, discipline, and information being communicated.

## Composition Templates [#composition-templates]

### 01. Central Dominant [#01-central-dominant]

<SheetCompositionRow
  description="
  &#x22;A central representation establishes the primary visual reference, &#x22; +
  &#x22;surrounded by complementary views, details, and technical information.&#x22;
"
  useCases="
  &#x22;General arrangements, project overviews, conceptual designs, and &#x22; +
  &#x22;system-level reviews.&#x22;
"
>
  <Sheet
    name="Central Dominant"
    plots="[
  [
    &#x22;Plan&#x22;,
    &#x22;Top view or spatial arrangement&#x22;,
    0, 0, 3, 4
  ],
  [
    &#x22;Section&#x22;,
    &#x22;Internal geometry and relationships&#x22;,
    0, 4, 3, 4
  ],
  [
    &#x22;Primary Model&#x22;,
    &#x22;Isometric, axonometric or rendered overview&#x22;,
    3, 0, 6, 8, true
  ],
  [
    &#x22;Exploded View&#x22;,
    &#x22;Components and assembly relationships&#x22;,
    9, 0, 3, 3
  ],
  [
    &#x22;Enlarged Detail&#x22;,
    &#x22;Critical feature or connection&#x22;,
    9, 3, 3, 3
  ],
  [
    &#x22;Specifications&#x22;,
    &#x22;Key dimensions and parameters&#x22;,
    9, 6, 3, 2
  ],
]"
  />
</SheetCompositionRow>

### 02. Asymmetric Dominant [#02-asymmetric-dominant]

<SheetCompositionRow
  description="
  &#x22;A dominant representation occupies one corner of the sheet. Secondary plots &#x22; +
  &#x22;extend along the remaining horizontal and vertical regions, establishing a &#x22; +
  &#x22;directional reading order.&#x22;
"
  useCases="
  &#x22;Assembly documentation, architectural presentations, product development, &#x22; +
  &#x22;and general arrangement drawings.&#x22;
"
>
  <Sheet
    name="Asymmetric Dominant"
    plots="[
  [
    &#x22;Primary Model&#x22;,
    &#x22;Overall design or assembled geometry&#x22;,
    0, 0, 8, 6, true
  ],
  [
    &#x22;Elevation&#x22;,
    &#x22;External geometry and dimensions&#x22;,
    8, 0, 4, 3
  ],
  [
    &#x22;Section&#x22;,
    &#x22;Internal arrangement and interfaces&#x22;,
    8, 3, 4, 3
  ],
  [
    &#x22;Exploded View&#x22;,
    &#x22;Component decomposition&#x22;,
    0, 6, 4, 2
  ],
  [
    &#x22;Construction Detail&#x22;,
    &#x22;Joint, connection or fabrication detail&#x22;,
    4, 6, 4, 2
  ],
  [
    &#x22;Technical Schedule&#x22;,
    &#x22;Parts, materials or specifications&#x22;,
    8, 6, 4, 2
  ],
]"
  />
</SheetCompositionRow>

### 03. Horizontal Dominant [#03-horizontal-dominant]

<SheetCompositionRow
  description="
  &#x22;A wide primary representation occupies a horizontal band. Supporting plots &#x22; +
  &#x22;explain its transverse geometry, local details, and technical &#x22; +
  &#x22;characteristics.&#x22;
"
  useCases="
  &#x22;Infrastructure, longitudinal structures, roads, bridges, pipelines, and &#x22; +
  &#x22;building elevations.&#x22;
"
>
  <Sheet
    name="Horizontal Dominant"
    plots="[
  [
    &#x22;Longitudinal Representation&#x22;,
    &#x22;Elevation, profile, longitudinal section or panoramic model&#x22;,
    0, 0, 12, 5, true
  ],
  [
    &#x22;Cross-Section&#x22;,
    &#x22;Transverse geometry and dimensions&#x22;,
    0, 5, 4, 3
  ],
  [
    &#x22;Local Detail&#x22;,
    &#x22;Critical segment or connection&#x22;,
    4, 5, 4, 3
  ],
  [
    &#x22;Technical Data&#x22;,
    &#x22;Levels, loads or design parameters&#x22;,
    8, 5, 4, 3
  ],
]"
  />
</SheetCompositionRow>

### 04. Column-Based Split [#04-column-based-split]

<SheetCompositionRow
  description="
  &#x22;The sheet is divided into vertical regions separating the primary geometric &#x22; +
  &#x22;representation from its supporting technical evidence.&#x22;
"
  useCases="
  &#x22;Design justification, engineering analysis, exploded assemblies, and &#x22; +
  &#x22;structural verification.&#x22;
"
>
  <Sheet
    name="Column-Based Split"
    plots="[
  [
    &#x22;Primary Geometry&#x22;,
    &#x22;Assembly, rendered model or principal drawing&#x22;,
    0, 0, 7, 8, true
  ],
  [
    &#x22;Supporting Drawing&#x22;,
    &#x22;Section, schematic or internal arrangement&#x22;,
    7, 0, 5, 3
  ],
  [
    &#x22;Engineering Analysis&#x22;,
    &#x22;Simulation, stresses, displacement or performance&#x22;,
    7, 3, 5, 3
  ],
  [
    &#x22;Design Verification&#x22;,
    &#x22;Calculations, assumptions and acceptance criteria&#x22;,
    7, 6, 5, 2
  ],
]"
  />
</SheetCompositionRow>

### 05. Modular Grid [#05-modular-grid]

<SheetCompositionRow
  description="
  &#x22;A regular grid organizes plots of equivalent informational importance. &#x22; +
  &#x22;Consistent modules allow repeated representations to be compared, &#x22; +
  &#x22;referenced, and extended.&#x22;
"
  useCases="
  &#x22;Component catalogues, construction details, schematic collections, and &#x22; +
  &#x22;drawing libraries.&#x22;
"
>
  <Sheet
    name="Modular Grid"
    plots="[
  [
    &#x22;Component A&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    0, 0, 4, 4
  ],
  [
    &#x22;Component B&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    4, 0, 4, 4
  ],
  [
    &#x22;Component C&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    8, 0, 4, 4
  ],
  [
    &#x22;Component D&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    0, 4, 4, 4
  ],
  [
    &#x22;Component E&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    4, 4, 4, 4
  ],
  [
    &#x22;Component F&#x22;,
    &#x22;Individual geometry and dimensions&#x22;,
    8, 4, 4, 4
  ],
]"
  />
</SheetCompositionRow>

### 06. Hierarchical Grid [#06-hierarchical-grid]

<SheetCompositionRow
  description="
  &#x22;Plots occupy different proportions of a shared grid according to their &#x22; +
  &#x22;informational importance and level of detail.&#x22;
"
  useCases="
  &#x22;Multidisciplinary projects, complex systems, technical design reviews, and &#x22; +
  &#x22;engineering documentation.&#x22;
"
>
  <Sheet
    name="Hierarchical Grid"
    plots="[
  [
    &#x22;System Overview&#x22;,
    &#x22;Complete system and principal geometry&#x22;,
    0, 0, 6, 5, true
  ],
  [
    &#x22;Primary Subsystem&#x22;,
    &#x22;Functional or geometric decomposition&#x22;,
    6, 0, 6, 2
  ],
  [
    &#x22;Detail A&#x22;,
    &#x22;Critical component&#x22;,
    6, 2, 3, 3
  ],
  [
    &#x22;Detail B&#x22;,
    &#x22;Critical interface&#x22;,
    9, 2, 3, 3
  ],
  [
    &#x22;Secondary Subsystem&#x22;,
    &#x22;Supporting system or mechanism&#x22;,
    0, 5, 4, 3
  ],
  [
    &#x22;Performance Analysis&#x22;,
    &#x22;Results, plots and simulations&#x22;,
    4, 5, 4, 3
  ],
  [
    &#x22;Requirements&#x22;,
    &#x22;Constraints and verification criteria&#x22;,
    8, 5, 4, 3
  ],
]"
  />
</SheetCompositionRow>

### 07. Radial Composition [#07-radial-composition]

<SheetCompositionRow
  description="
  &#x22;A central system acts as the reference for surrounding plots that describe &#x22; +
  &#x22;its components, interfaces, and dependencies.&#x22;
"
  useCases="
  &#x22;Systems engineering, interface documentation, component decomposition, and &#x22; +
  &#x22;dependency mapping.&#x22;
"
>
  <Sheet
    name="Radial Composition"
    plots="[
  [
    &#x22;Input Subsystem&#x22;,
    &#x22;Inputs and upstream dependencies&#x22;,
    4, 0, 4, 2
  ],
  [
    &#x22;Subsystem A&#x22;,
    &#x22;Connected component or mechanism&#x22;,
    0, 2, 3, 4
  ],
  [
    &#x22;Core System&#x22;,
    &#x22;Central model or system architecture&#x22;,
    4, 2, 4, 4, true
  ],
  [
    &#x22;Subsystem B&#x22;,
    &#x22;Connected component or mechanism&#x22;,
    9, 2, 3, 4
  ],
  [
    &#x22;Interface A&#x22;,
    &#x22;Connection and constraints&#x22;,
    0, 6, 3, 2
  ],
  [
    &#x22;Output Subsystem&#x22;,
    &#x22;Outputs and downstream dependencies&#x22;,
    4, 6, 4, 2
  ],
  [
    &#x22;Interface B&#x22;,
    &#x22;Connection and constraints&#x22;,
    9, 6, 3, 2
  ],
]"
  />
</SheetCompositionRow>

### 08. Bilateral Composition [#08-bilateral-composition]

<SheetCompositionRow
  description="
  &#x22;Two complementary representations are arranged around a central axis with &#x22; +
  &#x22;equivalent visual importance. Unlike a comparative matrix, both sides &#x22; +
  &#x22;describe complementary aspects of the same design rather than competing &#x22; +
  &#x22;alternatives.&#x22;
"
  useCases="
  &#x22;Interior and exterior geometry, paired systems, complementary sections, and &#x22; +
  &#x22;symmetrical structures.&#x22;
"
>
  <Sheet
    name="Bilateral Composition"
    plots="[
  [
    &#x22;External Representation&#x22;,
    &#x22;Exterior geometry, envelope or assembled model&#x22;,
    0, 0, 6, 5, true
  ],
  [
    &#x22;Internal Representation&#x22;,
    &#x22;Section, cutaway or internal assembly&#x22;,
    6, 0, 6, 5, true
  ],
  [
    &#x22;External Detail&#x22;,
    &#x22;Surface or enclosure feature&#x22;,
    0, 5, 3, 3
  ],
  [
    &#x22;External Parameters&#x22;,
    &#x22;Dimensions and constraints&#x22;,
    3, 5, 3, 3
  ],
  [
    &#x22;Internal Detail&#x22;,
    &#x22;Component or connection&#x22;,
    6, 5, 3, 3
  ],
  [
    &#x22;Internal Parameters&#x22;,
    &#x22;Clearances and interfaces&#x22;,
    9, 5, 3, 3
  ],
]"
  />
</SheetCompositionRow>

### 09. Sequential Composition [#09-sequential-composition]

<SheetCompositionRow
  description="
  &#x22;Plots follow a defined temporal, operational, or procedural sequence, &#x22; +
  &#x22;communicating the progression between successive states.&#x22;
"
  useCases="
  &#x22;Construction phasing, manufacturing processes, assembly instructions, &#x22; +
  &#x22;installation, and maintenance.&#x22;
"
>
  <Sheet
    name="Sequential Composition"
    plots="[
  [
    &#x22;01. Initial State&#x22;,
    &#x22;Geometry before the operation&#x22;,
    0, 0, 4, 5
  ],
  [
    &#x22;02. Intermediate State&#x22;,
    &#x22;Geometry during the operation&#x22;,
    4, 0, 4, 5
  ],
  [
    &#x22;03. Final State&#x22;,
    &#x22;Completed geometry or assembly&#x22;,
    8, 0, 4, 5, true
  ],
  [
    &#x22;Preparation&#x22;,
    &#x22;Prerequisites, components and tools&#x22;,
    0, 5, 4, 3
  ],
  [
    &#x22;Operations&#x22;,
    &#x22;Actions, sequence and process parameters&#x22;,
    4, 5, 4, 3
  ],
  [
    &#x22;Verification&#x22;,
    &#x22;Inspection and acceptance criteria&#x22;,
    8, 5, 4, 3
  ],
]"
  />
</SheetCompositionRow>

### 10. Comparative Matrix [#10-comparative-matrix]

<SheetCompositionRow
  description="
  &#x22;Design alternatives or operating conditions are arranged in equivalent &#x22; +
  &#x22;columns using consistent representation methods and evaluation criteria.&#x22;
"
  useCases="
  &#x22;Design trade-offs, optimization, revision comparisons, simulation studies, &#x22; +
  &#x22;and engineering decisions.&#x22;
"
>
  <Sheet
    name="Comparative Matrix"
    plots="[
  [
    &#x22;Alternative A&#x22;,
    &#x22;Model or baseline configuration&#x22;,
    0, 0, 4, 3, true
  ],
  [
    &#x22;Alternative B&#x22;,
    &#x22;Model or modified configuration&#x22;,
    4, 0, 4, 3, true
  ],
  [
    &#x22;Alternative C&#x22;,
    &#x22;Model or proposed configuration&#x22;,
    8, 0, 4, 3, true
  ],
  [
    &#x22;Analysis A&#x22;,
    &#x22;Results under common test conditions&#x22;,
    0, 3, 4, 3
  ],
  [
    &#x22;Analysis B&#x22;,
    &#x22;Results under common test conditions&#x22;,
    4, 3, 4, 3
  ],
  [
    &#x22;Analysis C&#x22;,
    &#x22;Results under common test conditions&#x22;,
    8, 3, 4, 3
  ],
  [
    &#x22;Metrics A&#x22;,
    &#x22;Performance, cost and constraints&#x22;,
    0, 6, 4, 2
  ],
  [
    &#x22;Metrics B&#x22;,
    &#x22;Performance, cost and constraints&#x22;,
    4, 6, 4, 2
  ],
  [
    &#x22;Metrics C&#x22;,
    &#x22;Performance, cost and constraints&#x22;,
    8, 6, 4, 2
  ],
]"
  />
</SheetCompositionRow>

### 11. Orthographic Arrangement [#11-orthographic-arrangement]

<SheetCompositionRow
  description="
  &#x22;Geometric representations are organized according to their orthographic &#x22; +
  &#x22;projection relationships. Principal views retain the alignment and scale &#x22; +
  &#x22;required for technical interpretation.&#x22;
"
  useCases="
  &#x22;Manufacturing drawings, part definition, fabrication, and dimensional &#x22; +
  &#x22;documentation.&#x22;
"
  note="
  &#x22;The illustration uses third-angle projection. Adapt the arrangement when &#x22; +
  &#x22;first-angle projection is required.&#x22;
"
>
  <Sheet
    name="Orthographic Arrangement"
    plots="[
  [
    &#x22;Top View&#x22;,
    &#x22;Horizontal projected geometry&#x22;,
    0, 0, 6, 3
  ],
  [
    &#x22;Isometric View&#x22;,
    &#x22;Three-dimensional geometric reference&#x22;,
    6, 0, 6, 3
  ],
  [
    &#x22;Front View&#x22;,
    &#x22;Principal geometry, dimensions and tolerances&#x22;,
    0, 3, 6, 3, true
  ],
  [
    &#x22;Right-Side View&#x22;,
    &#x22;Lateral projected geometry&#x22;,
    6, 3, 6, 3
  ],
  [
    &#x22;Section or Detail&#x22;,
    &#x22;Internal geometry or enlarged feature&#x22;,
    0, 6, 6, 2
  ],
  [
    &#x22;Technical Notes&#x22;,
    &#x22;Materials, finishes and general tolerances&#x22;,
    6, 6, 6, 2
  ],
]"
  />
</SheetCompositionRow>

### 12. Multiscale Composition [#12-multiscale-composition]

<SheetCompositionRow
  description="
  &#x22;Representations progress from the overall context toward systems, &#x22; +
  &#x22;components, and localized details at increasing levels of geometric &#x22; +
  &#x22;resolution.&#x22;
"
  useCases="
  &#x22;Architecture, civil engineering, structural systems, mechanical assemblies, &#x22; +
  &#x22;and construction details.&#x22;
"
>
  <Sheet
    name="Multiscale Composition"
    plots="[
  [
    &#x22;01. Context&#x22;,
    &#x22;Site, complete assembly or overall system&#x22;,
    0, 0, 5, 6, true
  ],
  [
    &#x22;02. Subsystem&#x22;,
    &#x22;Selected region, component or section&#x22;,
    5, 0, 4, 6
  ],
  [
    &#x22;03. Enlarged Detail&#x22;,
    &#x22;Localized geometry&#x22;,
    9, 0, 3, 3
  ],
  [
    &#x22;04. Connection Detail&#x22;,
    &#x22;Joint or interface geometry&#x22;,
    9, 3, 3, 3
  ],
  [
    &#x22;Context Data&#x22;,
    &#x22;Location, orientation and constraints&#x22;,
    0, 6, 5, 2
  ],
  [
    &#x22;Specifications&#x22;,
    &#x22;Materials and dimensions&#x22;,
    5, 6, 4, 2
  ],
  [
    &#x22;Connection Parameters&#x22;,
    &#x22;Fasteners and tolerances&#x22;,
    9, 6, 3, 2
  ],
]"
  />
</SheetCompositionRow>

## Layout Principles [#layout-principles]

* **Plot identity:** Each rectangle represents an independent
  Plot element with a defined content purpose.
* **Visual hierarchy:** Allocate space according to the importance
  and complexity of each representation.
* **Alignment:** Align plots that share geometric, analytical,
  or informational relationships.
* **Consistency:** Use comparable scales, orientations, units,
  and analytical conditions where appropriate.
* **Scale preservation:** Never invalidate a required drawing
  scale or projection relationship to accommodate a layout.
* **Traceability:** Associate representations with their source
  models, calculations, requirements, decisions, and revisions.
* **Adaptability:** Add, remove, resize, subdivide, or repeat
  plots according to the information being communicated.

The illustrated grid and landscape proportions are composition
examples, not restrictions on the sheet dimensions, orientation,
or number of Plot elements.

For formal drawing deliverables, applicable standards for sheet
formats, margins, title blocks, projection methods, and drawing
scales take precedence over these composition guidelines.

## References [#references]

The templates are informed by technical drawing standards
and established graphic composition principles. They are
recommended layout archetypes rather than standardized
template designations.

### Technical Drawing Standards [#technical-drawing-standards]

* [ISO 5457](https://www.iso.org/ics/01.100.01/x/) —
  Technical product documentation: sizes and layout of drawing sheets.
* [ISO 9431](https://www.iso.org/standard/17133.html) —
  Organization of drawings, text, and title blocks on construction
  drawing sheets. Its top-left main-view convention informs the
  Asymmetric Dominant template.
* [ISO 5456-2](https://www.iso.org/committee/46022/x/catalogue/) —
  Orthographic representations and projection methods.
* [ISO 5455](https://www.iso.org/ics/01.100.01/x/) —
  Technical drawing scales.
* [United States National CAD Standard — Uniform Drawing System](https://www.nationalcadstandard.org/ncs5/content.php) —
  Modular drawing areas, coordinate-based sheet organization,
  and drawing blocks.

### Spatial Composition [#spatial-composition]

* Kimberly Elam. *Typographic Systems of Design*. 2007.
  Grid, modular, axial, radial, and bilateral composition systems.
* Timothy Samara. [*Making and Breaking the Grid*](https://www.oreilly.com/library/view/making-and-breaking/9780760381946/).
  Third edition, 2023. Modular, column, hierarchical, and compound grids.
* [AIGA — Typographic and Grid Systems](https://teachingresource.aiga.org/project/typographic-and-grid-systems/).
  Application of established spatial composition systems.