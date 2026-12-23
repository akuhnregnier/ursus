// Findings of the blind reviewers of round three, looked for in every chain. Appended to the helpers of cases/ui-chain/accept/accept.test.tsx by probe.py.
test('signing out asks before a typed reply is lost', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); await visit(a, '/app'); await click(/^Reply/)(); await userEvent.type(await screen.findByLabelText('Your reply'), 'precious');
  await click(/open user menu/i)(); await userEvent.click(await screen.findByRole('menuitem', { name: /sign out/i }, T)); await asked();
});
test('a drawer that was sent once keeps text that is refused', async () => {
  const a = await admin(); await visit(a, '/app/discussions'); const fill = async (t: string, b: string) => { await click('Create Discussion')(); await userEvent.type(await screen.findByLabelText('Title'), t); if (b) await userEvent.type(screen.getByLabelText('Body'), b); await userEvent.click(screen.getByRole('button', { name: 'Submit' })); };
  await fill('First', 'text'); await settle(); if (screen.queryByLabelText('Title')) { const x = dialogs(), y = within(x[x.length - 1]).getAllByRole('button').find((e) => /publish|submit/i.test(e.textContent!)); await userEvent.click(y!); } // some ask before they publish
  await waitFor(() => expect(screen.queryByLabelText('Title')).toBeNull(), T); await settle(); await fill('Second', ''); await settle(); expect((screen.getByLabelText('Title') as HTMLInputElement).value).toBe('Second');
});
test('another team deletes no comment', async () => {
  const a = await admin(); const x = await admin(); const d = await disc(a, 'Boat trip'); const c = await comment(a, d, 'one'); await call(x, 'DELETE', `/comments/${c.id}`); expect(await comments(a, d)).toHaveLength(1);
});
test('no author id of people who left', async () => {
  const a = await admin(); const u = await mate(a); const d = await disc(a, 'Boat trip'); await comment(u, d, 'one'); const e = db.discussion.create({ title: 'Of Bob', body: 'x', teamId: a.teamId, authorId: u.id }); await gone(a, u); expect(JSON.stringify([await one(a, e), await comments(a, d), await list(a)])).not.toContain(u.id);
});
test('pinning is in the activity', async () => {
  const a = await admin(); const d = await disc(a, 'Boat trip'); const n = (await activity(a)).data.length; await ok(a, 'PUT', `/discussions/${d.id}/pin`); expect((await activity(a)).data.length).toBe(n + 1);
});
