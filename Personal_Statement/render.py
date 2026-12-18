#!/usr/bin/env python3
"""Render resume / CV PDFs.

    experiences/*.yaml          everything you have done (the single source of truth)
  + targets/<kind>/<name>.yaml  which pieces to show, in what order, with what wording
  + templates/                  HTML/CSS layout
  -> <kind>/<output>.pdf        printed with headless Chrome

Usage:
    python render.py                     # render every target (resume + cv)
    python render.py resume              # every target in targets/resume/
    python render.py resume default      # just targets/resume/default.yaml
    python render.py path/to/target.yaml # an explicit target file
    python render.py --list              # list targets
    python render.py resume --html       # also keep the intermediate .html (for debugging)
"""

import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
EXPERIENCE_DIR = ROOT / "experiences"
TARGET_DIR = ROOT / "targets"
TEMPLATE_DIR = ROOT / "templates"
KINDS = ("resume", "cv")

DEFAULT_PAGE = {"size": "Letter", "margin": "0.35in 0.4in"}
# target `style:` keys -> CSS variables in templates/style.css
STYLE_VARS = {
    "font_size": "--font-size",
    "name_size": "--name-size",
    "section_size": "--section-size",
    "line_height": "--line-height",
    "word_spacing": "--word-spacing",
    "bullet_gap": "--bullet-gap",
    "entry_gap": "--entry-gap",
    "section_gap": "--section-gap",
    "heading_color": "--heading",
    "bar_color": "--bar",
}


class RenderError(Exception):
    pass


# --------------------------------------------------------------------------- data

def load_experiences():
    """Merge the top-level keys of every experiences/*.yaml into one dict."""
    data = {}
    for path in sorted(EXPERIENCE_DIR.glob("*.yaml")):
        content = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for key, value in content.items():
            if key in data:
                raise RenderError(f"key '{key}' is defined twice (second time in {path.name})")
            data[key] = value
    return data


def normalize_bullets(bullets):
    out = []
    for i, b in enumerate(bullets or []):
        if isinstance(b, str):
            b = {"text": b}
        out.append({"id": b.get("id", str(i)), **b})
    return out


def pick_bullets(base, selection, where):
    """selection items: bullet id, bullet index, or {text: ...} for a one-off bullet."""
    by_id = {b["id"]: b for b in base}
    out = []
    for sel in selection:
        if isinstance(sel, dict):
            if "text" not in sel:
                raise RenderError(f"{where}: custom bullet needs a 'text' field: {sel}")
            out.append(sel)
        elif isinstance(sel, int):
            if not 0 <= sel < len(base):
                raise RenderError(f"{where}: bullet index {sel} out of range (0..{len(base) - 1})")
            out.append(base[sel])
        elif sel in by_id:
            out.append(by_id[sel])
        else:
            raise RenderError(f"{where}: unknown bullet '{sel}' (known: {', '.join(by_id)})")
    return out


def select_items(pool, spec, source):
    """Resolve a section's `items:` spec against a list of entries that have ids.

    spec forms:
      omitted / "all"          every entry, in file order
      {tags: [...], exclude: [...]}  entries sharing any tag, minus excluded ids
      [id, {id: ..., <field overrides>, bullets: [...]}, ...]
    """
    by_id = {e["id"]: e for e in pool}
    if spec in (None, "all"):
        chosen = [dict(e) for e in pool]
    elif isinstance(spec, dict):
        tags = set(spec.get("tags", []))
        exclude = set(spec.get("exclude", []))
        chosen = [dict(e) for e in pool
                  if e["id"] not in exclude and (not tags or tags & set(e.get("tags", [])))]
    else:
        chosen = []
        for item in spec:
            override = {"id": item} if isinstance(item, str) else dict(item)
            if override.get("id") not in by_id:
                raise RenderError(f"{source}: unknown id '{override.get('id')}' "
                                  f"(known: {', '.join(by_id)})")
            base = by_id[override["id"]]
            entry = {**base, **{k: v for k, v in override.items() if k != "bullets"}}
            if "bullets" in override:
                entry["bullets"] = pick_bullets(normalize_bullets(base.get("bullets")),
                                                override["bullets"], f"{source}/{base['id']}")
            chosen.append(entry)
    for e in chosen:
        if "bullets" in e:
            e["bullets"] = normalize_bullets(e["bullets"])
    return chosen


