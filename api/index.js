// Vercel serverless function — ADI Lab Manual API
//
//   /api?topic=...        PDF lab-manual questions only   (source: "pdf")
//   /api?lc?topic=...     external questions only         (source: "lc")
//   /api?all?topic=...    both sets
//
// Same three scopes work with ?q= (keyword search) and with no argument
// at all (topic list). `lc` entries live in external.json.

const pdf = require('../data.json');
const ext = require('../external.json');

// ---------------------------------------------------------------- dataset

const tag = (rows, source) =>
  rows.map((p, i) => ({
    id: p.id || (source === 'lc' ? 'L' + String(i + 1).padStart(3, '0')
                                 : String(i + 1).padStart(3, '0')),
    title: p.title,
    question: p.question || '',
    solution: p.solution || '',
    language: p.language || 'java',
    link: p.link || null,
    source
  }));

const SETS = { pdf: tag(pdf, 'pdf'), lc: tag(ext, 'lc') };
SETS.all = SETS.pdf.concat(SETS.lc);

// ---------------------------------------------------------------- matching

const norm = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

// "01 Two Sum" / "Two Sum 001" -> drop the number
const stripNum = s =>
  norm(s).replace(/^(l\s*)?\d{1,3}\s+/, '').replace(/\s+(l\s*)?\d{1,3}$/, '');

function find(raw, rows) {
  const q = String(raw).trim();

  // bare number: 1 / 01 / 001, or L1 / L001 for an external entry
  const num = q.match(/^(l)?\s*(\d{1,3})$/i);
  if (num) {
    const n = String(parseInt(num[2], 10)).padStart(3, '0');
    const want = num[1] ? 'L' + n : n;
    return rows.find(p => p.id === want)
        || rows.find(p => p.id === 'L' + n)   // lc scope, plain number given
        || null;
  }
  const n = norm(q);
  const s = stripNum(q);
  return rows.find(p => norm(p.title) === n)
      || rows.find(p => norm(p.title) === s)
      || rows.find(p => norm(p.id + ' ' + p.title) === n)
      || null;
}

function search(raw, rows, limit) {
  const words = norm(raw).split(' ').filter(Boolean);
  if (!words.length) return [];
  return rows
    .map(p => {
      const hay = norm(p.title + ' ' + p.question);
      const title = norm(p.title);
      // a hit in the title counts double
      const score = words.reduce((a, w) =>
        a + (title.includes(w) ? w.length * 2 : hay.includes(w) ? w.length : 0), 0);
      return { p, score };
    })
    .filter(x => x.score > 0)
    .sort((a, b) => b.score - a.score || a.p.id.localeCompare(b.p.id))
    .slice(0, limit)
    .map(x => ({ id: x.p.id, topic: x.p.title, source: x.p.source }));
}

// ---------------------------------------------------------------- query

// Accepts /api?all?q=x as well as the standard /api?all&q=x and
// /api?source=all&q=x. A bare "all?" / "lc?" / "pdf?" prefix is split off.
//
// Browsers and Vercel percent-encode a second "?" inside a query string, so
// "?lc?q=coin" can arrive as "lc%3Fq=coin". Both spellings are handled here,
// and any key that still carries a "?" is split as a last resort.
function parseQuery(search) {
  const fixed = search.replace(/^\?/, '')
    .replace(/%3F/gi, '?')
    .split('&')
    .map(seg => seg.replace(/^(all|lc|pdf)\?/i, '$1&'))
    .join('&');

  const params = new URLSearchParams(fixed);
  for (const key of [...params.keys()]) {
    if (key.includes('?')) {
      const [head, ...rest] = key.split('?');
      const value = params.get(key);
      params.delete(key);
      if (head) params.set(head, '');
      const realKey = rest.join('?');
      if (realKey) params.set(realKey, value);
    }
  }
  return params;
}

// ---------------------------------------------------------------- minifying

// Collapse Java source onto a single line. Line comments have to go, or they
// would swallow the rest of the line; string and char literals are copied
// verbatim so a "//" or a brace inside one survives untouched. Runs of
// whitespace become one space rather than nothing, so tokens never merge.
function minify(code) {
  let out = '';
  let i = 0;
  const n = code.length;
  while (i < n) {
    const c = code[i];
    if (c === '"' || c === "'") {
      const quote = c;
      out += c;
      i++;
      while (i < n) {
        if (code[i] === '\\') {
          out += code[i] + (code[i + 1] || '');
          i += 2;
          continue;
        }
        out += code[i];
        const done = code[i] === quote;
        i++;
        if (done) break;
      }
      continue;
    }
    if (c === '/' && code[i + 1] === '/') {
      while (i < n && code[i] !== '\n') i++;
      continue;
    }
    if (c === '/' && code[i + 1] === '*') {
      i += 2;
      while (i < n && !(code[i] === '*' && code[i + 1] === '/')) i++;
      i += 2;
      continue;
    }
    if (/\s/.test(c)) {
      while (i < n && /\s/.test(code[i])) i++;
      if (out.length > 0 && !out.endsWith(' ')) out += ' ';
      continue;
    }
    out += c;
    i++;
  }
  return out.trim();
}

