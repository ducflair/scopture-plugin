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
from fetch_docs import link_hosted_doc_references
from package_common import copy_directory, copy_packaged_skills, merge_json_objects, package_root_contents_zip

DOC_FOLDERS = ("scopture/docs", "duc/docs", "duc/docs-ducpy", "duc/docs-sql")


def prepare_hosted_skills(skills_dir: Path) -> None:
    """Claude Directory requires drawing operations to use the hosted connector."""
    cli = skills_dir / "scopture-cli"
    if cli.is_dir():
        shutil.rmtree(cli)
    replacements = {
        "duc": {
            "Use this skill whenever a DUC drawing": (
                "Use this skill only for drawings accessible through Scopture's hosted MCP server. "
                "Run Python only in its managed sandbox. Apply this guidance when a DUC drawing"
            ),
            "Use `scopture run-python <file.duc>` via the CLI or `run_python_code` via MCP":
                "Use `run_python_code` through Scopture MCP",
        },
        "scopture": {
            " or pass `--view-config` to `scopture render`": "",
            "Do not bypass this through CLI, SQL, or Python.": "Do not bypass this restriction by any means.",
            "Use the `scopture mcp` server": "Use the hosted Scopture MCP server",
        },
    }
    for skill in skills_dir.glob("*/SKILL.md"):
        content = skill.read_text(encoding="utf-8")
        for original, replacement in replacements.get(skill.parent.name, {}).items():
            content = content.replace(original, replacement)
        if skill.parent.name == "scopture":
            content = re.sub(
                r"^\* \*\*Execution Surfaces\*\*: .*",
                "* **Drawing runtime**: Use only the hosted Scopture MCP tool `run_python_code` "
                "to run Python against a drawing. The job is read-only unless it calls `update_drawing(patch)`.",
                content,
                flags=re.MULTILINE,
            )
        skill.write_text(content, encoding="utf-8")
        link_hosted_doc_references(skill)
    index = skills_dir / "scopture" / "docs-index.md"
    if index.is_file():
        lines = index.read_text(encoding="utf-8").splitlines(keepends=True)
        pages = "".join(line for line in lines if "/docs/automation/cli-tool)" not in line)
        index.write_text(pages, encoding="utf-8")
    for folder in DOC_FOLDERS:
        path = skills_dir / folder
        if path.exists():
            shutil.rmtree(path)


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
    # Claude Directory uses the bundled PNG and an icon uploaded on the listing.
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
        shutil.copy2(REPO_ROOT / "assets" / "scopture-plugin-icon.png", claude_metadata / "icon.png")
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
        copy_packaged_skills(skills_source, package_root / "skills")
        prepare_hosted_skills(package_root / "skills")
        package_root_contents_zip(package_root, output_zip)

    print(f"Created {output_zip}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
