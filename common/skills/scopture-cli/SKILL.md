---
name: scopture-cli
description: "Inspect, query, test, mutate, diff, render, and export Scopture/DUC (`.duc`) drawings from the terminal with the `scopture` CLI. Use whenever the user has a local `.duc` file or remote drawing and wants to see what's in it, find or filter elements, run read-only or mutative SQL, test Python code or mutate drawing state/elements via the Python sandbox, compare two versions, render a preview image, extract embedded STEP/IFC files, export to STEP/DXF, review a drawing's charter or issues, or open it in the desktop app, even if they never mention the CLI. For understanding Scopture canvas standards specifically use the `scopture` skill; for writing `ducpy` code or adjacent logic to the `.duc` use the `duc` skill."
metadata:
  version: "1.4.6"
---
# Scopture CLI

The `scopture` CLI ships with the Scopture desktop app. It works on local `.duc` files (gzip-compressed SQLite) and on remote drawings. It is built for shell pipelines: it inspects, queries, mutates, diffs, renders, and exports.

## Before you start

1. Run `scopture --version`. If it isn't found, tell the user to install the Scopture app via `https://site.scopture.com/download`, and offer the `duc` skill as a way to read the file without the CLI.
2. Run `scopture <command> --help` before using any flag not shown below. Flags change; `--help` is authoritative.
3. Pick an output mode: `--raw` for piping into `jq`/`grep`/`head`, `--json` when you need an explicit `{"success": true, "data": ...}` envelope.

## Side effects

- **Read-only:** `ls`, `cat`, `elements`, `run-sql` (default read-only), `run-python` (read-only by default; only mutates if `update_drawing(...)` is called), `diff`, `files list`, `charter get`, `issues list`, `drawing get`, `auth status`, `ps`, `desktop status`.
- **Mutates drawing state:**
  - `charter rename <target> <name>`: changes the stored drawing name (charter title) locally or remotely. For a local `.duc`, the disk filename stays the same; remote renames require drawing edit access.
  - `update-drawing <drawing-id> <patch.json|->`: submits complete records as an incremental remote patch. Existing IDs replace records, new IDs add records, and omitted records remain. Use `--no-wait` to return the job ID immediately.
  - `run-python` (only when `update_drawing(patch)` is called): modifies drawing elements and atomically re-compresses local `.duc` files or commits remote drawing changes. Without calling `update_drawing(...)`, it is completely read-only and safe for testing scripts.
  - `run-sql --mutate`: executes mutative SQL statements directly, persisting changes to local `.duc` files or remote drawings.
- **Writes a file:** `render`, `export`, `files extract`. Direct output with `-o` to a scratch or outputs directory, never over the user's source drawing.
- **Changes the user's screen:** `scopture <file>`, `open`, `desktop focus`. Run these only when the user asks to open or show something. For inspection and background scripts, use the headless commands.

## Inspect

Drawings can hold thousands of elements. Never print a full `cat` into the conversation; start with `ls` for the shape of the drawing, then narrow.

```bash
scopture ls model.duc                          # tabular overview
scopture cat model.duc | grep -i motor | head  # NDJSON stream, one element per line
scopture elements list model.duc --element-type model --search "bracket"
scopture elements get model.duc <element-id>   # full geometry and parametric code
```

## Query & Mutate SQL (`run-sql`)

Discover the schema before writing queries rather than guessing column names:

```bash
# Read-only query (default)
scopture run-sql model.duc "SELECT name FROM sqlite_master WHERE type='table'"
scopture run-sql model.duc "SELECT id, element_type, label FROM elements LIMIT 10"
cat query.sql | scopture run-sql model.duc - --raw | jq .   # query from stdin

# Mutative SQL (--mutate flag)
scopture run-sql model.duc "UPDATE elements SET label = 'Front Bracket' WHERE id = 'elem-1'" --mutate
scopture run-sql model.duc "INSERT INTO layers (id, name, is_visible) VALUES ('layer-mfg', 'Manufacturing', 1)" --mutate
```

> [!NOTE]
> On local `.duc` files, `--mutate` executes in read-write mode, flushes WAL, and atomically re-compresses the `.duc` file.
> On remote drawings, the CLI runs SQL locally and commits authorized writes through the drawing service. Add `--server` to use cloud compute. For remote read-only queries with multiple databases, see `duc` skill for the `{db}` placeholder.

## Python Sandbox: Testing & State Mutation (`run-python`)

Use `run-python` to test code in Scopture's managed environment.

`run-python` is **read-only by default**. It only modifies the drawing if the script explicitly calls `update_drawing(patch)`. Use it to test logic, inspect elements, run calculations, or create/update drawing state (elements, 2D geometry, parametric 3D models, layers, blocks, or global state).

