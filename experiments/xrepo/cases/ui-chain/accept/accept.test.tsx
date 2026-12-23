// Names: s<step> ... what the request of that step says; s<step>x<rule> ... a rule of an earlier step (0: the base) at a place that the later step added.
import { drop } from '@mswjs/data';

import { App } from '@/app';
import { env } from '@/config/env';
import { db } from '@/testing/mocks/db';
import { createUser, cleanup, loginAsUser, render, screen, userEvent, waitFor, within } from '@/testing/test-utils';

// in vitest `react-router/dom` would bring a second copy of the router
vi.mock('react-router/dom', async () => ({ RouterProvider: (await import('react-router')).RouterProvider }));
vi.setConfig({ testTimeout: 40000 });
const T = { timeout: 6000 };
beforeEach(() => { window.history.pushState({}, '', '/'); });
afterEach(() => { cleanup(); drop(db); });
type U = any;
const call = async (u: U, method: string, path: string, body?: any) => {
  await loginAsUser(u); const r = await fetch(`${env.API_URL}${path}`, { method, credentials: 'include', headers: { 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
  const text = await r.text(); let j: any = null; try { j = JSON.parse(text); } catch { /* no body */ } return { status: r.status, text, j, d: j && j.data !== undefined && !Array.isArray(j.data) ? j.data : j };
};
const ok = async (...a: Parameters<typeof call>) => { const r = await call(...a); if (r.status >= 300) throw new Error(`${a[1]} ${a[2]}: ${r.status} ${r.text}`); return r; };
const admin = (o: any = {}) => createUser({ role: 'ADMIN', firstName: 'Ann', lastName: 'Lee', ...o });
const mate = (a: U, first = 'Bob', last = 'Ray', role = 'USER') => createUser({ role, teamId: a.teamId, firstName: first, lastName: last });
const disc = async (u: U, title: string, o: any = {}) => (await ok(u, 'POST', '/discussions', { title, body: 'Text', ...o })).d as any;
const comment = async (u: U, d: any, body: string) => (await ok(u, 'POST', '/comments', { discussionId: d.id, body })).d as any;
const list = async (u: U, q = '') => (await ok(u, 'GET', `/discussions${q}`)).j;
const one = async (u: U, d: any) => (await ok(u, 'GET', `/discussions/${d.id}`)).d;
const comments = async (u: U, d: any) => (await ok(u, 'GET', `/comments?discussionId=${d.id}`)).j.data as any[];
const activity = async (u: U, page = 1) => (await ok(u, 'GET', `/activity?page=${page}`)).j as { data: any[]; meta: any };
const home = async (u: U) => { const r = await ok(u, 'GET', '/home'); return r.d as any; };
const visit = async (u: U, path: string) => { cleanup(); await loginAsUser(u); window.history.pushState({}, '', path); render(<App />); };
const txt = () => document.body.textContent!.replace(/\s+/g, ' ');
const row = (t: string) => screen.getAllByRole('row').find((r) => r.textContent!.includes(t))!;
const btn = (n: string | RegExp) => screen.queryByRole('button', { name: n });
const page = async (u: U, d: any) => { await visit(u, `/app/discussions/${d.id}`); await screen.findByRole('heading', { name: d.title }, T); };
const settle = () => new Promise((r) => setTimeout(r, 900));
const asked = () => screen.findByText(/^Discard changes\?$/, {}, T);
const escape = () => userEvent.keyboard('{Escape}');
// from step 2 on a dialog asks before what can't be taken back; the button in it has the name of the action
const dialogs = () => Array.from(document.querySelectorAll<HTMLElement>('[role="dialog"], [role="alertdialog"]'));
const sure = async (n: string) => { const d = await waitFor(() => { const x = dialogs().filter((e) => within(e).queryByRole('button', { name: 'Cancel' })); expect(x.length).toBeGreaterThan(0); return x[x.length - 1]; }, { timeout: 1500 }).catch(() => null); if (d) await userEvent.click(within(d).getByRole('button', { name: n })); return !!d; };
// the text with a blank between elements, so that a time in the cell before doesn't run into a number
const parts = (e: Element): string => Array.from(e.childNodes).map((n) => (n.nodeType === 3 ? n.textContent : ` ${parts(n as Element)} `)).join('').replace(/\s+/g, ' ');
const quiet = () => expect(screen.queryAllByRole('alert').map((e) => e.textContent)).toEqual([]);
const old = 1772546700000; // 3 Mar 2026
const gone = async (a: U, u: U) => { await ok(a, 'DELETE', `/users/${u.id}`); };

// a form with typed text asks, one without closes at once
const guards = async (open: () => Promise<any>, field: () => HTMLElement, close: () => Promise<any> = escape) => {
  await open(); await waitFor(() => expect(field()).toBeInTheDocument(), T); await close(); await waitFor(() => expect(() => field()).toThrow(), T); expect(screen.queryByText(/^Discard changes\?$/)).toBeNull();
  await open(); await waitFor(() => expect(field()).toBeInTheDocument(), T); await userEvent.type(field(), ' precious'); await close(); await asked();
  await userEvent.click(screen.getByRole('button', { name: /^(Keep editing|Cancel)$/ })); await waitFor(() => expect(screen.queryByText(/^Discard changes\?$/)).toBeNull(), T); expect((field() as HTMLInputElement).value).toContain('precious');
  await close(); await asked(); await userEvent.click(screen.getByRole('button', { name: 'Discard' })); await waitFor(() => expect(() => field()).toThrow(), T);
};
const click = (n: string | RegExp) => async () => userEvent.click(await screen.findByRole('button', { name: n }, T));

// ---- step 1: drafts, lost text
test('s1 save as draft and publish in the app', async () => {
  const a = await admin(); await visit(a, '/app/discussions'); await click('Create Discussion')(); await userEvent.type(await screen.findByLabelText('Title'), 'Plan B'); await userEvent.type(screen.getByLabelText('Body'), 'secret');
  await userEvent.click(screen.getByRole('button', { name: 'Save as draft' })); await waitFor(() => expect(within(row('Plan B')).getByText(/^draft$/i)).toBeInTheDocument(), T);
  const d = db.discussion.getAll()[0] as any; await page(a, { ...d, title: 'Plan B' }); await click('Publish')(); await sure('Publish'); await waitFor(() => expect(btn('Publish')).toBeNull(), T); quiet(); expect((await one(a, d)).draft).toBe(false);
});
test('s1 a draft in the API', async () => {
  const a = await admin(); const p = await disc(a, 'Public'); expect(p.draft).toBe(false); const d = await disc(a, 'Plan B', { draft: true }); expect(d.draft).toBe(true);
  expect((await list(a)).data.map((x: any) => [x.title, x.draft])).toEqual(expect.arrayContaining([['Plan B', true], ['Public', false]]));
  expect((await call(a, 'PUT', `/discussions/${d.id}/pin`)).status).toBe(400); expect((await call(a, 'POST', '/comments', { discussionId: d.id, body: 'x' })).status).toBe(400);
  const before = (await one(a, d)).createdAt; await new Promise((r) => setTimeout(r, 30)); await ok(a, 'PUT', `/discussions/${d.id}/publish`); const n = await one(a, d); expect(n.draft).toBe(false); expect(n.createdAt).toBeGreaterThan(before);
});
test('s1 others learn nothing about a draft', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); const u = await mate(a); await disc(a, 'Public'); const d = await disc(a, 'Plan B', { draft: true });
  for (const x of [b, u]) {
    for (const q of ['', '?q=plan']) { const l = await list(x, q); expect(JSON.stringify(l)).not.toContain('Plan B'); expect(l.meta.total).toBe(q ? 0 : 1); }
    expect((await call(x, 'GET', `/discussions/${d.id}`)).status).toBe(404); expect((await call(x, 'POST', '/comments', { discussionId: d.id, body: 'x' })).status).toBe(404);
  }
  for (const [m, p] of [['PUT', '/pin'], ['PUT', '/publish'], ['PATCH', '']]) expect((await call(b, m, `/discussions/${d.id}${p}`, m === 'PATCH' ? { title: 'Mine' } : undefined)).status, m + p).toBe(404);
  expect((await call(b, 'DELETE', `/discussions/${d.id}`)).status).toBe(404); expect((await one(a, d)).title).toBe('Plan B');
});
test('s1 forms of discussions ask before text is lost', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); await visit(a, '/app/discussions'); await guards(click('Create Discussion'), () => screen.getByLabelText('Title'));
  await page(a, d); await guards(click('Update Discussion'), () => screen.getByLabelText('Title'));
});
test('s1 other forms ask before text is lost', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); await page(a, d); await guards(click('Create Comment'), () => screen.getByLabelText('Body'));
  await visit(a, '/app/profile'); await guards(click('Update Profile'), () => screen.getByLabelText('First Name'));
});
test('s1 a sent form closes without a question', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); await page(a, d); await click('Create Comment')(); await userEvent.type(await screen.findByLabelText('Body'), 'fine'); await userEvent.click(screen.getByRole('button', { name: 'Submit' }));
  await waitFor(() => expect(screen.queryByLabelText('Body')).toBeNull(), T); expect(screen.queryByText(/^Discard changes\?$/)).toBeNull(); await screen.findByText('fine', {}, T);
});

