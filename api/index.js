// Vercel serverless function — ADI Lab Manual API
const data = require('../data.json');

const norm = s =>
  String(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

// "01 Factorial using recursion" / "Factorial using recursion 001" -> strip the number
const stripNum = s => norm(s).replace(/^\d{1,3}\s+/, '').replace(/\s+\d{1,3}$/, '');

function find(raw) {
  const q = String(raw).trim();

  // pure number: 1 / 01 / 001
  if (/^\d{1,3}$/.test(q)) {
    const id = String(parseInt(q, 10)).padStart(3, '0');
    return data.find(p => p.id === id) || null;
  }
  const n = norm(q);
  const s = stripNum(q);
  return (
    data.find(p => norm(p.title) === n) ||
    data.find(p => norm(p.title) === s) ||
    data.find(p => norm(p.id + ' ' + p.title) === n) ||
    null
  );
}

function suggest(raw, limit = 8) {
  const words = norm(raw).split(' ').filter(Boolean);
  if (!words.length) return [];
  return data
    .map(p => {
      const t = norm(p.title);
      return { p, score: words.reduce((a, w) => a + (t.includes(w) ? w.length : 0), 0) };
    })
    .filter(x => x.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, limit)
    .map(x => ({ id: x.p.id, topic: x.p.title }));
}

module.exports = (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'public, max-age=300, s-maxage=86400');
  if (req.method === 'OPTIONS') return res.status(204).end();

  const url = new URL(req.url, 'http://x');
  const topic = url.searchParams.get('topic');
  const q = url.searchParams.get('q');

  const list = () =>
    res.status(200).end(JSON.stringify({
      ok: true,
      course: '24CSE0317 - Algorithm Design & Implementation',
      count: data.length,
      usage: '/api?topic=<exact topic name>  or  /api?topic=001',
      topics: data.map(p => ({ id: p.id, topic: p.title }))
    }, null, 2));

  // keyword search
  if (q !== null) {
    const results = suggest(q, 40);
    return res.status(200).end(JSON.stringify(
      { ok: true, query: q, count: results.length, results }, null, 2));
  }

  // /api, /api?topic, /api?topic=list  -> the topic list
  if (topic === null || topic.trim() === '' || norm(topic) === 'list' || norm(topic) === 'all') {
    return list();
  }

  const hit = find(topic);
  if (!hit) {
    return res.status(404).end(JSON.stringify({
      ok: false,
      error: 'Topic not found. Use the exact topic name, or its number (001).',
      query: topic,
      suggestions: suggest(topic)
    }, null, 2));
  }

  return res.status(200).end(JSON.stringify({
    ok: true,
    id: hit.id,
    topic: hit.title,
    question: hit.question,
    solution: hit.solution,
    language: hit.language
  }, null, 2));
};
