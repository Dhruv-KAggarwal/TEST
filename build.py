"""Build data.json + index.html from the ADI lab-manual PDF.

Usage:  python build.py "path/to/lab manual.pdf"
Needs:  pdftotext (poppler) on PATH.
"""
import codecs
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PDF = os.path.expanduser(
    "~/Downloads/DHRUV KUMAR AGGARRWAL_24CSE0317- Algorithm Design & "
    "Implementation-2024-CSE-5 SEM (1).pdf"
)


def cp1252_fallback(e):
    return (bytes(e.object[e.start:e.end]).decode("cp1252", "replace"), e.end)


codecs.register_error("cp1252fallback", cp1252_fallback)


def extract_text(pdf):
    txt = os.path.join(HERE, "_manual.txt")
    subprocess.run(["pdftotext", "-layout", pdf, txt], check=True)
    raw = open(txt, "rb").read()
    os.remove(txt)
    raw = raw.replace(b"\xfe\xff", b"").replace(b"\xff\xfe", b"")
    return (raw.decode("utf-8", errors="cp1252fallback")
               .replace("\r\n", "\n").replace("\x0c", "\n"))


def strip_chrome(text):
    """Drop repeated page headers and footers."""
    lines = text.split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("Department of CSE"))
    out = []
    for l in lines[start:]:
        s = l.strip()
        if s.startswith("Department of CSE") and "Lab Manual" in s:
            continue
        if s == "DHRUV KUMAR AGGARRWAL" or s.startswith("dhruv0130.becse24@chitkara.edu.in"):
            continue
        if re.match(r"^\d{1,3}\s+DHRUV KUMAR AGGARRWAL$", s):
            continue
        # bare page number, pushed right by -layout
        if re.match(r"^\d{1,3}$", s) and len(l) - len(l.lstrip()) > 8:
            continue
        out.append(l.rstrip())
    return "\n".join(out)


def dedent(t):
    t = re.sub(r"\n{3,}", "\n\n", t.replace("\r", "")).strip("\n")
    lines = t.split("\n")
    nz = [x for x in lines if x.strip()]
    if nz:
        pad = min(len(x) - len(x.lstrip()) for x in nz)
        if pad:
            lines = [x[pad:] if x.strip() else "" for x in lines]
    return "\n".join(lines).strip("\n")


def fix_glyphs(t):
    """A few fonts in the manual have a broken ToUnicode map, so the
    comparison symbols come out as "d / "e. Restore them. (Some constraint
    lines are scrambled in the PDF itself and cannot be recovered.)"""
    return t.replace('"d', "\u2264").replace('"e', "\u2265")


def unwrap(t):
    """pdftotext keeps the PDF's own line breaks; rejoin wrapped prose but
    leave short lines (sample input/output, constraints) on their own line."""
    head = re.compile(
        r"^(input|output|sample|example|constraint|note|explanation|test case|"
        r"format|function description|your task|task|returns|parameters)\b",
        re.I)

    def is_heading(s):
        s = s.strip()
        return bool(s) and (head.match(s) or (s.endswith(":") and len(s) < 45))

    out = []
    for line in t.split("\n"):
        s = line.rstrip()
        if (out and out[-1] and len(out[-1]) >= 70 and s.strip()
                and not is_heading(s)
                and not out[-1].rstrip().endswith(":")):
            out[-1] = out[-1].rstrip() + " " + s.strip()
        else:
            out.append(s)
    return "\n".join(out)


def reindent(code):
    """The manual indents code 3 spaces per level, with the odd line off by
    one from the PDF's column snapping. Snap every line to its real depth and
    re-emit at 4 spaces, so the JSON/API output lines up."""
    lines = code.split("\n")
    widths = [len(l) - len(l.lstrip()) for l in lines if l.strip()]
    pos = [w for w in widths if w > 0]
    if not pos:
        return code
    for step in (3, 2):
        near = sum(1 for w in pos if abs(w - step * round(w / step)) <= 1)
        if near / len(pos) >= 0.8:
            out = []
            for l in lines:
                if not l.strip():
                    out.append("")
                    continue
                depth = round((len(l) - len(l.lstrip())) / step)
                out.append("    " * depth + l.strip())
            return "\n".join(out)
    return code


