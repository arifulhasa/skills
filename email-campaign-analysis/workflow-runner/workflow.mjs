#!/usr/bin/env node
/**
 * Rank First Lab — Email Campaign Automation Workflow Runner (reference implementation)
 *
 * A self-contained, zero-dependency Node.js implementation of
 * `../email-campaign-automation-workflow.md` — the production blueprint.
 *
 * SAFETY: This runner is a *simulation / reference implementation*. It NEVER sends real
 * email. "Sends" are recorded to the state store and printed to the console. Live
 * automation still requires the spec's execution-authority checklist (ESP credentials,
 * consent-verified list, ≥72h clean seed pilot, owner sign-off).
 *
 * Usage:
 *   node workflow.mjs demo        # full simulated pipeline end-to-end (capture→send→listen→freeze→scorecard)
 *   node workflow.mjs serve       # HTTP API on 0.0.0.0:8787 (PORT env to override)
 *   node workflow.mjs scorecard   # print scorecard from persisted state
 *   node workflow.mjs reset       # wipe state
 *
 * State lives in $WORKFLOW_DATA_DIR (default: /tmp/rfl-workflow-demo/state.json).
 */
import http from 'node:http';
import { randomBytes, createHash, timingSafeEqual } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync, existsSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const DATA_DIR = process.env.WORKFLOW_DATA_DIR || '/tmp/rfl-workflow-demo';
const STATE_FILE = join(DATA_DIR, 'state.json');

/* ---------------- state store ---------------- */
const blank = () => ({
  subscribers: [],      // {email, source, consentTs, confirmedAt, doiTokenHash, status, lifecycle}
  suppressions: [],     // {email, reason, source, ts, id}
  consentLog: [],       // immutable {email, event, ts, meta}
  campaigns: [],        // recorded "sends" (simulated)
  metrics: { sent: 0, delivered: 0, hardBounce: 0, softBounce: 0, complained: 0, unsub: 0, opens: 0, clicks: 0 },
  snsSeen: [],          // SNS MessageId idempotency store
  frozen: false,
  freezeReason: null,
  freezes: [],          // audit trail of freeze events
  journeySteps: [],     // {subscriber, journey, step, scheduledFor, executedAt, status}
});
const load = () => (existsSync(STATE_FILE) ? JSON.parse(readFileSync(STATE_FILE, 'utf8')) : blank());
const save = (s) => { mkdirSync(DATA_DIR, { recursive: true }); writeFileSync(STATE_FILE, JSON.stringify(s, null, 2)); };

const now = () => new Date().toISOString();
const logEvent = (s, email, event, meta = {}) => s.consentLog.push({ email, event, ts: now(), meta });

/* ---------------- thresholds (spec §5) ---------------- */
const T = { hardBounceWarn: 0.015, hardBounceFreeze: 0.02, complaintWarn: 0.0008, complaintFreeze: 0.003, unsubWarn: 0.004, unsubFreeze: 0.008, deliveredFloor: 0.98, deliveredFreeze: 0.97 };

function evaluateFreeze(s) {
  const base = Math.max(s.metrics.sent, 1);
  const bounceRate = s.metrics.hardBounce / base;
  const complaintRate = s.metrics.complained / base;
  const unsubRate = s.metrics.unsub / base;
  const deliveredRate = s.metrics.sent === 0 ? 1 : s.metrics.delivered / base;
  if (complaintRate > T.complaintFreeze && !s.frozen) freeze(s, `complaint rate ${(complaintRate * 100).toFixed(2)}% > 0.3%`);
  else if (bounceRate > T.hardBounceFreeze && !s.frozen) freeze(s, `hard bounce rate ${(bounceRate * 100).toFixed(2)}% > 2%`);
  else if (deliveredRate < T.deliveredFreeze && s.metrics.sent >= 50 && !s.frozen) freeze(s, `delivered ${(deliveredRate * 100).toFixed(1)}% < 97%`);
  else if (unsubRate > T.unsubFreeze && !s.frozen) freeze(s, `unsubscribe rate ${(unsubRate * 100).toFixed(2)}% > 0.8%`);
  return { bounceRate, complaintRate, unsubRate, deliveredRate };
}
function freeze(s, reason) {
  s.frozen = true; s.freezeReason = reason;
  s.freezes.push({ ts: now(), reason, metrics: { ...s.metrics } });
  logEvent(s, '*', 'AUTO_FREEZE', { reason });
}

/* ---------------- core operations ---------------- */
function isSuppressed(s, email) { return s.suppressions.some(x => x.email.toLowerCase() === email.toLowerCase()); }
function canSendMarketing(s, email) {
  const sub = s.subscribers.find(x => x.email.toLowerCase() === email.toLowerCase());
  if (!sub) return { ok: false, why: 'not a subscriber' };
  if (!sub.confirmedAt) return { ok: false, why: 'DOI not confirmed' };           // spec §3
  if (isSuppressed(s, email)) return { ok: false, why: 'suppressed' };              // spec invariants: checked at SEND time
  if (s.frozen) return { ok: false, why: `pipeline FROZEN: ${s.freezeReason}` };
  return { ok: true, sub };
}