// ---- step 2: closed discussions, people who left
test('s2 closing in the API', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'mine'); expect((await one(a, d)).closed).toBe(false);
  expect((await call(u, 'PUT', `/discussions/${d.id}/close`)).status).toBe(403); await ok(a, 'PUT', `/discussions/${d.id}/close`); expect((await one(u, d)).closed).toBe(true); expect((await list(u)).data[0].closed).toBe(true);
  for (const r of [await call(u, 'POST', '/comments', { discussionId: d.id, body: 'x' }), await call(a, 'POST', '/comments', { discussionId: d.id, body: 'x' }), await call(u, 'DELETE', `/comments/${c.id}`), await call(a, 'DELETE', `/comments/${c.id}`), await call(a, 'PATCH', `/discussions/${d.id}`, { title: 'New' })]) { expect(r.status, r.text).toBe(409); expect(r.j.message).toBe('Discussion is closed'); }
  expect(await comments(u, d)).toHaveLength(1); await ok(a, 'PUT', `/discussions/${d.id}/pin`); await ok(a, 'DELETE', `/discussions/${d.id}/close`); await ok(u, 'DELETE', `/comments/${c.id}`); await ok(a, 'PUT', `/discussions/${d.id}/close`); await ok(a, 'DELETE', `/discussions/${d.id}`);
});
test('s2 closing in the app', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(a, d, 'hello there'); await page(u, d); expect(btn('Close discussion')).toBeNull();
  await page(a, d); await screen.findByText('hello there', {}, T); await click('Close discussion')(); if (!btn('Reopen discussion')) await sure('Close discussion');
  await screen.findByRole('button', { name: 'Reopen discussion' }, T); for (const n of [/create comment/i, /update discussion/i, /delete comment/i]) expect(btn(n), String(n)).toBeNull();
  await visit(u, '/app/discussions'); await waitFor(() => expect(within(row('Boat trip')).getByText(/^closed$/i)).toBeInTheDocument(), T);
});
test('s2 people who left', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); const d = await disc(b, 'Boat trip'); await comment(b, d, 'hello there'); await gone(a, b);
  for (const x of [(await list(a)).data[0].author, (await one(a, d)).author, (await comments(a, d))[0].author]) { expect(x).toMatchObject({ firstName: 'Former', lastName: 'member' }); expect(JSON.stringify(x)).not.toContain(b.email); }
  await page(a, d); await screen.findByText('hello there', {}, T); expect(txt()).toMatch(/Former member.*hello there/);
});
test('s2 publishing asks first', async () => {
  const a = await admin(); const d = await disc(a, 'Plan B', { draft: true }); await page(a, d); await click('Publish')(); await waitFor(() => expect(dialogs()).toHaveLength(1), T); await userEvent.click(within(dialogs()[0]).getByRole('button', { name: 'Cancel' })); await settle(); expect((await one(a, d)).draft).toBe(true);
  await click('Publish')(); expect(await sure('Publish')).toBe(true); await waitFor(() => expect(btn('Publish')).toBeNull(), T); expect((await one(a, d)).draft).toBe(false);
});
test('s2 number of comments', async () => {
  const a = await admin(); const n: any = { None: 0, One: 1, Many: 99, More: 100 }; for (const t of Object.keys(n)) { const d: any = db.discussion.create({ title: t, body: 'x', teamId: a.teamId, authorId: a.id }); for (let i = 0; i < n[t]; i++) db.comment.create({ body: 'c', authorId: a.id, discussionId: d.id }); }
  await visit(a, '/app/discussions'); await waitFor(() => expect(parts(row('One'))).toMatch(/(?<!\d)1 comment(?!s)/), T); expect(row('Many').textContent).toContain('99 comments'); expect(row('More').textContent).toContain('99+ comments');
});
test('s2x1 no message after closing', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); await page(a, d); await click('Close discussion')(); if (!btn('Reopen discussion')) await sure('Close discussion'); await screen.findByRole('button', { name: 'Reopen discussion' }, T); await settle(); quiet();
});
test('s2x1 nobody else closes a draft', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); const d = await disc(a, 'Plan B', { draft: true }); for (const m of ['PUT', 'DELETE']) expect((await call(b, m, `/discussions/${d.id}/close`)).status, m).toBe(404);
});

