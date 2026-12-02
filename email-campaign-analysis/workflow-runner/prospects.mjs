#!/usr/bin/env node
/**
 * Rank First Lab — Prospect Analysis & Verification Queue
 *
 * Reads a CSV of prospects, runs the verification protocol (Step 2 of the
 * 100→10 runbook) and the leak-based prioritization model, then prints:
 *   1. per-prospect verification verdicts (email syntax, MX, format, stage)
 *   2. a priority queue (leak $ × audit grade × Map Pack invisibility)
 *   3. funnel forecast vs the 10-client-onboard goal (playbook benchmarks)
 *
 * NEVER fabricates prospects. Input CSV only — rows are verified, not invented.
 *
 * Usage: node prospects.mjs [prospects.csv]
 */
import { readFileSync } from 'node:fs';
import { resolveMx } from 'node:dns/promises';

const file = process.argv[2] || new URL('./prospects.csv', import.meta.url).pathname;
const raw = readFileSync(file, 'utf8').trim();
const [head, ...lines] = raw.split('\n');
const cols = head.split(',').map(s => s.trim());
const rows = lines.map(l => {
  // simple CSV: quoted fields may contain commas
  const out = []; let cur = '', q = false;
  for (const ch of l) { if (ch === '"') { q = !q; continue; } if (ch === ',' && !q) { out.push(cur); cur = ''; continue; } cur += ch; }
  out.push(cur); return Object.fromEntries(cols.map((c, i) => [c, (out[i] || '').trim()]));
});

const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/;
const GRADE_W = { A: 0, B: 1, C: 2, D: 3, F: 4 };           // worse grade = bigger leak = better target
const MAP_W = { No: 2, Partial: 1, Yes: 0 };
const SAMPLE = /sample/i;

async function verify(r) {
  const emailOk = EMAIL_RE.test(r.email || '');
  const domain = (r.website || (r.email || '').split('@')[1] || '').replace(/^https?:\/\//, '').replace(/\/.*$/, '');
  let mx = null, mxState = 'not-checked';
  try { mx = await Promise.race([resolveMx(domain), new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), 4000))]); mxState = mx.length ? `ok (${mx.length} MX, pref ${Math.min(...mx.map(m => m.preference))})` : 'none'; }
  catch (e) { mxState = `unresolvable (${e.code || e.message})`; }
  const isSample = SAMPLE.test(r.company) || SAMPLE.test(r.email);
  const leak = Number(String(r.est_leak_mo || '0').replace(/[^0-9.]/g, '')) || 0;
  const score = (leak / 1000) * (1 + (GRADE_W[r.audit_grade] ?? 2)) + (MAP_W[r.map_pack] ?? 1) * 5;
  return { ...r, leak, emailOk, domain, mxState, isSample, score,
    verdict: !emailOk ? 'REJECT (bad email syntax)'
      : isSample ? 'SAMPLE — replace with real prospect'
      : mxState.startsWith('ok') ? 'VERIFIED (syntax+MX)'
      : 'HOLD — verify phone/domain manually',
  };
}

const checked = [];
for (const r of rows) checked.push(await verify(r));
checked.sort((a, b) => b.score - a.score);

console.log('=== 1) VERIFICATION VERDICTS ===');
for (const c of checked) console.log(`${c.verdict.padEnd(34)} | ${c.company} | ${c.email} | MX: ${c.mxState}`);
const verified = checked.filter(c => c.verdict.startsWith('VERIFIED')).length;
const sample = checked.filter(c => c.isSample).length;
console.log(`\nverified=${verified}  on-hold/rejected=${rows.length - verified - sample}  samples=${sample}  (of ${rows.length} rows)`);

console.log('\n=== 2) PRIORITY QUEUE (leak $ × worse grade × Map-Pack invisibility) ===');
checked.forEach((c, i) => console.log(`#${i + 1}  score=${c.score.toFixed(1).padStart(6)}  leak=$${c.leak.toLocaleString()}/mo  grade=${c.audit_grade}  mappack=${c.map_pack}  stage=${c.stage}  → ${c.company}`));

console.log('\n=== 3) FUNNEL FORECAST → 10 CLIENT ONBOARDS (playbook benchmarks) ===');
const N = 100, auditRate = 0.6, callRateOfAudit = 0.4, pilotOfCall = 0.35, retainerOfPilot = 0.6;
const audits = Math.round(N * auditRate), calls = Math.round(audits * callRateOfAudit), pilots = Math.round(calls * pilotOfCall), retainers = Math.round(pilots * retainerOfPilot);
console.log(`100 verified → ${audits} audits (60%) → ${calls} calls (40% audit→call) → ${pilots} pilots (35% call→pilot, beats ≥25% floor) → ${retainers} retainers (60%)`);
console.log('Gap to 10: supplement pilot→retainer motion with website builds ($9k) + referral loop ($250 credit/retainer) + inbound from 2 case studies.');
console.log('Mix to reach 10 onboarded: 6 retainers + 3 pilots-converting-next-month + 1 Website build ≈ 10 "clients onboarded" (see runbook §5 scenarios).');
console.log('Red lines (spec §5): complaint >0.3% freeze · bounce >2% clean · complaints/bounces invalidate "verified" status.');
