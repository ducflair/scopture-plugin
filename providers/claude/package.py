#!/usr/bin/env python3
"""Package the shared Scopture skills and MCP config as a Claude plugin."""

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from package_common import copy_directory, merge_json_objects, package_root_contents_zip

DUCPY_REFERENCE = "https://ducflair.github.io/duc/reference/python/"
SQL_REFERENCE = "https://ducflair.github.io/duc/reference/sql/"


def trim_hosted_references(package_root: Path) -> None:
    duc_skill = package_root / "skills" / "duc"
    reference = duc_skill / "docs-ducpy"
    shutil.rmtree(reference / "autoapi")
    for path in reference.iterdir():
        if path.is_file() and path.suffix in {".md", ".txt"}:
            content = path.read_text(encoding="utf-8")
            content = re.sub(r"(?<=\]\()autoapi/", DUCPY_REFERENCE + "autoapi/", content)
            path.write_text(content, encoding="utf-8")

    sql_reference = duc_skill / "docs-sql"
    (sql_reference / "schema.md").unlink()
    sql_index = sql_reference / "llms.txt"
    sql_index.write_text(
        re.sub(
            r"(?<=\]\()schema\.md#",
            SQL_REFERENCE + "#",
            sql_index.read_text(encoding="utf-8"),
        ),
        encoding="utf-8",
    )

    skill = duc_skill / "SKILL.md"
    content = skill.read_text(encoding="utf-8")
    old_reference = "**Bundled `ducpy` API reference** (`./docs-ducpy/llms.txt`, `./docs-ducpy/*.md`)"
    old_sql_reference = "**Bundled SQLite schema reference** (`./docs-sql/schema.md`, `./docs-sql/llms.txt`)"
    old_summary = (
        "Detailed API signatures, concepts, schema tables, and worked examples are bundled directly "
        "inside the relative `./docs/`, `./docs-ducpy/`, and `./docs-sql/` folders of this skill."
    )
    if not all(marker in content for marker in (old_reference, old_sql_reference, old_summary)):
        raise ValueError("The DUC skill's bundled reference entries have changed.")
    content = (
        content.replace(
            old_reference,
            f"**Hosted [`ducpy` API reference]({DUCPY_REFERENCE})** (indexed in `./docs-ducpy/llms.txt`)",
        )
        .replace(
            old_sql_reference,
            f"**Hosted [SQLite schema reference]({SQL_REFERENCE})** (indexed in `./docs-sql/llms.txt`)",
        )
        .replace(
            old_summary,
            "Concepts and worked examples are bundled inside the relative `./docs/` and `./docs-ducpy/` "
            "folders of this skill; the hosted API and SQL schema references are linked below.",
        )
    )
    skill.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Package the Scopture Claude plugin.")
    parser.add_argument("--version", required=True)
    parser.add_argument("--skills-dir", default=".release-staging/skills")
    parser.add_argument("--out-dir", default="dist")
    args = parser.parse_args()

    version = args.version.lstrip("v")
    plugin_source = Path(__file__).resolve().with_name("plugin")
    skills_source = (REPO_ROOT / args.skills_dir).resolve()
    out_dir = (REPO_ROOT / args.out_dir).resolve()
    if not skills_source.is_dir():
        raise FileNotFoundError(f"Staged shared skills were not found: {skills_source}")

    portable_manifest = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    portable_manifest.pop("$schema", None)
    portable_manifest.pop("extensions", None)
    # Claude listing icons must be relative paths bundled in the plugin; the Claude overlay owns that field.
    portable_manifest.pop("icon", None)
    manifest_overlay = plugin_source / "manifest-overlay.json"
    manifest = merge_json_objects(
        portable_manifest, json.loads(manifest_overlay.read_text(encoding="utf-8"))
    )
    manifest["version"] = version

    portable_mcp = json.loads((REPO_ROOT / "mcp.json").read_text(encoding="utf-8"))
    mcp_overlay = plugin_source / "mcp-overlay.json"
    mcp = merge_json_objects(
        {"mcpServers": portable_mcp["mcpServers"]},
        json.loads(mcp_overlay.read_text(encoding="utf-8")),
    )
    for name, server in mcp["mcpServers"].items():
        transport = server["type"]
        if transport not in {"http", "sse"}:
            raise ValueError(f"Configure a native HTTP or SSE transport for '{name}' in {mcp_overlay.name}.")

    out_dir.mkdir(parents=True, exist_ok=True)
    output_zip = out_dir / f"claude-scopture-plugin-{version}.zip"
    with tempfile.TemporaryDirectory(prefix="scopture-claude-") as temp_dir:
        package_root = Path(temp_dir) / "package"
        copy_directory(plugin_source, package_root)
        for overlay in (manifest_overlay, mcp_overlay):
            (package_root / overlay.name).unlink()
        claude_metadata = package_root / ".claude-plugin"
        claude_metadata.mkdir(exist_ok=True)
        (claude_metadata / "plugin.json").write_text(
            json.dumps(manifest, indent=2) + "\n",
            encoding="utf-8",
        )
        (package_root / ".mcp.json").write_text(
            json.dumps(mcp, indent=2) + "\n",
            encoding="utf-8",
        )
        license_source = REPO_ROOT / "LICENSE"
        if license_source.is_file():
            shutil.copy2(license_source, package_root / "LICENSE")
        copy_directory(skills_source, package_root / "skills")
        trim_hosted_references(package_root)
        package_root_contents_zip(package_root, output_zip)

    print(f"Created {output_zip}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
