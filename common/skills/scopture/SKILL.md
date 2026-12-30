---
name: scopture
description: "Use this skill whenever the user wants to inspect, search, create, edit, query, render, or update a live Scopture canvas or remote `.duc` drawing through the Scopture MCP server. This includes issue threads and attachments, organization discovery, 2D geometry, parametric 3D models, IFC/BIM, DXF/DWG, engineering studies, Typst documents, PDFs, whole-drawing Python runtime, SQLite operations, active-canvas context, screenshots, and visual QA. Trigger for Scopture, an active canvas, a remote drawing, or Scopture MCP drawing tools; do not trigger for an unrelated generic PDF, image, or database task."
metadata:
  version: "1.4.6"
---
# Scopture Canvas Creation, Search, and Manipulation

Scopture is an interactive, multi-agent CAD pipeline that turns natural-language requests into validated operations synchronized with a live canvas. Scopture is the application; DUC (`.duc`) is its **gzip-compressed SQLite** project-state format.

This skill focuses strictly on **live canvas synchronization**, using the **Scopture MCP server tools**, writing scripts within the current sandbox environment, applying **premium canvas design standards**, and executing the **Visual QA verification loop**.

> For reference: Scopture is the app; Duc (.duc) is the data format and core library used by the app.

> [!IMPORTANT]
> **Code Writing API Reference**
> For .duc files and syntax, use the **duc skill**.

---

## Drawing-Level Python Runtime Environment

Scopture provides a full Python runtime environment that operates against the **drawing as a whole**. It is **not bound or scoped to any individual element**.