// ---------------------------------------------------------------- paging

const PAGE_SIZE = 3000;
const END_MARKER = '+++++++++++++++END+++++++++';

// ?p1 / ?p2 ... and the long forms ?page=2 / ?p=2
function pageOf(params) {
  for (const key of params.keys()) {
    const m = /^p(\d+)$/i.exec(key);
    if (m) return parseInt(m[1], 10);
  }
  const named = params.get('page') || params.get('p');
  if (named && /^\d+$/.test(named)) return parseInt(named, 10);
  return 0;
}

// Slice the finished body into 3000-character pages. The page that holds the
// end of the body gets the END marker appended.
function paginate(body, page) {
  const total = Math.max(1, Math.ceil(body.length / PAGE_SIZE));
  if (page > total) {
    return { text: END_MARKER, total, beyond: true };
  }
  const start = (page - 1) * PAGE_SIZE;
  const slice = body.slice(start, start + PAGE_SIZE);
  const last = page >= total;
  return { text: last ? slice + '\n' + END_MARKER : slice, total, beyond: false };
}

const scopeOf = params => {
  const named = (params.get('source') || params.get('scope') || '').toLowerCase();
  if (SETS[named]) return named;
  if (params.has('all')) return 'all';
  if (params.has('lc') || params.has('external')) return 'lc';
  return 'pdf';
};

// ---------------------------------------------------------------- handler

module.exports = (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'public, max-age=300, s-maxage=86400');
  if (req.method === 'OPTIONS') return res.status(204).end();

  const url = new URL(req.url, 'http://x');
  const params = parseQuery(url.search);
  const scope = scopeOf(params);
  const rows = SETS[scope];

  const topic = params.get('topic');
  const q = params.get('q');
  const asText = ['text', 'txt', 'raw'].includes((params.get('format') || '').toLowerCase());
  const solnOnly = params.has('soln') || params.has('solution');
  const quesOnly = params.has('ques') || params.has('question');
  const page = pageOf(params);

  // Every response funnels through here, so ?p1 ?p2 ... can page any of them.
  const finish = (body, contentType) => {
    const status = res.statusCode || 200;
    if (page > 0) {
      const { text, total, beyond } = paginate(body, page);
      res.setHeader('Content-Type', 'text/plain; charset=utf-8');
      res.setHeader('X-Page', String(page));
      res.setHeader('X-Total-Pages', String(total));
      if (beyond) {
        res.setHeader('X-Page-Beyond-End', 'true');
      }
      return res.status(status).end(text);
    }
    res.setHeader('Content-Type', contentType);
    return res.status(status).end(body);
  };

  const send = o => finish(JSON.stringify(o, null, 2), 'application/json; charset=utf-8');

  // ---- keyword search
  if (q !== null && q.trim() !== '') {
    const results = search(q, rows, 40);
    return send({ ok: true, scope, query: q, count: results.length, results });
  }

  // ---- topic list: /api, /api?topic, /api?topic=list, /api?all?topic
  if (topic === null || topic.trim() === ''
      || ['list', 'all'].includes(norm(topic))) {
    return send({
      ok: true,
      scope,
      course: '24CSE0317 - Algorithm Design & Implementation',
      count: rows.length,
      sources: { pdf: SETS.pdf.length, lc: SETS.lc.length },
      usage: {
        'lab manual only': '/api?topic=<name|number>',
        'external only': '/api?lc?topic=<name|number>',
        'both': '/api?all?topic=<name|number>'
      },
      topics: rows.map(p => ({ id: p.id, topic: p.title, source: p.source }))
    });
  }

  // ---- one answer
  const hit = find(topic, rows);
  if (!hit) {
    res.statusCode = 404;
    return send({
      ok: false,
      scope,
      error: scope === 'lc'
        ? 'Not found in the external set. Try /api?all?topic=... to search both.'
        : 'Topic not found. Use the exact topic name, or its number (001).',
      query: topic,
      suggestions: search(topic, SETS.all, 8)
    });
  }

  // ?soln -> just the code. ?ques -> just the statement.
  if (solnOnly) {
    return finish(hit.solution, 'text/plain; charset=utf-8');
  }
  if (quesOnly) {
    return finish(hit.question, 'text/plain; charset=utf-8');
  }

  if (asText) {
    return finish(
      `${hit.id}  ${hit.title}\n` + '='.repeat(60) +
      `\n\n${hit.question}\n\n` + '-'.repeat(60) +
      `\n\n${hit.solution}\n`, 'text/plain; charset=utf-8');
  }

  // Compact by default: the solution comes back on one line and nothing is
  // repeated. Add &pretty for the laid-out source plus the line arrays, or
  // use &soln, which is always fully formatted.
  const pretty = params.has('pretty') || params.has('full');

  const answer = {
    ok: true,
    scope,
    id: hit.id,
    topic: hit.title,
    source: hit.source,
    link: hit.link,
    language: hit.language,
    question: hit.question,
    solution: pretty ? hit.solution : minify(hit.solution)
  };
  if (pretty) {
    answer.question_lines = hit.question.split('\n');
    answer.solution_lines = hit.solution.split('\n');
  }
  return send(answer);
};
