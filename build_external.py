"""Assemble external.json from the per-unit source files in source/.

Each source module exposes ITEMS, a list of dicts:

    dict(lc=1, slug="two-sum", title="Two Sum", level="Easy",
         unit="Unit 2 - Arrays and Strings", topic="Hashing",
         question='''...''', solution='''...''')

lc/slug are omitted for the custom implementations that are not on LeetCode.
Run:  python build_external.py      (then python build.py <pdf> to refresh the site)
"""
import importlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ORDER = [
    "source.u1_complexity",
    "source.u2a_arrays",
    "source.u2b_two_pointers",
    "source.u2c_sliding_window",
    "source.u2d_binary_search",
    "source.u2e_strings",
    "source.u3_greedy",
    "source.u4_stack_queue",
    "source.u5_hashing",
    "source.u6_backtracking",
    "source.u6b_dp",
    "source.u7a_trees",
    "source.u7b_bst",
    "source.u7c_trie",
    "source.u8_heap",
    "source.u9a_traversal",
    "source.u9b_dsu_bipartite",
    "source.u9c_topological",
    "source.u9d_shortest_path",
    "source.u9e_mst",
    "source.extras",
]


def clean(t):
    """Trim the triple-quoted literals and drop trailing blanks."""
    lines = [l.rstrip() for l in t.strip("\n").split("\n")]
    return "\n".join(lines).strip("\n")


def main():
    out, seen, dupes = [], {}, []
    for mod_name in ORDER:
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            print(f"  (skipped, not written yet: {mod_name})")
            continue
        for item in mod.ITEMS:
            lc = item.get("lc")
            if lc and lc in seen:
                dupes.append((lc, item["title"]))
                continue
            if lc:
                seen[lc] = item["title"]
            entry = {
                "id": None,
                "title": item["title"],
                "question": clean(item["question"]),
                "solution": clean(item["solution"]),
                "language": item.get("language", "java"),
                "link": (f"https://leetcode.com/problems/{item['slug']}/"
                         if item.get("slug") else None),
                "lc": lc,
                "level": item.get("level", ""),
                "unit": item.get("unit", ""),
                "topic": item.get("topic", ""),
            }
            out.append(entry)

    for i, e in enumerate(out, 1):
        e["id"] = f"L{i:03d}"

    # sanity checks
    problems = []
    for e in out:
        if not e["question"] or not e["solution"]:
            problems.append(f"{e['id']} {e['title']}: empty question or solution")
        if e["language"] == "java" and not re.search(r"\bclass\s+\w+", e["solution"]):
            problems.append(f"{e['id']} {e['title']}: solution has no class")
        for field in ("question", "solution"):
            if "\t" in e[field]:
                problems.append(f"{e['id']} {e['title']}: tab in {field}")
        # ignore brackets that live inside char or string literals
        code = re.sub(r"'(?:\\.|[^'])'", "'x'", e["solution"])
        code = re.sub(r'"(?:\\.|[^"])*"', '"s"', code)
        for open_c, close_c in (("{", "}"), ("(", ")"), ("[", "]")):
            if code.count(open_c) != code.count(close_c):
                problems.append(
                    f"{e['id']} {e['title']}: unbalanced {open_c}{close_c}")
        if not e["question"].startswith(("See ", "see ")):
            for heading in ("Input Format:", "Output Format:"):
                if heading not in e["question"]:
                    problems.append(f"{e['id']} {e['title']}: no {heading}")

    with open(os.path.join(HERE, "external.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    by_unit = {}
    for e in out:
        by_unit[e["unit"]] = by_unit.get(e["unit"], 0) + 1
    for unit, n in by_unit.items():
        print(f"  {n:>3}  {unit}")
    print(f"\nwrote external.json with {len(out)} questions")
    if dupes:
        print(f"skipped {len(dupes)} duplicate(s): " +
              ", ".join(f"{t} ({lc})" for lc, t in dupes))
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  " + p)
        sys.exit(1)


if __name__ == "__main__":
    main()
