// Downloads the Cardiometabolic workbook from the course copy of the Budget Calculator at its defaults.
import { chromium } from 'playwright';
const out = process.argv[2] || '/tmp/cmd-budget.xlsx';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage();
await p.goto('http://localhost:8765/tools/budget-calculator/index.html'); await p.waitForTimeout(600);
await p.click('#typeCMD'); await p.waitForTimeout(400);
const [d] = await Promise.all([p.waitForEvent('download'), p.click('#xlsxBtn')]);
await d.saveAs(out); console.log('saved', out, d.suggestedFilename());
await b.close();