function subscribe(s, { email, source, consent = true }) {
  email = String(email || '').trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) throw new Error('invalid email');
  if (!consent) throw new Error('consent required — no consent, no capture (CAN-SPAM/GDPR)');
  if (isSuppressed(s, email)) { logEvent(s, email, 'subscribe_blocked_suppressed', { source }); return { ok: false, why: 'suppressed' }; }
  const token = randomBytes(24).toString('hex');
  const doiTokenHash = createHash('sha256').update(token).digest('hex');
  const existing = s.subscribers.find(x => x.email === email);
  if (existing) { existing.doiTokenHash = doiTokenHash; existing.confirmedAt = null; logEvent(s, email, 'doi_reissued', { source }); }
  else s.subscribers.push({ email, source, consentTs: now(), confirmedAt: null, doiTokenHash, status: 'pending_doi', lifecycle: 'lead' });
  logEvent(s, email, 'consent_granted', { source });
  return { ok: true, doiToken: token, message: 'DOI email queued (simulated). Confirm with /v1/confirm?token=…' };
}

function confirmDoi(s, token) {
  const hash = createHash('sha256').update(String(token || '')).digest('hex');
  for (const sub of s.subscribers) {
    const a = Buffer.from(sub.doiTokenHash || '', 'hex'), b = Buffer.from(hash, 'hex');
    if (a.length === b.length && timingSafeEqual(a, b)) {
      if (sub.confirmedAt) return { ok: true, message: 'already confirmed', email: sub.email };
      sub.confirmedAt = now(); sub.status = 'confirmed'; sub.lifecycle = 'subscriber';
      logEvent(s, sub.email, 'doi_confirmed');
      enrollJourney(s, sub, 'J1');   // J1 trigger = DOI confirmed
      return { ok: true, email: sub.email, message: 'confirmed — enrolled in J1 Welcome' };
    }
  }
  throw new Error('bad or expired DOI token');
}

const J1 = [
  { step: 'W1_day0_magnet', delayDays: 0 },
  { step: 'W2_day1_quick_win', delayDays: 1 },
  { step: 'W3_day3_story', delayDays: 3 },
  { step: 'W4_day7_product_bridge', delayDays: 7 },
  { step: 'W5_day14_preference', delayDays: 14 },
];
function enrollJourney(s, sub, journey) {
  if (journey !== 'J1') return;
  for (const st of J1) {
    s.journeySteps.push({ subscriber: sub.email, journey, step: st.step, dueInDays: st.delayDays, status: 'scheduled', executedAt: null });
  }
  logEvent(s, sub.email, 'journey_enrolled', { journey, steps: J1.length });
}

function runJourneys(s, { advanceDays = 30 } = {}) {
  const executed = [];
  for (const st of s.journeySteps.filter(x => x.status === 'scheduled')) {
    if (st.dueInDays > advanceDays) continue;
    const gate = canSendMarketing(s, st.subscriber);
    if (!gate.ok) { st.status = `skipped:${gate.why}`; logEvent(s, st.subscriber, 'journey_step_skipped', { step: st.step, why: gate.why }); continue; }
    st.status = 'sent'; st.executedAt = now();
    s.campaigns.push({ at: now(), kind: 'marketing', journey: st.journey, step: st.step, to: st.subscriber, simulated: true });
    s.metrics.sent += 1; s.metrics.delivered += 1;
    executed.push(`${st.subscriber} → ${st.step} [sent, simulated]`);
  }
  evaluateFreeze(s);
  return executed;
}

function handleSesSns(s, payload) {
  const msgId = payload?.MessageId || payload?.messageId;
  if (msgId && s.snsSeen.includes(msgId)) return { ok: true, deduped: true };              // idempotency (spec §2)
  let inner;
  try { inner = JSON.parse(payload?.Message || '{}'); } catch { inner = payload || {}; }
  const type = payload?.Type ? (inner.notificationType || payload.Type) : (payload.notificationType || 'Unknown');
  const recipients = [];
  if (inner?.bounce?.bouncedRecipients) for (const r of inner.bounce.bouncedRecipients) recipients.push({ email: r.emailAddress, reason: 'bounce', sub: inner.bounce.bounceType });
  if (inner?.complaint?.complainedRecipients) for (const r of inner.complaint.complainedRecipients) recipients.push({ email: r.emailAddress, reason: 'complaint' });
  if (payload.email && payload.reason) recipients.push({ email: payload.email, reason: payload.reason });   // convenience shape
  for (const r of recipients) {
    const email = String(r.email).toLowerCase();
    if (!isSuppressed(s, email)) s.suppressions.push({ id: randomBytes(8).toString('hex'), email, reason: r.reason, source: 'ses-sns', ts: now(), detail: r.sub || null });
    if (r.reason === 'bounce') s.metrics.hardBounce += 1;
    if (r.reason === 'complaint') s.metrics.complained += 1;
    logEvent(s, email, `suppression_${r.reason}`, { via: 'ses-sns' });
  }
  if (msgId) s.snsSeen.push(msgId);
  const rates = evaluateFreeze(s);
  return { ok: true, type, suppressed: recipients.length, frozen: s.frozen, rates };
}

