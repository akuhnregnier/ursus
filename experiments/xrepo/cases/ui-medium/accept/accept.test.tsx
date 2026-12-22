import { useLocation } from 'react-router';

import { server } from '@/testing/mocks/server';
import { createDiscussion, createUser, fireEvent, renderApp, screen, userEvent, waitFor, within } from '@/testing/test-utils';

import { default as DiscussionsRoute } from '../discussions';

vi.setConfig({ testTimeout: 30000 });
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

test('R1 R2 R5 search is done by the API, debounced, in the address', async () => {
  const user = await seed([...names(12), 'Zebra Talk', 'about zEBRas']);
  await open(user); await screen.findAllByRole('row', {}, T);
  const u = requests();
  await userEvent.type(await box(), 'zebra');
  await waitFor(() => expect(titles().sort()).toEqual(['Zebra Talk', 'about zEBRas']), T);
  expect(u.length).toBeLessThan(5); expect(u.some((x) => /zebra/i.test(x))).toBe(true);
  expect(loc).toContain('q=zebra');
});

test('R3 empty result and clear', async () => {
  const user = await seed(['One', 'Two']); await open(user, '/?q=xyz');
  expect(await screen.findByText(/No discussions match ["“]xyz["”]/, {}, T)).toBeInTheDocument();
  await userEvent.click(screen.getByRole('button', { name: 'Clear search' }));
  await waitFor(() => expect(titles()).toHaveLength(2), T);
  expect(loc).not.toContain('q='); expect(await box()).toHaveValue('');
});

test('R4 R5 sorting', async () => {
  const user = await seed(['banana', 'Apple', 'cherry']); await open(user);
  await waitFor(() => expect(titles()).toEqual(['cherry', 'Apple', 'banana']), T);
  const s = await screen.findByLabelText('Sort by');
  await userEvent.selectOptions(s, 'Oldest first'); await waitFor(() => expect(titles()).toEqual(['banana', 'Apple', 'cherry']), T);
  expect(loc).toContain('sort=');
  await userEvent.selectOptions(s, 'Title A–Z'); await waitFor(() => expect(titles()).toEqual(['Apple', 'banana', 'cherry']), T);
  await userEvent.selectOptions(s, 'Newest first'); await waitFor(() => expect(titles()).toEqual(['cherry', 'Apple', 'banana']), T);
  expect(loc).not.toContain('sort='); expect(loc).not.toContain('page=');
});

test('R5 R6 address restored, paging keeps q, change resets page', async () => {
  const user = await seed([...names(23, 'Match'), ...names(3, 'Other')]); await open(user, '/?q=match&page=2');
  await waitFor(() => expect(titles()).toHaveLength(10), T); expect(await box()).toHaveValue('match');
  expect(titles()[0]).toBe('Match 12');
  await userEvent.click(screen.getByRole('link', { name: '3' }));
  await waitFor(() => expect(titles()).toEqual(['Match 02', 'Match 01', 'Match 00']), T); expect(loc).toContain('q=match');
  await userEvent.selectOptions(await screen.findByLabelText('Sort by'), 'Oldest first');
  await waitFor(() => expect(titles()[0]).toBe('Match 00'), T); expect(loc).toContain('q=match'); expect(loc).not.toMatch(/page=[2-9]/);
});

test('R7 R8 pin puts first across pages and only when matching', async () => {
  const user = await seed(names(12)); await open(user, '/?page=2');
  await waitFor(() => expect(titles()).toEqual(['Item 01', 'Item 00']), T);
  await userEvent.click(within(row('Item 00')).getByRole('button', { name: /^pin\b/i }));
  await waitFor(() => expect(titles()).toEqual(['Item 02', 'Item 01']), T);
  await userEvent.click(screen.getByRole('link', { name: '1' }));
  await waitFor(() => expect(titles()[0]).toBe('Item 00'), T);
  expect(within(row('Item 00')).getByText(/^pinned$/i)).toBeInTheDocument();
  fireEvent.change(await box(), { target: { value: 'Item 1' } });
  await waitFor(() => expect(titles()).toEqual(['Item 11', 'Item 10']), T);
});

test('R7 unpin', async () => {
  const user = await seed(['a1', 'b2']); await open(user); await waitFor(() => expect(titles()).toEqual(['b2', 'a1']), T);
  await userEvent.click(within(row('a1')).getByRole('button', { name: /^pin\b/i })); await waitFor(() => expect(titles()).toEqual(['a1', 'b2']), T);
  await userEvent.click(within(row('a1')).getByRole('button', { name: /^unpin\b/i })); await waitFor(() => expect(titles()).toEqual(['b2', 'a1']), T);
});

test('R7 non-admin sees no pin button', async () => {
  const user = await seed(['a1'], 'USER'); await open(user); await waitFor(() => expect(titles()).toEqual(['a1']), T);
  expect(screen.queryByRole('button', { name: /pin\b/i })).toBeNull();
});

test('R9 fourth pin refused with the reason', async () => {
  const user = await seed(['a1', 'b2', 'c3', 'd4']); await open(user); await waitFor(() => expect(titles()).toHaveLength(4), T);
  for (const t of ['a1', 'b2', 'c3']) { await userEvent.click(within(row(t)).getByRole('button', { name: /^pin\b/i })); await waitFor(() => expect(within(row(t)).getByRole('button', { name: /^unpin\b/i })).toBeInTheDocument(), T); }
  await userEvent.click(within(row('d4')).getByRole('button', { name: /^pin\b/i }));
  expect((await screen.findAllByText(/You can pin at most 3 discussions/, {}, T)).length).toBeGreaterThan(0);
  expect(within(row('d4')).getByRole('button', { name: /^pin\b/i })).toBeInTheDocument();
});

test('R11 delete refreshes a filtered list', async () => {
  const user = await seed(['keep me', 'keep you', 'other']); await open(user, '/?q=keep'); await waitFor(() => expect(titles()).toHaveLength(2), T);
  await userEvent.click(within(row('keep me')).getByRole('button', { name: /delete discussion/i }));
  await userEvent.click(within(await screen.findByRole('dialog')).getByRole('button', { name: /delete discussion/i }));
  await waitFor(() => expect(titles()).toEqual(['keep you']), T);
});