def _strip_literals_and_comments(code):
    """Rough strip of char/string literals and comments, for bracket counting."""
    code = re.sub(r"'(?:\\.|[^'])'", "'x'", code)
    code = re.sub(r'"(?:\\.|[^"])*"', '"s"', code)
    code = re.sub(r"/\*.*?\*/", " ", code, flags=re.S)
    code = re.sub(r"//[^\n]*", " ", code)
    return code


def _balanced(code):
    bare = _strip_literals_and_comments(code)
    return all(bare.count(o) == bare.count(c)
               for o, c in (("{", "}"), ("(", ")"), ("[", "]")))


def repair_wrapped_comments(code):
    """The PDF wraps long // comments onto a second line, which loses the //
    and turns prose into live code (sometimes carrying a stray bracket).
    Comment those continuation lines back out, but only keep the repair if it
    actually makes the brackets balance, so real code is never commented out.
    """
    if _balanced(code):
        return code
    lines = code.split("\n")
    fixed = list(lines)
    previous_was_comment = False
    changed = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("//"):
            previous_was_comment = len(line.rstrip()) >= 60
            continue
        looks_like_code = (stripped.endswith((";", "{", "}", ","))
                           or "=" in stripped
                           or re.match(r"^(if|for|while|return|else|case|new)\b", stripped))
        if previous_was_comment and not looks_like_code:
            indent = len(line) - len(line.lstrip())
            fixed[i] = " " * indent + "// " + stripped
            changed = True
            previous_was_comment = True
            continue
        previous_was_comment = False
    if not changed:
        return code
    repaired = "\n".join(fixed)
    return repaired if _balanced(repaired) else code


def close_truncated_class(code):
    """One solution in the manual ends with its class brace missing. Close it,
    but only when that single brace is the sole imbalance.
    """
    bare = _strip_literals_and_comments(code)
    if bare.count("(") != bare.count(")") or bare.count("[") != bare.count("]"):
        return code
    missing = bare.count("{") - bare.count("}")
    if missing == 1:
        return code.rstrip() + "\n}"
    return code


def detect_lang(code):
    if re.search(r"\b(public\s+class|static\s+\w+\s+\w+\(|System\.out|import java)", code):
        return "java"
    if re.search(r"(?m)^\s*(def |class \w+:|print\()", code):
        return "python"
    if re.search(r"#include|std::|cout\s*<<", code):
        return "cpp"
    if re.search(r"(?m)^\s*(function |const |let )", code):
        return "javascript"
    return "java"


def parse(text):
    problems = []
    for i, chunk in enumerate(re.split(r"(?m)^\s*Aim:\s*", text)[1:], 1):
        head, _, rest = chunk.partition("\n")
        m = (re.search(r"(?m)^\s*Solution\s*:?\s*$", rest)
             or re.search(r"(?m)^\s*Solution\s*:", rest))
        question, solution = (rest[:m.start()], rest[m.end():]) if m else (rest, "")
        solution = close_truncated_class(repair_wrapped_comments(reindent(dedent(solution))))
        problems.append({
            "id": f"{i:03d}",
            "title": head.strip(),
            "question": fix_glyphs(unwrap(dedent(question))),
            "solution": solution,
            "language": detect_lang(solution),
        })
    return problems


def main():
    pdf = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PDF
    if not os.path.exists(pdf):
        sys.exit(f"PDF not found: {pdf}")

    problems = parse(strip_chrome(extract_text(pdf)))
    missing = [p["id"] for p in problems if not p["solution"]]
    print(f"parsed {len(problems)} problems; {len(missing)} without a solution")

    with open(os.path.join(HERE, "data.json"), "w", encoding="utf-8") as f:
        json.dump(problems, f, ensure_ascii=False, indent=1)

    # external.json holds anything you add yourself (LeetCode etc.)
    ext_path = os.path.join(HERE, "external.json")
    external = json.load(open(ext_path, encoding="utf-8")) if os.path.exists(ext_path) else []
    for i, e in enumerate(external, 1):
        e.setdefault("id", f"L{i:03d}")
        e.setdefault("language", detect_lang(e.get("solution", "")))
        e.setdefault("link", None)
    print(f"external.json: {len(external)} question(s)")

    merged = ([dict(p, source="pdf", link=None) for p in problems]
              + [dict(e, source="lc") for e in external])

    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    blob = json.dumps(merged, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__DATA__*/[]", blob)
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote data.json and index.html ({len(html)/1024:.0f} KB)")


if __name__ == "__main__":
    main()