function scorecard(s) {
  const base = Math.max(s.metrics.sent, 1);
  const pct = (n, d = base) => `${((n / d) * 100).toFixed(2)}%`;
  return {
    window: 'all-time (simulated)',
    frozen: s.frozen, freezeReason: s.freezeReason,
    subscribers: { total: s.subscribers.length, confirmed: s.subscribers.filter(x => x.confirmedAt).length, suppressed: s.suppressions.length },
    delivered: pct(s.metrics.delivered),
    hardBounceRate: pct(s.metrics.hardBounce),
    complaintRate: pct(s.metrics.complained),
    unsubRate: pct(s.metrics.unsub),
    opens: s.metrics.opens, clicks: s.metrics.clicks,
    ctr: s.metrics.delivered ? pct(s.metrics.clicks, s.metrics.delivered) : 'n/a',
    thresholds: { hardBounceFreeze: '>2%', complaintFreeze: '>0.3%', unsubFreeze: '>0.8%', deliveredFloor: '≥97% (freeze below)' },
  };
}

/* ---------------- HTTP API (spec §2 endpoints) ---------------- */
/* ---------------- auth (added 2026-12-06) ----------------
 * Every route except /health requires a bearer token. The token comes from
 * WORKFLOW_API_TOKEN; if unset, a random one is generated at boot and printed
 * once. There is no default password and no unauthenticated write path.
 */
const API_TOKEN = process.env.WORKFLOW_API_TOKEN || randomBytes(24).toString('hex');

function timingSafeEq(a, b) {
  const ab = Buffer.from(String(a)), bb = Buffer.from(String(b));
  if (ab.length !== bb.length) return false;
  return timingSafeEqual(ab, bb);
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
  const json = (code, obj) => { res.writeHead(code, { 'content-type': 'application/json' }); res.end(JSON.stringify(obj, null, 2)); };

  // /health stays open so a supervisor can liveness-check without a secret.
  if (url.pathname !== '/health') {
    const hdr = req.headers.authorization || '';
    const provided = hdr.startsWith('Bearer ') ? hdr.slice(7) : (req.headers['x-api-key'] || '');
    if (!provided || !timingSafeEq(provided, API_TOKEN)) {
      res.writeHead(401, { 'content-type': 'application/json', 'www-authenticate': 'Bearer' });
      return res.end(JSON.stringify({ error: 'unauthorized', hint: 'send Authorization: Bearer <WORKFLOW_API_TOKEN>' }, null, 2));
    }
  }

  const body = await new Promise(resolve => { let b = ''; req.on('data', c => (b += c)); req.on('end', () => { try { resolve(b ? JSON.parse(b) : {}); } catch { resolve(null); } }); });
  if (body === null) return json(400, { error: 'invalid JSON' });
  const s = load();
  try {
    if (req.method === 'GET' && url.pathname === '/health') return json(200, { ok: true, frozen: s.frozen });
    if (req.method === 'POST' && url.pathname === '/v1/subscribers') { const r = subscribe(s, body); save(s); return json(r.ok ? 201 : 200, r); }
    if (req.method === 'GET' && url.pathname === '/v1/confirm') { const r = confirmDoi(s, url.searchParams.get('token')); save(s); return json(200, r); }
    if (req.method === 'POST' && url.pathname === '/webhooks/ses-sns') { const r = handleSesSns(s, body); save(s); return json(200, r); }
    if (req.method === 'POST' && url.pathname === '/v1/journeys/run') { const executed = runJourneys(s, body); save(s); return json(200, { executed, frozen: s.frozen }); }
    if (req.method === 'POST' && url.pathname === '/v1/suppress') { if (!body.email) return json(400, { error: 'email required' }); s.suppressions.push({ id: randomBytes(8).toString('hex'), email: String(body.email).toLowerCase(), reason: body.reason || 'manual', source: body.source || 'operator', ts: now() }); logEvent(s, String(body.email).toLowerCase(), 'suppression_manual'); save(s); return json(201, { ok: true }); }
    if (req.method === 'GET' && url.pathname === '/v1/scorecard') return json(200, scorecard(s));
    if (req.method === 'GET' && url.pathname === '/v1/suppressions') return json(200, s.suppressions);
    return json(404, { error: 'not found', routes: ['POST /v1/subscribers', 'GET /v1/confirm?token=', 'POST /v1/journeys/run', 'POST /webhooks/ses-sns', 'POST /v1/suppress', 'GET /v1/scorecard', 'GET /v1/suppressions', 'GET /health'] });
  } catch (e) { return json(400, { error: e.message }); }
});

