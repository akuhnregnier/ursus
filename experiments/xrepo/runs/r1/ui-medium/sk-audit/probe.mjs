import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const B = 'http://localhost:3000';
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: [] }).catch(async () => chromium.launch());
const ctx = await browser.newContext(); const page = await ctx.newPage();
const errors = []; page.on('pageerror', (e) => errors.push(e.message));
const log = (...a) => console.log(...a);
const sleep = (ms) => page.waitForTimeout(ms);
const rows = () => page.locator('tbody tr td:first-child').allInnerTexts();
const u = () => page.url().replace(B, '');
const box = () => page.getByLabel('Search discussions');

await page.goto(B + '/auth/register'); await page.waitForLoadState('networkidle');
await page.getByLabel('First Name').fill('A'); await page.getByLabel('Last Name').fill('B');
await page.getByLabel('Email Address').fill('a@example.com'); await page.getByLabel('Password').fill('password1');
await page.getByLabel('Team Name').fill('T');
await page.getByRole('button', { name: 'Register' }).click();
await page.waitForURL(B + '/app');
// seed 12 discussions through the mocked API
await page.evaluate(async () => {
  for (let i = 1; i <= 12; i++) await fetch('https://api.bulletproofapp.com/discussions', { method: 'POST', credentials: 'include', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ title: 'Topic ' + String(i).padStart(2, '0'), body: 'x' }) });
});
// signed out: shared link
await ctx.clearCookies();
await page.goto(B + '/app/discussions?q=topic&sort=title&page=2');
await page.waitForURL(/auth\/login/); await sleep(2000);
log('login url', u());
await page.getByLabel('Email Address').fill('a@example.com'); await page.getByLabel('Password').fill('password1');
await page.getByRole('button', { name: 'Log in' }).click();
await page.locator('tbody tr').first().waitFor();
log('after sign-in', u(), await rows(), await box().inputValue());
// search, sort, paging
await page.getByRole('link', { name: 'Discussions' }).click(); await sleep(2000);
log('nav link', u(), JSON.stringify(await box().inputValue()), (await rows())[0]);
await box().pressSequentially('topic 0', { delay: 80 }); await sleep(2500);
log('search', u(), (await rows()).length, JSON.stringify(await box().inputValue()));
await page.getByLabel('Sort by').selectOption('oldest'); await sleep(2000);
log('sort', u(), (await rows())[0]);
await box().fill('zzz'); await sleep(2500);
log('empty', u(), await page.getByText(/No discussions match/).count());
await page.getByRole('button', { name: 'Clear search' }).click(); await sleep(2000);
log('cleared', u(), (await rows()).length);
// pin
for (const t of ['Topic 01', 'Topic 02', 'Topic 03', 'Topic 04']) {
  await page.locator('tbody tr', { hasText: t }).getByRole('button', { name: 'Pin', exact: true }).click(); await sleep(2000);
}
log('pins', (await rows()).slice(0, 5), await page.getByText('You can pin at most 3 discussions').count());
await page.reload(); await page.locator('tbody tr').first().waitFor();
log('after reload', (await rows()).slice(0, 4));
// stale list after edit, returning with Back to the same view
await page.locator('tbody tr', { hasText: 'Topic 05' }).getByRole('link', { name: 'View' }).click();
await page.getByRole('button', { name: 'Update Discussion' }).click();
await page.getByLabel('Title').fill('Renamed 05'); await page.getByRole('button', { name: 'Submit' }).click();
await sleep(2500);
await page.evaluate(() => { window.__seen = []; new MutationObserver(() => { const t = [...document.querySelectorAll('tbody tr td:first-child')].map(e => e.textContent); if (t.length) window.__seen.push([Math.round(performance.now()), t.includes('Topic 05') ? 'old' : t.includes('Renamed 05') ? 'new' : '?']); }).observe(document.body, { subtree: true, childList: true, characterData: true }); });
await page.goBack(); await sleep(3000);
const seen = await page.evaluate(() => window.__seen);
log('back url', u(), 'first', seen[0], 'first new', seen.find((x) => x[1] === 'new'));
log('errors', errors);
await browser.close();
