---
name: duc
description: "Use this skill only for drawings accessible through Scopture's hosted MCP server. Run Python only in its managed sandbox. Apply this guidance when a DUC drawing (`.duc` file) needs to be read, written, searched, created, inspected, or manipulated programmatically with the Python `ducpy` library. This includes constructing elements, styles, layers, blocks, and states with fluent builders; querying the relational schema through `DucSQL`; streaming external-file or version payloads; and validating coordinate placement or drawing relationships."
metadata:
  version: "1.4.8"
---
# DUC Core Canvas Library Skill

The `ducpy` Python library provides a fast, developer-friendly interface to read, write, search, and manipulate `.duc` project-state files. Under the hood, a current `.duc` file is a **gzip-compressed SQLite database**.

---

### Source-of-Truth Hierarchy

Agents must adhere strictly to this priority order:

1. **Runtime introspection of `ducpy` in the target environment**
2. [`ducpy` API reference](https://ducflair.github.io/duc/reference/python/llms.txt)
3. [SQLite schema reference](https://ducflair.github.io/duc/reference/sql/)
4. [DUC concept guides](./docs-index.md)
5. [Worked examples](https://ducflair.github.io/duc/reference/python/examples.html)

> [!IMPORTANT]
> **Runtime Introspection & Verification Rule**
> The runtime may use a different version of `ducpy` than the documentation describes.
> **Rule**: *Never invent a `ducpy` method, parameter, return type, schema column, or builder stage. Verify details against the runtime package or its version-matched reference before writing code.*

> [!TIP]
> **Runtime Environment for Testing & Introspection**
> Use `run_python_code` through Scopture MCP to inspect and test `ducpy` against a real drawing in Scopture's managed sandbox. The drawing stays read-only unless the script calls `update_drawing(...)`. For engineering workflows, see the [Engineering Toolkit](https://site.scopture.com/docs/guides/engineering-toolkit).

---

## Key Design & Code Standards

* **Coordinate System & Units**. Positive X extends rightward and positive Y extends downward. Linear, arrow, and freedraw points are local to `x` and `y`. A segment can start at `(0, 0)` and end at a signed `(dx, dy)`. Width and height are non-negative extents. Angles are radians, and coordinates and dimensions use the element's declared scope.
* **Current File I/O Contract**: `parse_duc()` accepts a filesystem path and returns recursively wrapped `DucData` dictionaries with flattened snake_case fields. `serialize_duc()` writes a `.duc` file and returns its path; it does not return drawing bytes.
* **In-Place Mutation**: Use `duc.mutate_element()` for builder-created `ElementWrapper` or dataclass objects. Parsed `DucData` elements are dictionaries and should be edited through their existing fields. Never destroy and recreate an element merely to update it, because doing so can lose IDs, memberships, bindings, and other relationships.
* **Binding Preservation**: Preserve existing element IDs, `bound_elements`, group/region/block memberships, `frame_id`, `layer_id`, and instance relationships during edits.
* **Strict Builder Methods**: Methods are stage-specific. Confirm the active builder class and method signature in the active runtime before invocation.
* **Modular Model Elements (Components & Assemblies)**: When creating complex 3D models or assemblies, do not write a single monolithic script. Break the design into modular Model Elements:
  - **Parameters**: Elements defining dimensions, configuration values, or domain rules.
  - **Component Geometry**: Elements providing reusable geometric parts or helper functions without calling `emit_output(...)`.
  - **Assembly Root**: A top-level Model Element that imports components using `from duc_model.<element_id> import ...`, combines them into an assembly, and calls `emit_output(..., kind="parametric")` once, or `kind="ifc"` for a building (see the `scopture` skill for tagging build123d parts with IFC classes).
  Refer to [Model Modularization](https://duc.ducflair.com/docs/concepts/model-modularization) for dependency graphs, patterns, and `duc_model` import conventions.
* **Modular Doc Elements**: Long documents compose the same way: each chapter or shared style is its own Doc Element, imported with Typst `#import`/`#include` from `/scopture-docs/<element_id>.typ`. Scopture's document compiler resolves those paths; see [Compose Documents from Other Documents](https://site.scopture.com/docs/concepts/canvas-and-artifacts#compose-documents-from-other-documents).
* **Section Views via `viewerState` (Non-Destructive Clipping)**: Never perform boolean subtraction cuts on 3D CAD models (e.g. subtracting a cutting block in code) just to generate a section view or cutaway. Instead, configure the view state: set `viewer_state.clipping` (or `with_viewer_state(...)` with active X, Y, or Z clipping planes) on the Model Element. The 3D viewer renders the dynamic cross-section cut while keeping the underlying CAD model geometry complete, intact, and ready for fabrication or export. Refer to [Model Element](https://duc.ducflair.com/docs/concepts/elements/model-element).
* **Coloring 2D elements**. Set a solid color with `duc.create_solid_content("#2563EB")`, wrap it in `duc.create_background` for a fill or `duc.create_stroke` for an outline or open line, and pass the ordered `backgrounds` and `strokes` to `duc.create_simple_styles`. Apply the result with `ElementBuilder.with_styles`. Later entries paint over earlier ones. Final opacity combines the element opacity, each layer's opacity, and any alpha in the color. Preserve complete style arrays when changing one layer. See [Styling Elements](https://duc.ducflair.com/docs/guidelines/styling-elements) for closed-path overrides and examples.
* **No Duplicated API Reference**: Do not add volatile builder examples, serialization snippets, or schema catalogs to this skill. Improve the corresponding Duc documentation instead so `llms.txt` remains the maintained source.

---

## Additional Adapter References

For Scopture execution, consult [Python Sandbox](https://site.scopture.com/docs/automation/python-sandbox). `emit_output`, drawing snapshot/patch helpers and `duc_model` imports belong to that host runtime, not standalone `ducpy`.

The general DUC and `ducpy` routes above remain the primary sources. Use these versioned adapter references when a task targets another DUC interface:

- **SQL schema**: `https://ducflair.github.io/duc/reference/sql/`
- **Rust (`duc`)**: `https://ducflair.github.io/duc/reference/rust/duc/`
- **TypeScript / JavaScript (`ducjs`)**: `https://ducflair.github.io/duc/reference/typescript/`
- **PDF (`ducpdf`)**: `https://ducflair.github.io/duc/reference/pdf/`
- **SVG (`ducsvg`)**: `https://ducflair.github.io/duc/reference/svg`