/* ---------------- CLI ---------------- */
const cmd = process.argv[2] || 'demo';
if (cmd === 'reset') { rmSync(STATE_FILE, { force: true }); console.log('state wiped:', STATE_FILE); process.exit(0); }
if (cmd === 'scorecard') { console.log(JSON.stringify(scorecard(load()), null, 2)); process.exit(0); }
if (cmd === 'serve') {
  const port = Number(process.env.PORT || 8787);
  // Bind to loopback by default. Binding to a public interface is opt-in and
  // should only ever happen behind a reverse proxy that terminates TLS + auth.
  const host = process.env.WORKFLOW_BIND || '127.0.0.1';
  if (host !== '127.0.0.1' && host !== 'localhost') {
    console.warn(`\n!! WARNING: binding to ${host} exposes this API to the network.`);
    console.warn('!! There is no TLS here. Put it behind a reverse proxy, or use 127.0.0.1.\n');
  }
  server.listen(port, host, () => {
    console.log(`workflow API listening on http://${host}:${port} (simulated sends only)`);
    console.log(`auth: Authorization: Bearer ${API_TOKEN}`);
    console.log('token is regenerated each boot unless WORKFLOW_API_TOKEN is set.');
  });
} else if (cmd === 'demo') {
  rmSync(STATE_FILE, { force: true });
  const s = blank();
  console.log('=== STEP 1 · CAPTURE — 3 US subscribers via form (consent granted) ===');
  const subs = ['maria@dallasplumbing.example', 'ken@austindental.example', 'priya@houstonhomes.example'].map(email =>
    subscribe(s, { email, source: 'rankfirstlab.com/lead-form' }));
  const doi = subs.map(x => x.doiToken);
  console.log('DOI tokens issued (simulated mail):', doi.map(t => t.slice(0, 8) + '…').join(', '));

  console.log('\n=== STEP 2 · DOI CONFIRM — 2 of 3 confirm (1 stays unconfirmed) ===');
  console.log(confirmDoi(s, doi[0]));
  console.log(confirmDoi(s, doi[1]));
  console.log('\n=== STEP 3 · DECIDE + SEND — J1 journey run, 30-day horizon (suppression checked at send time) ===');
  const executed = runJourneys(s, { advanceDays: 30 });
  console.log(executed.join('\n'));

  console.log('\n=== STEP 4 · LISTEN — SES SNS: 1 hard bounce + 2 complaints (MessageIds unique) ===');
  const sns = (id, msg) => handleSesSns(s, { Type: 'Notification', MessageId: id, Message: JSON.stringify(msg) });
  console.log(sns('sns-001', { notificationType: 'Bounce', bounce: { bounceType: 'Permanent', bouncedRecipients: [{ emailAddress: 'maria@dallasplumbing.example' }] } }));
  console.log(sns('sns-002', { notificationType: 'Complaint', complaint: { complainedRecipients: [{ emailAddress: 'ken@austindental.example' }] } }));
  console.log(sns('sns-002', { notificationType: 'Complaint', complaint: { complainedRecipients: [{ emailAddress: 'ken@austindental.example' }] } })); // duplicate redelivery → deduped
  console.log(sns('sns-003', { notificationType: 'Complaint', complaint: { complainedRecipients: [{ emailAddress: 'priya@houstonhomes.example' }] } }));

  console.log('\n=== STEP 5 · IMPROVE — scorecard after listen events ===');
  console.log(JSON.stringify(scorecard(s), null, 2));
  console.log('\n=== STEP 6 · AUTO-FREEZE check — try sending to remaining subscribers ===');
  const before = s.campaigns.length;
  const after = runJourneys(s, { advanceDays: 30 });
  console.log(s.frozen ? `FROZEN ✔ non-transactional sends halted — ${before} sends before, ${after.length} after (reason: ${s.freezeReason})` : 'not frozen');
  console.log('\n=== UNCONFIRMED + SUPPRESSED recipients were never mailed — verify suppression at send time ===');
  console.log('suppressed:', s.suppressions.map(x => `${x.email} (${x.reason})`).join(', ') || 'none');
  save(s);
  console.log('\nstate persisted →', STATE_FILE);
} else {
  console.error(`unknown command: ${cmd}`); process.exit(1);
}
