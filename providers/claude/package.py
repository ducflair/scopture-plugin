#!/usr/bin/env python3
"""Package the shared Scopture skills and MCP config as a Claude plugin."""

import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from package_common import copy_directory, package_root_contents_zip, update_json_version

DUCPY_REFERENCE = "https://ducflair.github.io/duc/reference/python/"


def trim_ducpy_reference(package_root: Path) -> None:
    duc_skill = package_root / "skills" / "duc"
    reference = duc_skill / "docs-ducpy"
    shutil.rmtree(reference / "autoapi")
    for path in reference.iterdir():
        if path.is_file() and path.suffix in {".md", ".txt"}:
            content = path.read_text(encoding="utf-8")
            content = re.sub(r"(?<=\]\()autoapi/", DUCPY_REFERENCE + "autoapi/", content)
            path.write_text(content, encoding="utf-8")

    skill = duc_skill / "SKILL.md"
    content = skill.read_text(encoding="utf-8")
    old_reference = "**Bundled `ducpy` API reference** (`./docs-ducpy/llms.txt`, `./docs-ducpy/*.md`)"
    if old_reference not in content:
        raise ValueError("The DUC skill's bundled API reference entry has changed.")
    content = content.replace(
        old_reference,
        f"**Hosted [`ducpy` API reference]({DUCPY_REFERENCE})** (indexed in `./docs-ducpy/llms.txt`)",
    ).replace(
        "Detailed API signatures, concepts, schema tables, and worked examples are bundled directly",
        "Concepts, schema tables, and worked examples are bundled directly",
    )
    skill.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Package the Scopture Claude plugin.")
    parser.add_argument("--version", required=True)
    parser.add_argument("--skills-dir", default=".release-staging/skills")
    parser.add_argument("--out-dir", default="dist")
    args = parser.parse_args()

    version = args.version.lstrip("v")
    plugin_source = REPO_ROOT / "common"
    skills_source = (REPO_ROOT / args.skills_dir).resolve()
    out_dir = (REPO_ROOT / args.out_dir).resolve()
    source_manifest = plugin_source / ".claude-plugin" / "plugin.json"
    if not source_manifest.is_file() or not skills_source.is_dir():
        raise FileNotFoundError("Claude plugin manifest or staged shared skills were not found")

    out_dir.mkdir(parents=True, exist_ok=True)
    output_zip = out_dir / f"claude-scopture-plugin-{version}.zip"
    with tempfile.TemporaryDirectory(prefix="scopture-claude-") as temp_dir:
        package_root = Path(temp_dir) / "package"
        package_root.mkdir()

        copy_directory(plugin_source / ".claude-plugin", package_root / ".claude-plugin")
        update_json_version(package_root / ".claude-plugin" / "plugin.json", version)
        for file_name in (".mcp.json", "README.md"):
            source = plugin_source / file_name
            if source.is_file():
                shutil.copy2(source, package_root / file_name)
        license_source = REPO_ROOT / "LICENSE"
        if license_source.is_file():
            shutil.copy2(license_source, package_root / "LICENSE")
        copy_directory(skills_source, package_root / "skills")
        trim_ducpy_reference(package_root)
        package_root_contents_zip(package_root, output_zip)

    print(f"Created {output_zip}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