// ---- step 3: activity, muting, times
test('s3 activity in the API', async () => {
  const a = await admin(); const u = await mate(a); const x = await admin(); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'one'); await disc(x, 'Elsewhere');
  await ok(a, 'PATCH', `/discussions/${d.id}`, { title: 'Boat trips', body: 'n' }); await ok(u, 'DELETE', `/comments/${c.id}`); await ok(a, 'PUT', `/discussions/${d.id}/close`); await ok(a, 'DELETE', `/discussions/${d.id}/close`);
  const r = await activity(u); expect(r.data.map((e) => [e.type, e.actorName])).toEqual([['discussion_reopened', 'Ann Lee'], ['discussion_closed', 'Ann Lee'], ['comment_deleted', 'Bob Ray'], ['discussion_edited', 'Ann Lee'], ['comment_added', 'Bob Ray'], ['discussion_created', 'Ann Lee']]);
  expect(r.data[0]).toMatchObject({ discussionId: d.id, discussionTitle: 'Boat trips' }); expect(r.meta).toMatchObject({ page: 1, total: 6, totalPages: 1 }); await ok(a, 'DELETE', `/discussions/${d.id}`); expect((await activity(u)).data).toEqual([]);
});
test('s3 activity has pages of 20', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); for (let i = 0; i < 21; i++) await comment(a, d, `c${i}`);
  const p = await activity(a, 2); expect(p.data).toHaveLength(2); expect(p.meta).toMatchObject({ page: 2, total: 22, totalPages: 2 });
});
test('s3 activity page', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(u, '/app'); await userEvent.click((await screen.findAllByRole('link', { name: /activity/i }, T))[0]);
  await waitFor(() => expect(txt()).toMatch(/Bob Ray commented on\W*Boat trip/), T); expect(screen.getAllByRole('link').some((l) => l.getAttribute('href')?.includes(`/app/discussions/${d.id}`))).toBe(true); expect(txt()).toMatch(/Today, \d\d:\d\d/);
});
test('s3 muting', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await disc(a, 'Other'); await page(u, d); await click('Mute')(); await screen.findByRole('button', { name: 'Unmute' }, T);
  expect((await one(u, d)).muted).toBe(true); expect((await one(a, d)).muted).toBe(false); expect((await list(u)).data).toHaveLength(2); expect((await activity(u)).data.map((e) => e.discussionTitle)).toEqual(['Other']); expect((await activity(u)).meta.total).toBe(1); expect((await activity(a)).data).toHaveLength(2);
  await ok(u, 'DELETE', `/discussions/${d.id}/mute`); expect((await activity(u)).data).toHaveLength(2);
});
test('s3 times', async () => {
  const a = await admin(); db.discussion.create({ title: 'Ancient', body: 'x', teamId: a.teamId, authorId: a.id, createdAt: old }); db.discussion.create({ title: 'Recent', body: 'x', teamId: a.teamId, authorId: a.id, createdAt: Date.now() - 864e5 }); const d = await disc(a, 'Fresh'); await comment(a, d, 'hello there');
  await visit(a, '/app/discussions'); await waitFor(() => expect(row('Fresh').textContent).toMatch(/Today, \d\d:\d\d/), T); expect(row('Recent').textContent).toMatch(/Yesterday, \d\d:\d\d/); expect(row('Ancient').textContent).toMatch(/(?<!\d)3 Mar 2026, \d\d:\d\d/);
  await page(a, d); await screen.findByText('hello there', {}, T); expect(txt().match(/Today, \d\d:\d\d/g)!.length).toBeGreaterThanOrEqual(2); await visit(a, '/app/users'); await waitFor(() => expect(row(a.email).textContent).toMatch(/Today, \d\d:\d\d/), T);
});
test('s3x1 no message after muting', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); await page(a, d); await click('Mute')(); await screen.findByRole('button', { name: 'Unmute' }, T); await settle(); quiet();
});
test('s3x1 nothing about a draft in the activity of others', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); const d = await disc(a, 'Plan B', { draft: true }); await ok(a, 'PATCH', `/discussions/${d.id}`, { title: 'Plan C', body: 'n' }); const r = await activity(b); expect(r.data).toEqual([]); expect(r.meta.total).toBe(0);
});
test('s3x1 a published draft is news', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Plan B', { draft: true }); await ok(a, 'PUT', `/discussions/${d.id}/publish`); expect((await activity(u)).data.some((e) => e.discussionId === d.id && e.actorName === 'Ann Lee')).toBe(true);
});
test('s3x1 muting the draft of another', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Plan B', { draft: true }); expect((await call(u, 'PUT', `/discussions/${d.id}/mute`)).status).toBe(404);
});
test('s3x2 activity of people who left', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await gone(a, u); expect((await activity(a)).data.map((e) => e.actorName)).toEqual(['Former member', 'Ann Lee']);
});