* **Whole-Drawing Operations**: The runtime is not limited to an isolated element or an embedded script container. Code executes with holistic visibility over the entire drawing, able to inspect elements, compute canvas-wide layouts, coordinate alignments, manage layers and groups, and orchestrate complex multi-element assemblies (e.g., schematics, floor plans, structural grids, or multi-view mechanical drawings).
* **Engineering workflows**: Confirm library availability in the target worker and check the live tool description for the job contract. References include the [Engineering Toolkit](https://site.scopture.com/docs/guides/engineering-toolkit), the [sandbox capability table](https://site.scopture.com/docs/automation/python-sandbox#capability-mapping), and the [embedded helper reference](https://site.scopture.com/docs/automation/python-sandbox#embedded-methods-and-values).
* **Unified Batch Generation**: A single Python execution can generate, reposition, or update dozens of elements, create layers, instantiate blocks, and update global states in one unified patch.
* **Execution Surfaces**: This drawing-level runtime environment can be invoked via the Scopture MCP server (`run_python_code`) against an active live canvas, or headlessly via the CLI (`scopture run-python`) against local or remote `.duc` drawings. Both surfaces are read-only by default and only modify drawing state if `update_drawing(patch)` is explicitly called; use them directly to test code against the drawing instead of setting up a local Python environment.

---

## Choosing a Model Output

Use the [output contract](https://site.scopture.com/docs/automation/python-sandbox#output-contract) and the live `run_python_code` description for supported output kinds and helper calls.

* **Editable 2D canvas geometry**. Use native DUC elements when the user needs to select or edit individual 2D objects, such as a schematic wire or a label. Build them with `ducpy` and submit them through `update_drawing({"elements": elements})`. A Model Element is itself selectable in DUC. Keep CAD bodies in a parametric Model Element for 3D inspection and measurement or 2D with DXF. Use a Doc Element for an editable Typst document.
* **Raster images (PNG/JPEG)**: Use for computed, read-only visuals such as matplotlib plots, simulation contours, heatmaps, and renders. PNG for plots and diagrams, JPEG for photographic content.
* **SVG**: Use when vector fidelity matters but element-by-element editing does not, such as charts or vector artwork. If it needs to stay editable, rebuild it as native elements. Check the `ducsvg` adapter reference for conversion options.
* **CAD interchange**: Use the [DWG conversion workflow](https://site.scopture.com/docs/automation/python-sandbox#dwg-conversion) when you need to inspect DWG geometry as DXF.
* **3D detail**: Model what the real object has: fillets, chamfers, fasteners, openings, frames, profiles, and internal parts, each as its own labelled and colored part. Do not simplify geometry to keep a preview or screenshot small. Repeat identical parts with `copy.copy(part)` at new locations so they share one shape. Reduce detail only when the user asks for a concept or massing model.
* **Buildings and IFC**: Shape the geometry in `build123d` and give each part its meaning with an `ifc` tag, set after the last boolean or fillet: `wall.ifc = {"class": "IfcWall", "properties": {"Pset_WallCommon": {"FireRating": "REI 60"}}}`. Tag an assembly with `{"storey": "Ground floor"}` to place its parts on a storey, then emit it with `emit_output(building, kind="ifc")`. Use `ifcopenshell` directly for spaces, for editing an existing IFC, or when another BIM tool must edit the wall or profile dimensions. See the [architecture guide](https://site.scopture.com/docs/guides/engineering-toolkit/architecture).
* **KiCad boards**: Emit the workspace `.kicad_pcb` with `emit_output(board_path, kind="kicad")`. Use the 2D canvas SVG to review the board layout and Model mode to inspect 3D geometry. See the [electrical engineering guide](https://site.scopture.com/docs/guides/engineering-toolkit/electrical-engineering).
* **Mermaid diagrams**: For a Python Model Element, use the sandbox built-in `get_svg_from_mermaid(source, *, css="")`. Emit the SVG once from the rendering root with `emit_output(get_svg_from_mermaid(source), kind="svg")`. Multiline source can include common indentation and surrounding blank lines, using `"""` syntax is favorable. The optional `css` accepts inline `--pele-*` declarations such as `--pele-surface: #e5eeff;` and defaults to the Scopture theme.
* **Typst documents**: Put editable Typst source in a Doc Element's `text`. Submit it with `update_drawing(patch)` in `run_python_code`; the sandbox compiles the source and saves the PDF with the element.
* **Document attachments**: Include small new files as `ducpy` external-file records keyed by file ID in the same patch's `external_files` map. Set the active revision's `source_name` and reference `/scopture-files/<fileId>/<sanitized-source-name>` in Typst. Keep ASCII letters, digits, `.`, `_`, and `-` and replace other filename characters with `_` after trimming. Reuse existing drawing attachments by ID. For an agent-local file, read it before invoking the sandbox and pass its bytes in the script, since the sandbox cannot read the agent's local path.
* **Modular Model Elements**: For complex assemblies, compose designs from modular Model Elements using `from duc_model.<element_id> import ...` as documented in the **`duc`** skill.
* **Modular documents**: Split long reports, specifications and manuals into Doc Elements (chapters, shared styles, helper functions) and compose them with Typst's own `#import "/scopture-docs/<name>.typ": ...` and `#include "/scopture-docs/<name>.typ"`. `<name>` is the document's element ID (stable), a slug of its label ("Chapter 1" becomes `chapter_1`; a label two documents share is no alias), or `customData.typstModuleName`. Inside an imported document a sibling is `"<name>.typ"`, and its attachments keep their `scopture-files/...` paths. A patch may import documents it does not change; validation mounts the drawing's documents too. Importers recompile when an imported document changes, and a cycle reports Typst's cyclic import error. See [Compose Documents from Other Documents](https://site.scopture.com/docs/concepts/canvas-and-artifacts#compose-documents-from-other-documents).
* **Non-Destructive Section Views**: For cross-sections or cutaways, configure `viewerState.clipping` on the Model Element or pass `--view-config` to `scopture render`. Never perform destructive boolean cuts on CAD geometry. See **`duc`** skill for design standards.

Confirm platform-dependent libraries in the target worker and verify results with the Visual QA loop.

---


## MCP Tools vs. Python Sandbox Globals

The MCP tool registry and the Python sandbox expose different interfaces:

* **MCP `get_drawing` tool**: Returns drawing metadata, a state hash, and optional live `appState`. It does **not** return `.duc` bytes.
* **MCP `get_elements` tool**: Returns compact element data and can filter by type, IDs, or bounding box. Prefer it when full drawing parsing is unnecessary.
* **MCP `run_python_code` tool**: Submits a Python job. It is asynchronous by default; submit once and poll the returned `jobId` with `check_python_run_job`. Do not switch mutation routes or resubmit a pending update.
* **MCP `run_sqlite` tool**: Runs read or mutate SQL modes through the same asynchronous job flow.
* **Python sandbox**: Runs submitted code in an isolated Python 3.12 environment with the active drawing, requested external files, model-output capture, and injected helper functions. Use the live `run_python_code` tool description for the MCP job contract.

---

## Current `run_python_code` Sandbox

Use the MCP `update_drawing` tool for complete JSON patch records. Use `run_python_code` when building geometry or files in code, then call the injected `update_drawing(patch)` helper. Both routes return a job ID.

The sandbox mounts authorized inputs into a temporary workspace, captures standard output and model previews, and returns a job result. It does not infer a drawing mutation from variables or printed output. The script must explicitly submit a drawing update through the injected helper documented by `run_python_code`.

`ducpy` is installed but **not** pre-imported. There is no `_existing_state` global and no mandatory `_elements` output list. Import the libraries the job needs and submit at most one intended mutation per job.

> [!IMPORTANT]
> **Direct Patch Rule**
> The injected drawing-update helper accepts dictionary/object input and performs serialization plus embedded Python/Typst validation inside the sandbox. Do not call `serialize_duc()` merely to submit builder-created elements.

---

## Drawing Patch Semantics

Scopture merges sandbox patch collections by item ID. This is an additive/upsert patch, **not** complete-state replacement:

Do not round-trip the whole drawing through `get_drawing()`, edit it, and submit everything again. Build the smallest patch containing only records that were added or changed. Use `get_drawing()` only when the code genuinely needs raw current-state bytes for inspection or calculation.

* **ADD**: Submit an item with a new ID.
* **UPDATE**: Submit a complete valid updated item with the same ID. Matching collection items are replaced as records, not merged field by field.
* **DELETE**: Submit the existing element with `is_deleted: true`, preserving its ID and required relationships.
* **OMISSION**: An omitted item remains unchanged; omission does not delete it.

Dictionary and file maps merge by key. The current local state is preserved, while global state changes only when the patch supplies it.

For dictionary/object input, use the sandbox serializer's snake_case keys, including `elements`, `blocks`, `block_instances`, `block_collections`, `groups`, `regions`, `layers`, `external_files`, and `duc_global_state`.

Preserve IDs, bindings, memberships, frame/layer relationships, and block-instance data when updating an existing element. Locked plots and their descendants are protected at the server update boundary and cannot be bypassed from Python or SQLite.

## Drawing Target Resolution and Search

1. **Resolve named targets first.** Call `list_available_drawings` before querying a named drawing. Prefer an exact name match. For a named workspace, call `list_organizations` and match its `id` to the drawing's `organizationId`. Use `isPersonal` for the user's Personal workspace. Ask which drawing if multiple matches remain, or say when the named target could not be found.
2. **Choose the SQL mode and poll once-submitted jobs.** `run_sqlite` accepts up to 100 `drawingIds` in per-drawing mode, 10 distinct drawings in attached mode, and one drawing in mutate mode. Server jobs queue behind bounded workers; submit once and poll the returned `jobId` with `check_python_run_job`. Keep polling that ID while queued, running, or applying. Mutation jobs commit in the background and sync to the open collaboration room. If the drawing revision changed during execution, inspect it before preparing a fresh mutation.
3. **Conclude every search clearly.** Summarize the matches conversationally. For zero results, say: `Nothing found: No elements matching '<query>' were found in '<drawingName>'.`

## Issue Threads and Charter

Use `list_issues` to look up relevant issues on the same drawing. Write a cross-reference as bare `#<localId>` in Markdown prose, for example `See #42 for the mounting dimensions.` Use this form in `send_message.content` and `create_issues.issues[].firstMessage` so Scopture renders a clickable link. Use the issue's internal `id` in the `issueId` tool argument.

Use `list_messages` with that drawing and issue ID to read the thread. Open the temporary URLs in each message's `attachments` to inspect accessible images and download files. Request the thread again for fresh links.

You cannot delete Issues or Charter requirements, constraints, or decisions through Scopture automation. If asked to delete them, tell the user they must do it manually in Scopture. Do not bypass this through CLI, SQL, or Python. Close or dismiss an Issue only when that is the requested action.

---

## Drawing Deep Links

Open a drawing at `/w/<drawingId>` and use these search parameters on the initial page load:

* **`?element=<elementId>`**: Selects the element and scrolls or zooms the canvas to it. The implemented key is `element`, not `elementId`.
* **`?modelOpen=<elementId>`**: Opens a valid Model Element directly in Model Open mode so the user can interact with its 3D or other model representation. Access settings can disable 3D mode for public links.
* **`?issue=<issueId>`**: Opens the drawing's issues panel for the referenced issue.

Combine parameters with `&` when needed, for example `/w/<drawingId>?element=<elementId>&modelOpen=<elementId>`.

---

## Visual QA and Verification Loop

For presentations and custom PDF layouts, create one plot per slide or sheet. Position the content inside each plot at the intended page dimensions. Follow the [sheet plotting layout guide](https://site.scopture.com/docs/guides/sheet-plotting-layouts) for standard engineering sheet compositions and consistent placement of primary views, details, legends, and title blocks. Plot-mode PDF export produces one page per plot, so verify the page sequence and bounds in the exported PDF.

Approach drawings with a critical eye. Do not declare success before the asynchronous update has been applied and the visible result has been inspected when a live client is available.

```mermaid
graph TD
    A[Submit once via run_python_code or run_sqlite] --> B[Poll via check_python_run_job]
    B --> C{Job completed and update applied?}
    C -- No --> B
    C -- Yes --> D[Capture via get_drawing_screenshot]
    D --> E[Inspect bounds, local coordinates, overlap, labels, and contrast]
    E --> F{Visual result correct?}
    F -- No --> G[Prepare a corrective patch]
    G --> A
    F -- Yes --> H[Declare success]
```

---

## MCP Reference Guide

Use the `scopture mcp` server to obtain active drawing context, inspect compact elements, search drawing text, execute Python or SQLite jobs, poll job completion, inspect versions, and capture live screenshots. Retrieve the live tool descriptions and schemas before choosing arguments; do not reproduce those volatile schemas in this skill.

---

## Common Failures & Self-Correction

- **Parsing active drawing bytes fails**: Current `ducpy.parse_duc()` is path-based. Retrieve the installed-version parsing documentation and use a temporary path or a byte-oriented `DucSQL` workflow.
- **Submitting serialized builder output fails**: Current `serialize_duc()` returns an output path, not bytes. Prefer dictionary/object input through the sandbox's drawing-update helper.
- **Canvas appears unchanged**: Confirm the script explicitly submitted a drawing update, then poll the original job with `check_python_run_job` until the update is finalized.
- **Duplicate mutations**: Never rerun a pending non-idempotent Python or SQLite job. Poll its original `jobId`.
- **Attribute errors or invalid schemas**: Inspect the installed builder stage and method signature to verify parameters and return types. See the [Scopture docs index](./docs-index.md) for technical reference.
- **Screenshot pending**: Retry the identical screenshot arguments after `retryAfterMs`. Capture IDs are separate from Python jobs; `check_python_run_job` cannot poll them. A terminal error without a retry hint needs investigation, not a new crop or source edit.
- **Element Overlaps & Clipping**: Execute the Visual QA verification loop (`get_drawing_screenshot`) and adjust bounding box offsets or coordinates accordingly.
- **Invisible 2D CAD Elements**: Elements missing on the canvas might lack a default fill or stroke. Always assign explicit styles (backgrounds and strokes) when generating 2D CAD. See [Styling Elements](https://duc.ducflair.com/docs/guidelines/styling-elements).
