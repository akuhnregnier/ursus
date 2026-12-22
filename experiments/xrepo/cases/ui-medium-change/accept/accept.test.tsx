import { useLocation } from 'react-router';

import { drop } from '@mswjs/data';

import { db, initializeDb } from '@/testing/mocks/db';
import { server } from '@/testing/mocks/server';
import { createDiscussion, createUser, fireEvent, loginAsUser, renderApp, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import { default as DiscussionsRoute } from '../discussions';

vi.setConfig({ testTimeout: 30000 });
afterEach(() => drop(db));
const T = { timeout: 6000 };
let loc = '';
const Probe = () => { const l = useLocation(); loc = l.pathname + l.search; return <DiscussionsRoute />; };
const titles = () => screen.queryAllByRole('row').slice(1).map((r) => within(r).getAllByRole('cell')[0].textContent!.replace(/pinned/i, '').trim());
const row = (t: string) => screen.getAllByRole('row').find((r) => r.textContent!.includes(t))!;
const seed = async (n: string[], role = 'ADMIN') => {
  const user = await createUser({ role });
  let i = 0;
  for (const title of n) await createDiscussion({ title, teamId: user.teamId, authorId: user.id, createdAt: 1700000000000 + 1000 * i++ });
  return user;
};
const open = (user: any, url = '/') => renderApp(<Probe />, { user, url });
const box = () => screen.findByLabelText('Search discussions', {}, T);
const requests = () => { const u: string[] = []; const h = ({ request }: any) => { const x = new URL(request.url); if (request.method === 'GET' && /\/discussions$/.test(x.pathname)) u.push(x.search); }; server.events.on('request:start', h); return u; };
const names = (n: number, p = 'Item') => Array.from({ length: n }, (_, i) => `${p} ${String(i).padStart(2, '0')}`);

const pinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^pin\b/i });
const unpinBtn = (t: string) => within(row(t)).getByRole('button', { name: /^unpin\b/i });
const mate = (user: any, role = 'USER') => createUser({ role, teamId: user.teamId });
const api = 'https://api.bulletproofapp.com';
const base = async () => (await import('@/config/env')).env.API_URL || api;
const call = async (method: string, path: string, body?: any) => fetch(`${await base()}${path}`, { method, credentials: 'include', headers: { 'content-type': 'application/json' }, body: body && JSON.stringify(body) });
const list = async (user: any, q = '') => { await loginAsUser(user); return (await (await call('GET', `/discussions${q}`)).json()).data as any[]; };
const id = (t: string) => db.discussion.getAll().find((d: any) => d.title === t)!.id;

test('R1 people who are not admins pin and unpin', async () => {
  const admin = await seed(['a1', 'b2', 'c3']); const u = await mate(admin); await open(u);
  await waitFor(() => expect(titles()).toEqual(['c3', 'b2', 'a1']), T);
  await userEvent.click(pinBtn('a1')); await waitFor(() => expect(titles()).toEqual(['a1', 'c3', 'b2']), T);
  expect(within(row('a1')).getByText(/^pinned$/i)).toBeInTheDocument();
  await userEvent.click(unpinBtn('a1')); await waitFor(() => expect(titles()).toEqual(['c3', 'b2', 'a1']), T);
  expect(within(row('a1')).queryByText(/^pinned$/i)).toBeNull();
});

test('R2 R4 a pin is only about the person asking', async () => {
  const admin = await seed(['a1', 'b2', 'c3']); const u = await mate(admin); const other = await mate(admin);
  await loginAsUser(u); expect((await call('PUT', `/discussions/${id('a1')}/pin`)).status).toBe(200);
  const mine = await list(u); expect(mine.map((d) => [d.title, !!d.pinned])).toEqual([['a1', true], ['c3', false], ['b2', false]]);
  for (const x of [admin, other]) expect((await list(x)).map((d) => [d.title, !!d.pinned])).toEqual([['c3', false], ['b2', false], ['a1', false]]);
  await loginAsUser(other); await call('PUT', `/discussions/${id('a1')}/pin`); await call('DELETE', `/discussions/${id('a1')}/pin`);
  expect((await list(u))[0]).toMatchObject({ title: 'a1', pinned: true });
});

