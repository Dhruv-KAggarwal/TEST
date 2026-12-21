# ADI Lab Manual — 24CSE0317

Searchable site + JSON API for all **241 problems** from the Algorithm Design &
Implementation lab manual (question + solution, extracted from the PDF), plus any
external questions you add yourself.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole site — **one self-contained file**, data embedded. Open it by double-clicking; no server needed. |
| `data.json` | The 241 lab-manual questions (`source: "pdf"`). |
| `external.json` | Your own additions — LeetCode etc. (`source: "lc"`). |
| `api/index.js` | Vercel serverless function that serves the API. |
| `template.html` | Source template for `index.html` (edit this, not `index.html`). |
| `build.py` | Regenerates `data.json` + `index.html` from the PDF. |
| `vercel.json` | Routing so `/api` works. |

## Deploy to Vercel

```powershell
npm i -g vercel
```

```powershell
vercel --prod
```

Accept the defaults (framework: **Other**, no build command, output dir: root).
Or push the folder to GitHub and hit *Import Project* on vercel.com — nothing to configure.

## API

All responses are JSON, CORS open.

### Which set to search

| Prefix | Searches | Example |
|---|---|---|
| *(none)* | lab manual only — 241 questions | `/api?topic=001` |
| `lc?` | your external questions only | `/api?lc?topic=Two Sum` |
| `all?` | both sets together | `/api?all?q=knapsack` |

Every response carries a `scope` field, and every entry carries `source`
(`"pdf"` or `"lc"`), so you always know where an answer came from.

`?all&q=`, `?source=all&q=` and `?scope=all&q=` all mean the same as `?all?q=` —
use whichever you prefer.

### Trimming and paging the response

By default an answer is **compact**: nothing is repeated, and the solution
comes back minified onto a single line. Ask for the laid-out source explicitly.

| Flag | Effect |
|---|---|
| *(none)* | Compact JSON, solution on one line — about 1 KB per answer |
| `&soln` | Only the solution, **properly formatted** plain text. `&ques` gives only the statement. |
| `&pretty` | JSON with the indented solution plus `question_lines` / `solution_lines` |
| `&format=text` | The whole entry as plain text instead of JSON |
| `&p1` `&p2` `&p3` … | The response in 3000-character pages |

The minifier strips comments and collapses whitespace, but copies string and
char literals verbatim, so a brace or a `//` inside one survives. Every one of
the 403 solutions is bracket-balanced after minifying.

The page holding the end of the body finishes with `+++++++++++++++END+++++++++`,
and any page past the end returns that marker on its own. `X-Page` and
`X-Total-Pages` response headers tell you where you are. A page is always
`text/plain`, because a slice of JSON would not parse by itself.

Flags combine with the scopes: `/api?lc?topic=N-Queens&soln&p1`.

Use these when your client has an output limit — the full topic list is
about 20 KB, which will overflow a small console.

### Endpoints

| Request | Gives you |
|---|---|
| `GET /api?topic` | List of every topic name with its number |
| `GET /api?topic=001` | Answer by number — `001`, `01`, `1` all work |
| `GET /api?topic=Factorial using recursion` | Answer by exact topic name (case-insensitive) |
| `GET /api?topic=001 Factorial using recursion` | Numbered form also works |
| `GET /api?q=knapsack` | Keyword search over titles **and** question text |
| `GET /api?lc?topic=L001` | External question by id (`L001`, or just `1` inside `lc` scope) |
| `GET /api?all?topic=Two Sum` | Looks in both sets |
| `GET /api?topic=001&format=text` | Plain text instead of JSON — see below |
| `GET /data.json` | The whole lab-manual dataset at once |

### Answer response

```json
{
  "ok": true,
  "scope": "pdf",
  "id": "001",
  "topic": "Factorial using recursion",
  "source": "pdf",
  "link": null,
  "language": "java",
  "question": "Write a recursive function factorial …",
  "question_lines": ["Write a recursive function …", "Input Format:"],
  "solution": "class Result { … }",
  "solution_lines": ["class Result {", "    static int factorial(int n) {"]
}
```

`question_lines` / `solution_lines` are the same text split line by line, so the
code stays readable in a raw JSON viewer instead of collapsing into one long
string full of `\n`. If you only want the code, add `&format=text` and you get
plain text back with real line breaks.

An unknown topic returns `404` with a `suggestions` array of near matches
(searched across **both** sets, so a miss in `pdf` scope can still point you at
an external question).

### Ids

Lab-manual questions are `001` to `241`. External questions are `L001` to
`L162`. Inside `lc` scope a plain number works too, so `/api?lc?topic=097` and
`/api?lc?topic=L097` are the same request. In `all` scope use the `L` prefix,
since a plain number there means the lab manual.

## The external set

`external.json` is generated from the per-unit modules in `source/`, which hold
the 152 LeetCode problems of the syllabus roadmap plus 10 custom
implementations, each written in the lab manual's format with a Java solution.

```powershell
python build_external.py
```

| Unit | Count |
|---|---|
| 1 — Algorithm analysis and complexity | 6 |
| 2 — Arrays and strings | 39 |
| 3 — Greedy algorithms | 12 |
| 4 — Stack and queue | 11 |
| 5 — Hashing and mapping | 12 |
| 6 — Recursion and backtracking | 14 |
| 6 — Dynamic programming | 10 |
| 7 — Trees, BST and trie | 19 |
| 8 — Heap and priority queue | 7 |
| 9 — Graphs | 22 |
| Custom implementations | 10 |

Two problems appear twice in the roadmap (Sliding Window Maximum 239 and Top K
Frequent Elements 347) and are stored once. The custom implementations cover
only what the lab manual does not already contain: sieve, Fibonacci complexity,
extended Euclid, Rabin-Karp, DSU, Dijkstra, Bellman-Ford, Floyd-Warshall, Prim
and Kruskal.

The builder validates every entry — non-empty fields, a class in the solution,
balanced brackets outside string and char literals, and the required headings —
and refuses to write a broken file.

**The Java solutions have not been compiled**, since there is no JDK in the
build environment; they were written and checked structurally, not run.

## Adding your own questions

Append to `external.json`, or better, add to the matching module in `source/`
and re-run `build_external.py`. The raw file format is:

```json
{
  "id": "L002",
  "title": "Valid Parentheses",
  "question": "Given a string s containing just the characters …",
  "solution": "class Solution {\n    public boolean isValid(String s) { … }\n}",
  "language": "java",
  "link": "https://leetcode.com/problems/valid-parentheses/"
}
```

Only `title`, `question` and `solution` are required — `id` (`L001`, `L002`…),
`language` and `link` are filled in automatically if you leave them out.
The API picks the file up on the next deploy. To get them into `index.html` too,
re-run `build.py`.

## Rebuilding from the PDF

```powershell
python build.py "C:\path\to\lab manual.pdf"
```

Needs `pdftotext` (poppler) on PATH. It extracts the text, strips page
headers/footers, rejoins the PDF's hard line wraps, and re-indents the Java at
four spaces per level.

### Known limitation

In 25 of the 241 questions the trailing **Constraints** line comes out
partly scrambled (e.g. `1 "1d "1d0 n`). This is damage in the PDF itself — the
font's character map is broken on those lines, and the text is equally garbled
however it's extracted. The problem statements, sample I/O and all 241
solutions are unaffected.