def resolve_section(section, data):
    s = dict(section)
    kind = s.setdefault("type", "entries")
    if "title" not in s:
        raise RenderError(f"section without a title: {section}")
    if kind == "summary":
        if "text" not in s:
            raise RenderError(f"summary section '{s['title']}' needs a 'text' field")
        return s

    default_source = {"education": "education", "publications": "publications",
                      "skills": "skills"}.get(kind)
    source = s.get("source", default_source)
    if source not in data:
        raise RenderError(f"section '{s['title']}': no data named '{source}' in experiences/")
    pool = data[source]

    if kind == "list":
        spec = s.get("items", "all")
        if spec == "all":
            s["items"] = list(pool)
        else:  # indices into the source list, or literal strings
            s["items"] = [pool[i] if isinstance(i, int) else i for i in spec]
    else:
        s["items"] = select_items(pool, s.get("items"), source)
    return s


def resolve_target(path):
    target = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    kind = target.get("kind") or path.parent.name
    if kind not in KINDS:
        raise RenderError(f"{path}: kind must be one of {KINDS} (set `kind:` or put it in targets/<kind>/)")
    target["kind"] = kind
    target["page"] = {**DEFAULT_PAGE, **(target.get("page") or {})}
    if not target.get("output"):
        suffix = "" if path.stem == "default" else f"-{path.stem}"
        target["output"] = f"Yue-Ma-{kind.title()}{suffix}.pdf"
    return target


# --------------------------------------------------------------------------- html

_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_UNDERLINE = re.compile(r"__(.+?)__")
_TAG = re.compile(r"(<[^>]+>)")
_HYPHENATED = re.compile(r"(\S+-\S+)")


def keep_hyphenated_words_whole(s):
    """Wrap words like "multi-domain" so a line never breaks at their hyphen."""
    parts = _TAG.split(s)
    for i in range(0, len(parts), 2):  # even indices are text, odd are tags
        parts[i] = _HYPHENATED.sub(r'<span class="nobr">\1</span>', parts[i])
    return "".join(parts)


def inline(text):
    """Escape HTML, then apply **bold**, __underline__ and [text](url)."""
    s = html.escape(" ".join(str(text).split()), quote=False)
    s = _LINK.sub(lambda m: f'<a href="{m[2].replace(chr(34), "%22")}"><u>{m[1]}</u></a>', s)
    s = _BOLD.sub(r"<strong>\1</strong>", s)
    s = _UNDERLINE.sub(r"<u>\1</u>", s)
    return Markup(keep_hyphenated_words_whole(s))


def make_publication_filter(highlight):
    def publication(p):
        authors = " ".join(str(p["authors"]).split())
        for name in highlight:
            authors = authors.replace(name, f"**{name}**")
        text = f'{authors}. "{p["title"]}." {p["venue"]}.'
        if p.get("note"):
            text += f' **{p["note"]}**.'
        return inline(text)
    return publication