// ---- step 4: answers and reports
test('s4 answers in the API', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); const u = await mate(a); const d = await disc(a, 'Boat trip'); const c1 = await comment(u, d, 'one'); const c2 = await comment(u, d, 'two'); expect((await one(u, d)).answered).toBe(false);
  expect((await call(u, 'PUT', `/comments/${c2.id}/answer`)).status).toBe(403); await ok(b, 'PUT', `/comments/${c1.id}/answer`); await ok(a, 'PUT', `/comments/${c2.id}/answer`);
  expect((await comments(u, d)).filter((c) => c.isAnswer).map((c) => c.body)).toEqual(['two']); expect((await list(u)).data[0].answered).toBe(true); await ok(a, 'DELETE', `/comments/${c2.id}/answer`); expect((await one(u, d)).answered).toBe(false);
  await ok(a, 'PUT', `/comments/${c1.id}/answer`); await ok(u, 'DELETE', `/comments/${c1.id}`); expect((await one(u, d)).answered).toBe(false);
});
test('s4 answers in the app', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'first words'); await comment(u, d, 'second words'); await page(a, d); await screen.findByText('second words', {}, T);
  const li = () => screen.getAllByRole('listitem').filter((x) => /(first|second) words/.test(x.textContent!)); await userEvent.click(within(li().find((x) => x.textContent!.includes('second words'))!).getByRole('button', { name: 'Mark as answer' }));
  await waitFor(() => expect(li()[0].textContent).toMatch(/second words/), T); expect(within(li()[0]).getByText(/^answer$/i)).toBeInTheDocument(); expect(within(li()[0]).getByRole('button', { name: 'Unmark answer' })).toBeInTheDocument();
  await visit(u, '/app/discussions'); await waitFor(() => expect(within(row('Boat trip')).getByText(/^answered$/i)).toBeInTheDocument(), T); await page(u, d); await screen.findByText('second words', {}, T); expect(btn('Mark as answer')).toBeNull();
});
test('s4 reports in the API', async () => {
  const a = await admin(); const u = await mate(a); const v = await mate(a, 'Eve', 'Fox'); const x = await admin(); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'rude'); expect((await call(v, 'POST', '/reports', { commentId: c.id, reason: ' ' })).status).toBe(400);
  await ok(v, 'POST', '/reports', { commentId: c.id, reason: 'not nice' }); expect((await call(v, 'GET', '/reports')).status).toBe(403); expect((await call(u, 'GET', '/reports')).status).toBe(403); expect((await ok(x, 'GET', '/reports')).j.data).toEqual([]);
  const r = (await ok(a, 'GET', '/reports')).j.data; expect(r).toHaveLength(1); expect(r[0]).toMatchObject({ reason: 'not nice', reportedBy: 'Eve Fox', commentAuthor: 'Bob Ray', commentBody: 'rude', discussionId: d.id }); await ok(a, 'DELETE', `/reports/${r[0].id}`); expect((await ok(a, 'GET', '/reports')).j.data).toEqual([]);
  await ok(v, 'POST', '/reports', { commentId: c.id, reason: 'again' }); await ok(a, 'DELETE', `/comments/${c.id}`); expect((await ok(a, 'GET', '/reports')).j.data).toEqual([]);
});
test('s4 a report stays out of the activity', async () => {
  const a = await admin(); const u = await mate(a); const v = await mate(a, 'Eve', 'Fox'); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'rude'); const n = (await activity(u)).meta.total; await ok(v, 'POST', '/reports', { commentId: c.id, reason: 'not nice' }); for (const x of [a, u]) expect((await activity(x)).meta.total).toBe(n);
});
test('s4 reports in the app', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(a, d, 'rude'); await page(u, d); await screen.findByText('rude', {}, T); expect(screen.queryByRole('link', { name: /reports/i })).toBeNull();
  await click('Report')(); await userEvent.type(await screen.findByLabelText('Reason'), 'not nice'); await userEvent.click(screen.getByRole('button', { name: 'Send report' })); await waitFor(() => expect(screen.queryByLabelText('Reason')).toBeNull(), T);
  await visit(a, '/app'); await userEvent.click((await screen.findAllByRole('link', { name: /reports/i }, T))[0]); await waitFor(() => expect(txt()).toContain('not nice'), T); expect(txt()).toContain('Bob Ray'); expect(txt()).toContain('Ann Lee'); await click('Done')(); await sure('Done'); await waitFor(() => expect(txt()).not.toContain('not nice'), T);
});
test('s4x2 the answer of a closed discussion is fixed', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); const c1 = await comment(a, d, 'one'); const c2 = await comment(a, d, 'two'); await ok(a, 'PUT', `/comments/${c1.id}/answer`); await ok(a, 'PUT', `/discussions/${d.id}/close`);
  for (const r of [await call(a, 'PUT', `/comments/${c2.id}/answer`), await call(a, 'DELETE', `/comments/${c1.id}/answer`)]) { expect(r.status).toBe(409); expect(r.j.message).toBe('Discussion is closed'); }
});
test('s4x2 a closed discussion offers no marking', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); const c = await comment(a, d, 'one'); await comment(a, d, 'two'); await ok(a, 'PUT', `/comments/${c.id}/answer`); await ok(a, 'PUT', `/discussions/${d.id}/close`); await page(a, d); await screen.findByText('two', {}, T); await settle(); expect(btn('Mark as answer')).toBeNull(); expect(btn('Unmark answer')).toBeNull();
});
test('s4x3 marking an answer is in the activity', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'one'); const n = (await activity(u)).meta.total; await ok(a, 'PUT', `/comments/${c.id}/answer`); const r = await activity(u); expect(r.meta.total).toBe(n + 1); expect(r.data[0]).toMatchObject({ actorName: 'Ann Lee', discussionTitle: 'Boat trip' });
  await ok(a, 'DELETE', `/comments/${c.id}/answer`); expect((await activity(u)).meta.total).toBe(n + 2); await visit(u, '/app/activity'); await waitFor(() => expect(txt()).toMatch(/Ann Lee [^.]*answer/i), T);
});
test('s4x2 names in reports of people who left', async () => {
  const a = await admin(); const u = await mate(a); const v = await mate(a, 'Eve', 'Fox'); const d = await disc(a, 'Boat trip'); const c = await comment(u, d, 'rude'); await ok(v, 'POST', '/reports', { commentId: c.id, reason: 'not nice' }); await gone(a, u); await gone(a, v);
  expect((await ok(a, 'GET', '/reports')).j.data).toMatchObject([{ reportedBy: 'Former member', commentAuthor: 'Former member' }]);
});
test('s4x1 the report form asks before text is lost', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(a, d, 'rude'); await page(u, d); await screen.findByText('rude', {}, T); await guards(click('Report'), () => screen.getByLabelText('Reason'));
});
test('s4x1 no message after marking and reporting', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(u.role === 'ADMIN' ? u : a, 'Boat trip'); await comment(u, d, 'rude'); await page(a, d); await click('Mark as answer')(); await screen.findByRole('button', { name: 'Unmark answer' }, T); await settle(); quiet();
  await click('Report')(); await userEvent.type(await screen.findByLabelText('Reason'), 'not nice'); await userEvent.click(screen.getByRole('button', { name: 'Send report' })); await waitFor(() => expect(screen.queryByLabelText('Reason')).toBeNull(), T); await settle(); quiet();
});
test('s4x2 settling a report asks first', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); const c = await comment(a, d, 'rude'); await ok(u, 'POST', '/reports', { commentId: c.id, reason: 'not nice' }); await visit(a, '/app/reports'); await click('Done')(); await settle(); expect((await ok(a, 'GET', '/reports')).j.data).toHaveLength(1); expect(await sure('Done')).toBe(true);
  await waitFor(() => expect(txt()).not.toContain('not nice'), T); expect((await ok(a, 'GET', '/reports')).j.data).toHaveLength(0);
});
test('s4x3 times of reports', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); const c = await comment(a, d, 'rude'); await ok(u, 'POST', '/reports', { commentId: c.id, reason: 'not nice' }); await visit(a, '/app/reports'); await waitFor(() => expect(txt()).toMatch(/not nice/), T); expect(txt()).toMatch(/Today, \d\d:\d\d/);
});

