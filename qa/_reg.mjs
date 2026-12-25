import { chromium } from 'playwright';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const p = await b.newPage({ viewport: { width: 800, height: 1100 } });
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto('http://localhost:8766/index.html'); await p.waitForTimeout(1200);
console.log('buttons:', (await p.$$eval('button', x => x.map(e => e.textContent.trim().slice(0, 40)))).slice(0, 8).join(' | '));
const step = process.argv[2] || 'probe';
if (step !== 'probe') {
  await p.click('text=' + process.argv[3]); await p.waitForTimeout(900);
  const opts = await p.$$eval('#role option', x => x.map(e => e.value + '=' + e.textContent.trim()));
  console.log('roles:', opts.slice(0, 12).join(' | '));
  const adm = opts.find(o => /Administrator/i.test(o)); await p.selectOption('#role', adm.split('=')[0]); await p.waitForTimeout(700);
  console.log('tabs:', (await p.$$eval('#nav button, #nav a', x => x.map(e => e.textContent.trim()))).join(' | '));
  await p.click('#nav >> text=Settings'); await p.waitForTimeout(700);
  const sel = 'details.inf:has(summary[aria-label="About: Modelled events averted"])';
  await p.locator(sel).scrollIntoViewIfNeeded(); await p.click(sel + ' summary'); await p.waitForTimeout(300);
  console.log('BOX:', await p.locator(sel + ' .infbox').innerText());
  await p.locator(sel).screenshot({ path: '/home/claude/work/regtest/info.png' });
  const card = p.locator('.card:has(' + sel + ')'); await card.screenshot({ path: '/home/claude/work/regtest/card.png' });
  await p.setViewportSize({ width: 380, height: 800 }); await p.waitForTimeout(300); await card.screenshot({ path: '/home/claude/work/regtest/card-phone.png' });
  console.log('data card:', (await p.locator('text=/Build 0\\.\\d+, example mode/').first().innerText()).slice(0, 60));
  await p.setViewportSize({ width: 800, height: 1100 });
  await p.click('#nav >> text=Reports'); await p.waitForTimeout(900);
  const sec = await p.locator('.card:has-text("Modelled major cardiovascular events averted")').first().innerText();
  console.log('REPORT:', sec.replace(/\s+/g, ' ').slice(0, 700));
}
console.log('page errors:', errs.length, errs.slice(0, 3).join(' ; '));
await b.close();