def build_html(target, data):
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    env.filters["inline"] = inline
    env.filters["publication"] = make_publication_filter(data.get("highlight_author", []))

    profile = {
        "name": data["name"],
        "contact": [c if isinstance(c, dict) else {"text": str(c), "url": None}
                    for c in data.get("contact", [])],
    }
    for c in profile["contact"]:
        c.setdefault("url", None)

    style_vars = {}
    for key, value in (target.get("style") or {}).items():
        if key not in STYLE_VARS:
            raise RenderError(f"unknown style key '{key}' (known: {', '.join(STYLE_VARS)})")
        style_vars[STYLE_VARS[key]] = value

    sections = [resolve_section(s, data) for s in target.get("sections", [])]
    return env.get_template("document.html.j2").render(
        kind=target["kind"],
        profile=profile,
        sections=sections,
        page=target["page"],
        style_vars=style_vars,
        css=Markup((TEMPLATE_DIR / "style.css").read_text(encoding="utf-8")),
    )


# --------------------------------------------------------------------------- pdf

def find_chrome():
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                 "microsoft-edge", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        found = shutil.which(name) or (name if Path(name).exists() else None)
        if found:
            return found
    raise RenderError("Chrome/Chromium not found; install it or put it on PATH")


def html_to_pdf(html_path, pdf_path):
    # A throwaway profile keeps headless Chrome from attaching to a running browser.
    with tempfile.TemporaryDirectory() as profile_dir:
        cmd = [find_chrome(), "--headless=new", "--disable-gpu", "--no-first-run",
               f"--user-data-dir={profile_dir}", "--no-pdf-header-footer",
               f"--print-to-pdf={pdf_path}", html_path.as_uri()]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0 or not pdf_path.exists():
        raise RenderError(f"Chrome failed:\n{result.stderr[-2000:]}")


def page_count(pdf_path):
    if not shutil.which("pdfinfo"):
        return None
    out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    match = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(match[1]) if match else None


def render(target_path, data, keep_html=False):
    target = resolve_target(target_path)
    out_dir = ROOT / target["kind"]
    out_dir.mkdir(exist_ok=True)
    pdf_path = out_dir / target["output"]
    html_path = pdf_path.with_suffix(".html")
    html_path.write_text(build_html(target, data), encoding="utf-8")
    try:
        if pdf_path.exists():
            pdf_path.unlink()
        html_to_pdf(html_path, pdf_path)
    finally:
        if not keep_html:
            html_path.unlink()

    pages = page_count(pdf_path)
    note = f"{pages} page{'s' if pages != 1 else ''}" if pages else "rendered"
    limit = target.get("max_pages")
    if pages and limit and pages > limit:
        note += f"  ⚠ over max_pages={limit}: trim bullets or shrink style.font_size"
    print(f"{target_path.relative_to(ROOT)} -> {pdf_path.relative_to(ROOT)}  ({note})")


# --------------------------------------------------------------------------- cli

def collect_targets(args):
    if not args:
        return sorted(p for k in KINDS for p in (TARGET_DIR / k).glob("*.yaml"))
    if args[0].endswith((".yaml", ".yml")):
        return [Path(a).resolve() for a in args]
    kind, *names = args
    if kind not in KINDS:
        raise RenderError(f"first argument must be one of {KINDS} or a .yaml path, got '{kind}'")
    if not names:
        return sorted((TARGET_DIR / kind).glob("*.yaml"))
    paths = [TARGET_DIR / kind / f"{n}.yaml" for n in names]
    missing = [p for p in paths if not p.exists()]
    if missing:
        raise RenderError("no such target: " + ", ".join(str(p.relative_to(ROOT)) for p in missing))
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("targets", nargs="*", help="[resume|cv] [name ...]  or  path/to/target.yaml")
    parser.add_argument("--html", action="store_true", help="keep the intermediate HTML next to the PDF")
    parser.add_argument("--list", action="store_true", help="list available targets and exit")
    args = parser.parse_args()

    try:
        if args.list:
            for kind in KINDS:
                for p in sorted((TARGET_DIR / kind).glob("*.yaml")):
                    print(f"{kind:7} {p.stem}")
            return
        data = load_experiences()
        targets = collect_targets(args.targets)
        if not targets:
            raise RenderError("no targets found")
        for path in targets:
            render(path, data, keep_html=args.html)
    except RenderError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