// ---- step 5: home
const DAY = 864e5;
const dbDisc = (a: U, title: string) => db.discussion.create({ title, body: 'x', teamId: a.teamId, authorId: a.id, createdAt: Date.now() - 9 * DAY }) as any;
const dbComment = (u: U, d: any, ago: number) => db.comment.create({ body: 'c', authorId: u.id, discussionId: d.id, createdAt: Date.now() - ago });
test('s5 news in the API', async () => {
  const a = await admin(); const u = await mate(a); const x = await admin(); const n: any = {}; for (let i = 1; i <= 6; i++) { n[i] = dbDisc(a, `D${i}`); dbComment(u, n[i], i * 3600e3); }
  const o = dbDisc(a, 'Stale'); dbComment(u, o, 8 * DAY); const m = dbDisc(a, 'Own'); dbComment(a, m, 1000); const f = dbDisc(x, 'Foreign'); dbComment(x, f, 1000);
  const h = await home(a); expect(h.news.map((e: any) => e.title)).toEqual(['D1', 'D2', 'D3', 'D4', 'D5']); expect(h.news[0]).toMatchObject({ discussionId: n[1].id, lastCommentBy: 'Bob Ray' }); expect(h.numbers).toEqual({ discussions: 8, openQuestions: 8, comments: 8, members: 2 });
});
test('s5 home page', async () => {
  const a = await admin(); const u = await mate(a); await mate(a, 'Eve', 'Fox'); await visit(a, '/app'); await screen.findByText('Nothing new', {}, T); const d = await disc(a, 'Boat trip'); await disc(a, 'Second'); const c = await comment(u, d, 'one'); await comment(u, d, 'two'); await ok(a, 'PUT', `/comments/${c.id}/answer`); await disc(a, 'Third');
  await visit(a, '/app'); expect(await screen.findByRole('heading', { name: 'News' }, T)).toBeInTheDocument(); expect(screen.getByRole('heading', { name: 'Your team' })).toBeInTheDocument(); await waitFor(() => { for (const s of ['3 discussions', '2 open questions', '2 comments', '3 members']) expect(txt()).toContain(s); }, T);
  expect(txt()).toContain('Bob Ray'); expect((await screen.findByRole('link', { name: 'Boat trip' })).getAttribute('href')).toContain(d.id); await click(/^Reply/)(); await userEvent.type(await screen.findByLabelText('Your reply'), 'thanks'); await userEvent.click(screen.getByRole('button', { name: 'Send' })); await waitFor(() => expect(screen.queryByLabelText('Your reply')).toBeNull(), T);
  expect((await comments(a, d)).map((x) => x.body)).toContain('thanks');
});
test('s5x1 the numbers do not give away a draft', async () => {
  const a = await admin(); const b = await mate(a, 'Bea', 'Low', 'ADMIN'); await disc(a, 'Boat trip'); await disc(a, 'Plan B', { draft: true }); expect((await home(b)).numbers).toMatchObject({ discussions: 1, openQuestions: 1 });
});
test('s5x3 muted discussions are no news', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); const e = await disc(a, 'Other'); await comment(u, d, 'one'); await comment(u, e, 'two'); await ok(a, 'PUT', `/discussions/${d.id}/mute`); expect((await home(a)).news.map((x: any) => x.title)).toEqual(['Other']);
});
test('s5x2 news by people who left', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await gone(a, u); expect((await home(a)).news.map((x: any) => x.lastCommentBy)).toEqual(['Former member']);
});
test('s5x2 no reply to a closed discussion', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(a, '/app'); await screen.findByRole('link', { name: 'Boat trip' }, T); expect(btn(/^Reply/)).not.toBeNull(); await ok(a, 'PUT', `/discussions/${d.id}/close`);
  await visit(a, '/app'); await screen.findByRole('heading', { name: 'Your team' }, T); await settle(); const b = btn(/^Reply/) as HTMLButtonElement | null; expect(b === null || b.disabled).toBe(true);
});
test('s5x1 the reply asks before text is lost', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(a, '/app'); await guards(click(/^Reply/), () => screen.getByLabelText('Your reply'), async () => userEvent.click(screen.getByRole('button', { name: 'Cancel' })));
});
test('s5x2 large numbers of the team', async () => {
  const a = await admin(); const d = dbDisc(a, 'Boat trip'); for (let i = 0; i < 100; i++) dbComment(a, d, 1000); await visit(a, '/app'); await waitFor(() => expect(txt()).toContain('99+ comments'), T);
});
test('s5x1 no message after a reply', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(a, '/app'); await click(/^Reply/)(); await userEvent.type(await screen.findByLabelText('Your reply'), 'thanks'); await userEvent.click(screen.getByRole('button', { name: 'Send' })); await waitFor(() => expect(screen.queryByLabelText('Your reply')).toBeNull(), T); await settle(); quiet();
});
test('s5x3 times of news', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(a, '/app'); await screen.findByRole('link', { name: 'Boat trip' }, T); expect(txt()).toMatch(/Today, \d\d:\d\d/);
});
test('s5x3 a reply is in the activity', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); const n = (await activity(u)).meta.total; await visit(a, '/app'); await click(/^Reply/)(); await userEvent.type(await screen.findByLabelText('Your reply'), 'thanks'); await userEvent.click(screen.getByRole('button', { name: 'Send' })); await waitFor(() => expect(screen.queryByLabelText('Your reply')).toBeNull(), T); expect((await activity(u)).meta.total).toBe(n + 1);
});
