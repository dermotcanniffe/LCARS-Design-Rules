#!/usr/bin/env python3
"""Heuristic LCARS compliance check for HTML/CSS/YAML files.

Usage:
  python tools/validate_lcars.py [--strategy NAME] [--skip RULE,RULE] FILE [FILE ...]

It reads text only (plus any local stylesheet an HTML file links to) and checks
the subset of rules in ruleset/lcars-ruleset.json that a text scan can decide.
It does not render the page, so geometry rules (GEO-01, GEO-02, GEO-04, SPC-*)
need a visual check.

--strategy sets the colour limit for CLR-01. Choose single_hue, modern_accent,
or classic_multicolor. The limits are read from the ruleset. The default is
single_hue, which is the strictest.

--skip drops rules a file type cannot carry. For example, a Home Assistant theme
cannot hold TYP-01 or GEO-03.

Exit code 1 if any MUST rule fails. SHOULD failures print as warnings.
"""
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")
DEFAULT_LIMITS = {"single_hue": 5, "modern_accent": 5, "classic_multicolor": 8}


def colour_limits() -> dict:
    """Read the per-strategy colour limits from the ruleset, with defaults."""
    ruleset = Path(__file__).resolve().parent.parent / "ruleset" / "lcars-ruleset.json"
    try:
        data = json.loads(ruleset.read_text(encoding="utf-8"))
        return data["typography_and_color"]["palettes"]["max_colors_by_strategy"]
    except (OSError, KeyError, ValueError):
        return DEFAULT_LIMITS


def norm_hex(h: str) -> str:
    h = h.lower()
    return "#" + ("".join(c * 2 for c in h) if len(h) == 3 else h)


def check(text: str, max_colours: int = 5):
    results = []  # (rule_id, level, message)
    css = re.sub(r"/\*.*?\*/", "", text, flags=re.S)

    def fail(rule, level, msg):
        results.append((rule, level, msg))

    if re.search(r"box-shadow\s*:(?!\s*none)", css, re.I) or re.search(r"text-shadow\s*:(?!\s*none)", css, re.I) or re.search(r"drop-shadow\(", css, re.I):
        fail("FLT-02", "MUST", "shadow found (box-shadow, text-shadow, or drop-shadow)")
    if re.search(r"border(?:-(?:top|right|bottom|left))?\s*:\s*1px", css, re.I):
        fail("FLT-02", "MUST", "1px border found")
    if re.search(r"(?:linear|radial|conic)-gradient\(", css, re.I):
        fail("FLT-03", "SHOULD", "gradient found")

    if not re.search(r"(?:^|[\s;{])(?:--bg\s*:\s*|primary-background-color\s*:\s*\W?|lovelace-background\s*:\s*\W?|background(?:-color)?\s*:\s*)(?:#000000|#000|black)\b", css, re.I):
        fail("FLT-01", "MUST", "no #000000 page background declared")

    if not re.search(r"text-transform\s*:\s*uppercase", css, re.I):
        fail("TYP-01", "MUST", "text-transform: uppercase not declared")

    families = set()
    for m in re.finditer(r"font-family\s*:\s*([^;}]+)", css, re.I):
        first = m.group(1).split(",")[0].strip().strip("'\"").lower()
        families.add(first)
    if len(families) > 1:
        fail("TYP-02", "MUST", f"more than one primary font family: {sorted(families)}")

    sizes = {m.group(1).strip().lower() for m in re.finditer(r"(?<![-\w])font-size\s*:\s*([^;}]+)", css, re.I)}
    if len(sizes) > 3:
        fail("TYP-03", "MUST", f"{len(sizes)} distinct font-size values (limit 3): {sorted(sizes)}")

    colours = {norm_hex(m.group(1)) for m in HEX.finditer(css)} - {"#000000"}
    if len(colours) > max_colours:
        fail("CLR-01", "MUST", f"{len(colours)} colours besides black (limit {max_colours}): {sorted(colours)}")

    if not re.search(r"border-radius\s*:\s*999px", css, re.I):
        fail("GEO-03", "SHOULD", "no pill cap (border-radius: 999px) found")

    return results


def with_linked_css(path: Path, text: str) -> str:
    """Append the text of local stylesheets that an HTML file links to."""
    extra = []
    for m in re.finditer(r"<link[^>]*href=[\"']([^\"']+\.css)[\"'][^>]*>", text, re.I):
        href = m.group(1)
        if re.match(r"^[a-z]+:|^//", href, re.I):
            continue
        css_path = (path.parent / href).resolve()
        if css_path.is_file():
            extra.append(css_path.read_text(encoding="utf-8"))
    return text + "\n" + "\n".join(extra)


def main(argv):
    skip = set()
    strategy = "single_hue"
    args = list(argv)
    while args and args[0] in ("--skip", "--strategy"):
        if len(args) < 2:
            print(__doc__)
            return 2
        if args[0] == "--skip":
            skip = {r.strip() for r in args[1].split(",") if r.strip()}
        else:
            strategy = args[1]
        args = args[2:]
    limits = colour_limits()
    if strategy not in limits:
        print(f"Unknown strategy {strategy!r}. Choose one of: {', '.join(limits)}")
        return 2
    if not args:
        print(__doc__)
        return 2
    must_failed = False
    for name in args:
        path = Path(name)
        text = with_linked_css(path, path.read_text(encoding="utf-8"))
        results = [r for r in check(text, limits[strategy]) if r[0] not in skip]
        print(f"{name}: {'PASS' if not results else 'ISSUES'}")
        for rule, level, msg in results:
            print(f"  {level:6} {rule}  {msg}")
            must_failed |= level == "MUST"
    return 1 if must_failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
