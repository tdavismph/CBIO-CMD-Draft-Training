import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const p = await b.newPage();
await p.goto('http://localhost:8765/tools/budget-calculator/index.html');
await p.waitForTimeout(600);
await p.click('#typeCMD'); await p.waitForTimeout(400);
const keys = await p.evaluate(() => Object.keys(V).filter(k => k.startsWith('c_')).map(k => k + '=' + V[k]).join(' '));
console.log(keys);
const run = async (name, sets) => { const r = await p.evaluate((sets) => {
  const keep = Object.assign({}, V);
  for (const [k, v] of Object.entries(sets || {})) V[k] = v;
  const m = modelCMD(), a = aggregate(m);
  const cat = {}; m.lines.forEach(l => { cat[l.cat] = Math.round((cat[l.cat] || 0) + l.total); });
  const once = m.lines.filter(l => l.oneTime).reduce((s, l) => s + l.total, 0);
  const out = { shape: m.shape, cat, cash: Math.round(a.cash), pre: Math.round(a.cashPre), once: Math.round(once), perAdult: Math.round(a.cash / m.directBen * 10) / 10, perPerson: Math.round(a.cash / m.pop * 100) / 100, yr: a.yearRows.map(y => Math.round(y.total)) };
  Object.assign(V, keep); return out; }, sets); console.log(name, JSON.stringify(r)); return r; };
await run('default', {});
await run('S1', { c_pop: 5400, c_hhPerLM: 25, c_volPerMonitor: 1 });
const G = { c_pop: 4550, c_hhPerLM: 26, c_volPerMonitor: 1, c_months: 18, c_diabetesLab: 1, c_gluTestShare: 95 };
const g = await run('Ghana-like', G);
for (const [n, s] of Object.entries({ hh40: { c_hhPerLM: 40 }, share4: { c_volPerMonitor: 4 }, noVisit: { c_kenyaTrain: 0 }, pop85: { c_pop: 3850 }, noKPC: { c_kpc: 0 }, m12: { c_months: 12, c_stipendMonths: 7, c_choMonths: 7 }, noGlu: { c_diabetesLab: 0 }, cg10: { c_lmPerLMT: 10 }, m30: { c_months: 30, c_stipendMonths: 25, c_choMonths: 25 } })) {
  const r = await run(n, Object.assign({}, G, s)); console.log('   change %', Math.round((r.cash / g.cash - 1) * 1000) / 10);
}
await b.close();
