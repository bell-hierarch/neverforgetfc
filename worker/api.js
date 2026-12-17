// The game API. Answers stay in D1; the browser only ever gets question texts and the result of a guess.
// Design: shared/build-spec.md. Scoring tiers: _config/game-design.md.

// Weight of the cold-start guess, in pretend players: with few real picks the share leans on the
// prior, and real counts take over as the day fills up. PROPOSED until the Gemini spec is ingested.
const PRIOR_WEIGHT = 20;

// Same matching rules as the mock-up: accents and punctuation ignored, small typos forgiven.
export const norm = (s) => s.toLowerCase().replace(/ø/g, 'o').replace(/ð/g, 'd').normalize('NFD')
  .replace(/[\u0300-\u036f]/g, '').replace(/[^a-z ]/g, '').replace(/\s+/g, ' ').trim();

function lev(a, b) {
  if (Math.abs(a.length - b.length) > 2) return 9;
  let p = [...Array(b.length + 1).keys()];
  for (let i = 1; i <= a.length; i++) {
    const c = [i];
    for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    p = c;
  }
  return p[b.length];
}
const near = (a, b) => a === b || lev(a, b) <= (b.length >= 8 ? 2 : b.length >= 5 ? 1 : 0);

export function pointsFor(share, cliche) {
  const pct = share * 100;
  if (pct >= 20) return 10;
  if (cliche || pct >= 12) return 15;
  if (pct >= 5) return 30;
  if (pct >= 1.5) return 60;
  if (pct >= 0.5) return 85;
  return 100;
}

// Today's puzzle is the latest scheduled day on or before today's UK date.
async function puzzleDay(env) {
  const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/London' }).format(new Date());
  const row = await env.DB.prepare('SELECT MAX(day) AS day FROM rounds WHERE day <= ?').bind(today).first();
  return row?.day ?? null;
}

const json = (body, status = 200) => Response.json(body, { status, headers: { 'cache-control': 'no-store' } });

async function getDay(env) {
  const day = await puzzleDay(env);
  if (!day) return json({ error: 'no puzzle yet' }, 404);
  const { results } = await env.DB.prepare('SELECT shirt, position, question FROM rounds WHERE day = ? ORDER BY shirt').bind(day).all();
  return json({ day, rounds: results });
}

async function postAnswer(request, env) {
  const body = await request.json().catch(() => null);
  const shirt = Number(body?.shirt);
  const text = norm(String(body?.text ?? '').slice(0, 60));
  const used = Array.isArray(body?.used) ? body.used.slice(0, 11).map(Number) : [];
  if (typeof body?.day !== 'string' || !Number.isInteger(shirt) || shirt < 1 || shirt > 11 || !text) return json({ error: 'bad request' }, 400);
  if (body.day !== (await puzzleDay(env))) return json({ error: 'that day is over' }, 409);

  const { results: rows } = await env.DB.prepare(
    `SELECT a.player_id AS id, p.name, p.fame, a.prior, a.cliche, k.key
     FROM round_answers a JOIN players p ON p.id = a.player_id JOIN player_names k ON k.player_id = a.player_id
     WHERE a.day = ? AND a.shirt = ?`).bind(body.day, shirt).all();

  // A full name or alias first; otherwise a bare surname goes to the best-known match.
  let hit = rows.find((r) => r.key === text) ?? rows.find((r) => near(text, r.key));
  if (!hit) {
    hit = rows.filter((r) => {
      const w = r.key.split(' ');
      return w.length > 1 && (near(text, w.slice(1).join(' ')) || near(text, w[w.length - 1]));
    }).sort((a, b) => b.fame - a.fame)[0];
  }
  if (!hit) {
    const known = await env.DB.prepare('SELECT 1 FROM player_names WHERE key = ? LIMIT 1').bind(text).first();
    return json({ result: known ? 'wrong-question' : 'miss' });
  }
  if (used.includes(hit.id)) return json({ result: 'used' });

  // Share before this pick is counted, blended with the cold-start prior.
  const counts = await env.DB.prepare(
    'SELECT COALESCE(SUM(n), 0) AS total, COALESCE(SUM(CASE WHEN player_id = ? THEN n END), 0) AS mine FROM picks WHERE day = ? AND shirt = ?')
    .bind(hit.id, body.day, shirt).first();
  const share = (counts.mine + PRIOR_WEIGHT * hit.prior) / (counts.total + PRIOR_WEIGHT);
  const points = pointsFor(share, hit.cliche);

  await env.DB.prepare(
    'INSERT INTO picks (day, shirt, player_id, n) VALUES (?, ?, ?, 1) ON CONFLICT (day, shirt, player_id) DO UPDATE SET n = n + 1')
    .bind(body.day, shirt, hit.id).run();

  return json({ result: 'hit', player: { id: hit.id, name: hit.name }, share: Math.round(share * 1000) / 10, points });
}

export async function handleApi(request, env) {
  const { pathname } = new URL(request.url);
  if (pathname === '/api/day' && request.method === 'GET') return getDay(env);
  if (pathname === '/api/answer' && request.method === 'POST') return postAnswer(request, env);
  return json({ error: 'not found' }, 404);
}
