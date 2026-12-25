// Budget Calculator, Cardiometabolic tab: the figures quoted in Module 5 and in unit test 2.
// Run: qa/serve.sh node qa/_bc.mjs      (the Ghana example is the calculator's defaults)
import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const p = await b.newPage();
await p.goto('http://localhost:8765/tools/budget-calculator/index.html');
await p.waitForTimeout(600);
await p.click('#typeCMD'); await p.waitForTimeout(400);
console.log('updated:', await p.locator('.updated').first().innerText());
const keys = await p.evaluate(() => Object.keys(V).filter(k => k.startsWith('c_')).map(k => k + '=' + V[k]).join(' '));
console.log(keys);
const run = async (name, sets) => { const r = await p.evaluate((sets) => {
  const keep = Object.assign({}, V);
  for (const [k, v] of Object.entries(sets || {})) V[k] = v;
  const m = modelCMD(), a = aggregate(m);
  const cat = {}; m.lines.forEach(l => { cat[l.cat] = (cat[l.cat] || 0) + l.total; });
  const share = {}; Object.keys(cat).forEach(k => { share[k] = Math.round(cat[k] / a.cashPre * 1000) / 10; });
  const once = m.lines.filter(l => l.oneTime && !l.atEnd).reduce((s, l) => s + l.total, 0);
  const out = { shape: m.shape, share, cash: a.cash, pre: a.cashPre, oncePct: Math.round(once / a.cashPre * 1000) / 10,
    year1Pct: Math.round(a.yearRows[0].total / a.cash * 1000) / 10, years: a.yearRows.length };
  Object.assign(V, keep); return out; }, sets); return r; };
const g = await run('default', {});
console.log('GHANA (defaults) shape', JSON.stringify(g.shape));
console.log('shares before the reserve', JSON.stringify(g.share));
console.log('spent once %', g.oncePct, ' cash in first year %', g.year1Pct);
const pct = r => Math.round((r.cash / g.cash - 1) * 1000) / 10;
const s1 = await run('S1', { c_pop: 5400, c_hhPerLM: 25 });
console.log('S1 shape', JSON.stringify(s1.shape), ' total change %', pct(s1));
const sc = { hh40: { c_hhPerLM: 40 }, m12: { c_months: 12, c_lnMonths: 6, c_stipendMonths: 9, c_choMonths: 9 }, area85: { c_pop: 4550 * 0.85 },
  noVisit: { c_kenyaTrain: 0 }, noGlu: { c_diabetesLab: 0 }, cg10: { c_lmPerLMT: 10 }, share4: { c_volPerMonitor: 4 }, noKPC: { c_kpc: 0 },
  m30: { c_months: 30, c_lnMonths: 24, c_stipendMonths: 27, c_choMonths: 27 }, cg10area90: { c_lmPerLMT: 10, c_pop: 4550 * 0.9 } };
for (const a of (process.argv.slice(2))) { const [n, v] = a.split('='); sc[n] = JSON.parse(v); }
for (const [n, s] of Object.entries(sc)) { const r = await run(n, s); console.log(n.padEnd(11), 'change %', String(pct(r)).padStart(6), ' LN', r.shape['Leader Neighbors'], 'LNT', r.shape['Leader Neighbor Trainers / Care Groups'], 'tablets', (r.shape['Tablets'] || '').split(' ')[0], 'monitors', r.shape['BP monitors'], 'once%', r.oncePct, 'y1%', r.year1Pct); }
await b.close();