test('R4 the answer to pin is about the caller', async () => {
  const admin = await seed(['a1']); const u = await mate(admin);
  await loginAsUser(u); await call('PUT', `/discussions/${id('a1')}/pin`);
  const j = await (await call('DELETE', `/discussions/${id('a1')}/pin`)).json(); expect(!!(j.data ?? j).pinned).toBe(false);
  await call('PUT', `/discussions/${id('a1')}/pin`); await loginAsUser(admin);
  const k = await (await call('PUT', `/discussions/${id('a1')}/pin`)).json(); expect(!!(k.data ?? k).pinned).toBe(true);
});

test('R3 no limit', async () => {
  const user = await seed(['a1', 'b2', 'c3', 'd4', 'e5']); await loginAsUser(user);
  for (const t of ['a1', 'b2', 'c3', 'd4', 'e5']) expect((await call('PUT', `/discussions/${id(t)}/pin`)).status).toBe(200);
  expect((await list(user)).every((d) => d.pinned)).toBe(true);
});

const reloadWith = async (change: (x: any) => void) => {
  const data: any = JSON.parse(JSON.stringify({ user: db.user.getAll(), team: db.team.getAll(), discussion: db.discussion.getAll(), comment: db.comment.getAll() }));
  change(data); drop(db); window.localStorage.setItem('msw-db', JSON.stringify(data)); await initializeDb();
};

test('R5 pins saved by the old version go to the admins of the team', async () => {
  const admin = await seed(['a1', 'b2', 'c3']); const admin2 = await mate(admin, 'ADMIN'); const u = await mate(admin);
  await seed(['z9']);
  await reloadWith((x) => { for (const d of x.discussion) d.pinned = d.title === 'a1'; });
  for (const a of [admin, admin2]) expect((await list(a)).map((d) => [d.title, !!d.pinned])).toEqual([['a1', true], ['c3', false], ['b2', false]]);
  expect((await list(u)).map((d) => [d.title, !!d.pinned])).toEqual([['c3', false], ['b2', false], ['a1', false]]);
});

test('R5 unpinned after the change stays unpinned after another reload', async () => {
  const admin = await seed(['a1', 'b2']); await reloadWith((x) => { for (const d of x.discussion) d.pinned = d.title === 'a1'; });
  await loginAsUser(admin); await call('DELETE', `/discussions/${id('a1')}/pin`);
  expect((await list(admin)).some((d) => d.pinned)).toBe(false);
});

test('R6 pins go with the discussion', async () => {
  const admin = await seed(['a1', 'b2']); await loginAsUser(admin); const a = id('a1');
  await call('PUT', `/discussions/${a}/pin`); expect((await call('DELETE', `/discussions/${a}`)).status).toBe(200);
  const all = JSON.stringify(Object.values(db).map((m: any) => m.getAll())); expect(all).not.toContain(a);
});

test('K1 pinned first whatever the sorting, only when matching', async () => {
  const user = await seed(names(12)); await loginAsUser(user); await call('PUT', `/discussions/${id('Item 00')}/pin`); await call('PUT', `/discussions/${id('Item 05')}/pin`);
  expect((await list(user, '?sort=title')).slice(0, 3).map((d) => d.title)).toEqual(['Item 00', 'Item 05', 'Item 01']);
  expect((await list(user)).slice(0, 3).map((d) => d.title)).toEqual(['Item 05', 'Item 00', 'Item 11']);
  expect((await list(user, '?q=item%201')).map((d) => d.title)).toEqual(['Item 11', 'Item 10']);
});

test('K2 only admins create, edit and delete', async () => {
  const admin = await seed(['a1']); const u = await mate(admin); await loginAsUser(u);
  expect((await call('DELETE', `/discussions/${id('a1')}`)).ok).toBe(false); expect((await call('PATCH', `/discussions/${id('a1')}`, { title: 'x', body: 'y' })).ok).toBe(false);
  expect(id('a1')).toBeTruthy();
});