This command runs scripts in Scopture's **drawing-level Python runtime environment**, starting its own worker from the managed local profile while the desktop app is closed. Local files work offline after setup. Remote drawing IDs still need a session and a connection. Add `--server` to `run-python` or `run-sql` to opt into cloud compute on a remote drawing. See [Python Sandbox](https://site.scopture.com/docs/automation/python-sandbox) for embedded methods, engineering capabilities, output kinds and network/process restrictions:

```bash
# Test code or inspect elements safely (read-only, does not alter the drawing)
scopture run-python model.duc "from ducpy import ElementsClass; print('Testing logic against drawing...')"
scopture run-python model.duc --file ./test_calculations.py
scopture run-python model.duc --file ./inspect_model.py --json

# Mutate drawing state (only modifies drawing when update_drawing(...) is called)
scopture run-python model.duc "update_drawing({'elements': [{'id': 'box-1', 'element_type': 'rectangle', 'x': 100, 'y': 150, 'width': 200, 'height': 80}]})"

# Run a mutative Python script from a file or STDIN
scopture run-python model.duc --file ./create_parametric_bracket.py
cat mutate.py | scopture run-python model.duc -
```

> [!TIP]
> **Cross-Skill References**
> - **Canvas Patch & Styling Rules**: For patch semantics (`ADD`/`UPDATE`/`DELETE`), injected sandbox helpers, scientific libraries, and visual design standards, consult the **`scopture`** skill.
> - **Engineering workflows**: Choose libraries and review steps from the [Engineering Toolkit](https://site.scopture.com/docs/guides/engineering-toolkit).
> - **Programmatic Modeling & `.duc` Architecture**: For `ducpy` fluent builders, relational tables, and SQLite schema guidance, consult the **`duc`** skill.

## Diff, render, export

```bash
scopture diff baseline.duc modified.duc       # + added, - removed, ~ modified
scopture render model.duc -o <output-path>
scopture render model.duc -o <output-path> --element <element-id> --width 1920 --height 1080
scopture render model.duc --element <model-id> --view-config ./view.json -o <output-path>   # section cut via clipping planes (without modifying model)
scopture export model.duc --format step -o ./part.step   # also: --format dxf
scopture files list model.duc
scopture files extract model.duc <file-id> -o ./extracted_part.step
```

Choose a PNG output path for each render. Open the resulting image and inspect it before describing the result to the user.

## Remote drawings

The target can be a local path or a remote drawing UUID/slug. The CLI reuses the desktop app's login (OS credential store), so there is no separate sign-in.

```bash
scopture ls                          # no target: lists accessible remote drawings
scopture orgs list                   # organization names, IDs, and Personal workspace
scopture drawing get <drawing-id>
scopture auth status
```

## Review

```bash
scopture charter get model.duc       # requirements (MUST/SHOULD), constraints, decisions
scopture issues list DRAWING_ID --json
scopture issues messages DRAWING_ID ISSUE_ID --json
scopture issues reply DRAWING_ID ISSUE_ID --content 'See #42 for the mounting dimensions.'
```

Use the numeric `localId` from the issue list as a bare `#42` reference in Markdown prose for `issues reply` and `issues create --content`. Pass the internal issue ID as `ISSUE_ID`. Remote thread results include temporary URLs for accessible attachments. Match the `organizationId` in `scopture ls --json` to the ID from `scopture orgs list` when choosing a workspace.

## Common workflows

- **Test or run Python code:** Run `scopture run-python model.duc --file script.py` (or inline). The drawing stays read-only unless the script calls `update_drawing(...)`.
- **Section views & cutaways:** Never modify CAD geometry with boolean cuts for section views. Instead, pass `--view-config` with clipping planes to `scopture render` (or configure `viewerState` on the model element) to render dynamic cross-sections non-destructively. See the **`duc`** skill for design standards.
- **Find an element and show it:** `cat | grep` to locate it, take its ID, `elements get` to inspect it, `render --element` to see it, then view the PNG.
- **Mutate elements or add parametric models:** Submit complete remote records with `update-drawing`. For scripted patches and local files, call `update_drawing(...)` inside `run-python`. The open desktop drawing reconciles edits to its local file. If a job is pending, resume with `scopture check-job <job-id> --wait-ms 10000`; do not resubmit or switch to SQL. Render the completed change to verify.
- **What changed between two versions:** `diff`, then summarize the added/removed/modified counts and call out the notable elements. Render both if the change is visual.
- **Review briefing:** `charter get` + `issues list` + `diff` against the previous version.

## Exit codes

| Code | Meaning | What to do |
|---|---|---|
| 0 | Success | |
| 2 | Authentication failure | Run `scopture auth status`; ask the user to sign in through the desktop app |
| 3 | Target, element, or file not found | Run `scopture ls` to confirm the target and IDs |
| 4 | Invalid arguments or query syntax | Check `--help`; for SQL, re-check table and column names |
| 5 | Render error | Retry with a specific `--element` or a smaller size |
