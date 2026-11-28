#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""Split an Obsidian Web Clipper "Export all settings" file into one JSON
file per template, in the same format as a single-template export.

Usage: uv run split_export.py obsidian-web-clipper-settings.json [output_dir]
"""
import json
import re
import sys
from pathlib import Path


def slugify(name):
    """Turn a template name into a lowercase, filename-safe slug.

    Runs of characters other than a-z and 0-9 collapse into a single hyphen,
    and leading or trailing hyphens are stripped. For example, "IMDB TV
    Series" becomes "imdb-tv-series". Falls back to "template" if nothing
    usable is left (e.g. a name made entirely of symbols).
    """
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "template"


def clean(template):
    """Return a copy of a template in single-template export format.

    The bulk export stores internal bookkeeping that a single-template export
    leaves out: the template's `id`, its `context`, and an
    `id` on every property. These are removed so the output matches what
    Web Clipper's per-template Export button produces.
    """
    # Single-template exports omit the internal ids and the empty context
    out = {k: v for k, v in template.items() if k not in ("id", "context")}
    out["properties"] = [
        {k: v for k, v in p.items() if k != "id"}
        for p in template.get("properties", [])
    ]
    return out


def main():
    """Read the settings export and write one file per template.

    Arguments: the path to the settings export, then an optional output
    directory (default: `templates`). Each file is named `<slug>-clipper.json`.
    Existing files with the same name are overwritten.
    """
    src = Path(sys.argv[1])
    dest = Path(sys.argv[2] if len(sys.argv) > 2 else "templates")
    dest.mkdir(parents=True, exist_ok=True)

    data = json.loads(src.read_text(encoding="utf-8"))

    # Prefer template_list as the source of all template objects. If it is
    # missing or empty, fall back to scanning for template_<id> keys.
    ids = data.get("template_list") or [
        k[len("template_"):] for k in data if k.startswith("template_") and k != "template_list"
    ]

    # Count how often each slug has appeared so templates that share a name
    # get distinct filenames (-2, -3, ...) instead of overwriting each other.
    seen = {}
    for tid in ids:
        template = data.get("template_" + tid)
        # template_list can reference ids that no longer have an entry
        if not template:
            continue
        slug = slugify(template["name"])
        seen[slug] = seen.get(slug, 0) + 1
        suffix = "" if seen[slug] == 1 else f"-{seen[slug]}"
        path = dest / f"{slug}{suffix}-clipper.json"
        # ensure_ascii=False keeps non-ASCII characters readable in the files,
        # and the trailing newline keeps git from flagging a missing EOF newline
        path.write_text(
            json.dumps(clean(template), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        print("Wrote", path)


if __name__ == "__main__":
    main()