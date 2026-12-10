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

EXTERNAL_DUC_DOC_LINK = re.compile(
    r"\[([^\]]+)\]\(https?://(?:duc\.ducflair\.com/docs(?:/[^)]*)?|ducflair\.github\.io/duc/reference(?:/[^)]*)?)\)"
)
EXTERNAL_DUC_DOC_URL = re.compile(
    r"https?://(?:duc\.ducflair\.com/docs(?:/[^\s)\"'>]*)?|ducflair\.github\.io/duc/reference(?:/[^\s)\"'>]*)?)"
)
REMOVED_AUTOAPI_LINK = re.compile(r"\[([^\]]+)\]\(autoapi/[^)]+\)")


def remove_external_duc_doc_links(package_root: Path) -> None:
    """Keep DUC implementation guidance inside the uploaded plugin archive."""
    for path in package_root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt"}:
            continue
        content = path.read_text(encoding="utf-8")
        content = REMOVED_AUTOAPI_LINK.sub(r"\1", content)
        content = EXTERNAL_DUC_DOC_LINK.sub(r"\1", content)
        content = EXTERNAL_DUC_DOC_URL.sub("", content)
        path.write_text(content, encoding="utf-8")


def make_duc_references_self_contained(package_root: Path) -> None:
    duc_skill = package_root / "skills" / "duc"
    reference = duc_skill / "docs-ducpy"
    shutil.rmtree(reference / "autoapi")
    for name in ("index.md", "llms.txt", "downloads.md"):
        (reference / name).unlink(missing_ok=True)
    shutil.rmtree(duc_skill / "docs-sql", ignore_errors=True)

    skill = duc_skill / "SKILL.md"
    content = skill.read_text(encoding="utf-8")
    old_reference = "**Bundled `ducpy` API reference** (`./docs-ducpy/llms.txt`, `./docs-ducpy/*.md`)"
    old_sql_reference = "**Bundled SQLite schema reference** (`./docs-sql/schema.md`, `./docs-sql/llms.txt`)"
    old_summary = (
        "Detailed API signatures, concepts, schema tables, and worked examples are bundled directly "
        "inside the relative `./docs/`, `./docs-ducpy/`, and `./docs-sql/` folders of this skill."
    )
    old_hierarchy = """1. **Runtime introspection of the installed `ducpy` package**
2. **Bundled `ducpy` API reference** (`./docs-ducpy/llms.txt`, `./docs-ducpy/*.md`)
3. **Bundled SQLite schema reference** (`./docs-sql/schema.md`, `./docs-sql/llms.txt`)
4. **Bundled DUC concept guides** (`./docs/llms.txt`, `./docs/*.md`)
5. **Existing worked examples** (`./docs-ducpy/examples.md`)"""
    if not all(marker in content for marker in (old_reference, old_sql_reference, old_summary, old_hierarchy)):
        raise ValueError("The DUC skill's bundled reference entries have changed.")
    content = (
        content.replace(
            old_reference,
            "**Bundled `ducpy` worked examples** (`./docs-ducpy/examples.md`)",
        )
        .replace(
            old_sql_reference,
            "**The current `.duc` container's SQLite schema**, inspected read-only",
        )
        .replace(
            old_summary,
            "This compact Claude bundle includes DUC concept guides and worked examples. Use the installed "
            "`ducpy` version for API and schema details; this skill does not fetch those instructions from a remote site.",
        )
        .replace(
            old_hierarchy,
            """1. **Runtime introspection of the installed `ducpy` package**
2. **Bundled DUC concept guides** (`./docs/llms.txt`, `./docs/*.md`)
3. **Bundled worked examples** (`./docs-ducpy/examples.md`)""",
        )
    )

    adapter_heading = "\n## Additional Adapter References\n"
    before_adapters, found, _ = content.partition(adapter_heading)
    if not found:
        raise ValueError("The DUC skill's adapter reference section has changed.")
    content = before_adapters.rstrip() + "\n"
    skill.write_text(content, encoding="utf-8")
    remove_external_duc_doc_links(package_root)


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
        make_duc_references_self_contained(package_root)
        package_root_contents_zip(package_root, output_zip)

    print(f"Created {output_zip}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
