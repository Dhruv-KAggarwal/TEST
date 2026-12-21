# ADI Lab Manual — 24CSE0317

Searchable site + JSON API for all **241 problems** from the Algorithm Design &
Implementation lab manual (question + solution, extracted from the PDF).

## Files

| File | What it is |
|---|---|
| `index.html` | The whole site — **one self-contained file**, data embedded. Open it by double-clicking; no server needed. |
| `data.json` | The dataset (`id`, `title`, `question`, `solution`, `language`). |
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

| Request | Gives you |
|---|---|
| `GET /api?topic` | List of every topic name with its number |
| `GET /api?topic=001` | Answer by number — `001`, `01`, `1` all work |
| `GET /api?topic=Factorial using recursion` | Answer by exact topic name (case-insensitive) |
| `GET /api?topic=001 Factorial using recursion` | Numbered form also works |
| `GET /api?q=knapsack` | Keyword search across topic names |
| `GET /api/topic/Solve%20Sudoku` | Path form, same as `?topic=` |
| `GET /data.json` | The entire dataset at once |

**List response**

```json
{
  "ok": true,
  "count": 241,
  "topics": [{ "id": "001", "topic": "Factorial using recursion" }]
}
```

**Answer response**

```json
{
  "ok": true,
  "id": "001",
  "topic": "Factorial using recursion",
  "question": "Write a recursive function factorial …",
  "solution": "class Result { … }",
  "language": "java"
}
```

An unknown topic returns `404` with a `suggestions` array of near matches.

## Rebuilding from the PDF

```powershell
python build.py "C:\path\to\lab manual.pdf"
```

Needs `pdftotext` (poppler) on PATH. Prints how many problems it parsed.