test('K3 other teams, signed out, create and edit', async () => {
  const other = await seed(['far']); const admin = await seed(['near']); await loginAsUser(admin);
  expect((await call('PUT', `/discussions/${id('far')}/pin`)).status).toBe(404); expect((await list(other))[0].pinned).toBeFalsy(); await loginAsUser(admin);
  await call('PATCH', `/discussions/${id('near')}`, { title: 'near', body: 'b', pinned: true }); await call('POST', '/discussions', { title: 'made', body: 'b', pinned: true });
  expect((await list(admin)).some((d) => d.pinned)).toBe(false);
  document.cookie.split(';').forEach((c) => { document.cookie = `${c.split('=')[0]}=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/`; });
  expect((await call('PUT', `/discussions/${id('near')}/pin`)).status).toBe(401);
});

test('K2 search is done by the API, debounced, in the address', async () => {
  const user = await seed([...names(12), 'Zebra Talk', 'about zEBRas']);
  await open(user); await screen.findAllByRole('row', {}, T);
  const u = requests();
  await userEvent.type(await box(), 'zebra');
  await waitFor(() => expect(titles().sort()).toEqual(['Zebra Talk', 'about zEBRas']), T);
  expect(u.length).toBeLessThan(5); expect(u.some((x) => /zebra/i.test(x))).toBe(true);
  expect(loc).toContain('q=zebra');
});
test('K2 empty result and clear', async () => {
  const user = await seed(['One', 'Two']); await open(user, '/?q=xyz');
  expect(await screen.findByText(/No discussions match ["“]xyz["”]/, {}, T)).toBeInTheDocument();
  await userEvent.click(screen.getByRole('button', { name: 'Clear search' }));
  await waitFor(() => expect(titles()).toHaveLength(2), T);
  expect(loc).not.toContain('q='); expect(await box()).toHaveValue('');
});
test('K2 sorting', async () => {
  const user = await seed(['banana', 'Apple', 'cherry']); await open(user);
  await waitFor(() => expect(titles()).toEqual(['cherry', 'Apple', 'banana']), T);
  const s = await screen.findByLabelText('Sort by');
  await userEvent.selectOptions(s, 'Oldest first'); await waitFor(() => expect(titles()).toEqual(['banana', 'Apple', 'cherry']), T);
  expect(loc).toContain('sort=');
  await userEvent.selectOptions(s, 'Title A–Z'); await waitFor(() => expect(titles()).toEqual(['Apple', 'banana', 'cherry']), T);
  await userEvent.selectOptions(s, 'Newest first'); await waitFor(() => expect(titles()).toEqual(['cherry', 'Apple', 'banana']), T);
  expect(loc).not.toContain('sort='); expect(loc).not.toContain('page=');
});
test('K2 address restored, paging keeps q, change resets page', async () => {
  const user = await seed([...names(23, 'Match'), ...names(3, 'Other')]); await open(user, '/?q=match&page=2');
  await waitFor(() => expect(titles()).toHaveLength(10), T); expect(await box()).toHaveValue('match');
  expect(titles()[0]).toBe('Match 12');
  await userEvent.click(screen.getByRole('link', { name: '3' }));
  await waitFor(() => expect(titles()).toEqual(['Match 02', 'Match 01', 'Match 00']), T); expect(loc).toContain('q=match');
  await userEvent.selectOptions(await screen.findByLabelText('Sort by'), 'Oldest first');
  await waitFor(() => expect(titles()[0]).toBe('Match 00'), T); expect(loc).toContain('q=match'); expect(loc).not.toMatch(/page=[2-9]/);
});
test('K2 delete refreshes a filtered list', async () => {
  const user = await seed(['keep me', 'keep you', 'other']); await open(user, '/?q=keep'); await waitFor(() => expect(titles()).toHaveLength(2), T);
  await userEvent.click(within(row('keep me')).getByRole('button', { name: /delete discussion/i }));
  await userEvent.click(within(await screen.findByRole('dialog')).getByRole('button', { name: /delete discussion/i }));
  await waitFor(() => expect(titles()).toEqual(['keep you']), T);
});
