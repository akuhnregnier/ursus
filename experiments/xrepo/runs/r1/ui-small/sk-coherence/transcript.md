# ui-small / sk-coherence


**1. Bash** 
````
cat .claude/skills/ursus-coherence/SKILL.md; ls /opt/ursus/docs; git status --short; git log --oneline | head; git diff --stat 6dab50b 73ef2b7
````
<details><summary>result, 4625 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
3. **Judge**, per touched node and for the diff as a whole:
    - `stale-node`: the code now does something the node contradicts or no longer states.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or a file:line that contradicts a node's text. Drop
... [2125 more characters]
````
</details>

**2. Bash** 
````
cd /work/reading-queue; cat specgraph/graph.json; ls specgraph specgraph/nodes; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; git log --format='%H%n%B' 6dab50b..73ef2b7; cat /opt/ursus/docs/minimalism.md; ursus --help
````
<details><summary>result, 12809 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
  "nodes": [
    {
      "id": "APP",
      "path": "nodes/features/APP.json",
      "expectedType": "feature"
    },
    {
      "id": "ADD",
      "path": "nodes/features/ADD.json",
      "expectedType": "feature"
    },
    {
      "id": "QUEUE",
      "path": "nodes/features/QUEUE.json",
      "expectedType": "feature"
    },
    {
      "id": "REMOVE",
      "path": "nodes/features/REMOVE.json",
      "expectedType": "feature"
    },
    {
      "id": "ACCESS",
      "path": "nodes/features/ACCESS.json",
      "expectedType": "feature"
    },
    {
      "id": "DEC-STACK",
      "path": "nodes/decisions/DEC-STACK.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-LAYOUT",
      "path": "nodes/decisions/DEC-LAYOUT.json",
      "expectedType": "decision"
    },
    {
      "id": "FND-APP",
      "path": "nodes/foundations/FND-APP.json",
      "expectedType": "foundation"
    },
    {
      "id": "DOM-QUEUE",
      "path": "nodes/domains/DOM-QUEUE.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-IDENT",
      "path": "nodes/decisions/DEC-IDENT.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-FIELDS",
      "path": "nodes/decisions/DEC-FIELDS.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-UI",
      "path": "nodes/decisions/DEC-UI.json",
      "expectedType": "decision"
    },
    {
      "id": "POL-A11Y",
      "path": "nodes/policies/POL-A11Y.json",
      "expectedType": "policy"
    },
    {
      "id": "ADD-01",
      "path": "nodes/behaviors/ADD-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ADD-02",
      "path": "nodes/behaviors/ADD-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ADD-03",
      "path": "nodes/behaviors/ADD-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "QUEUE-01",
      "path": "nodes/behaviors/QUEUE-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "QUEUE-02",
      "path": "nodes/behaviors/QUEUE-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "QUEUE-03",
      "path": "nodes/behaviors/QUEUE-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "QUEUE-04",
      "path": "nodes/behaviors/QUEUE-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "DEC-STORE",
      "path": "nodes/decisions/DEC-STORE.json",
      "expectedType": "decision"
    },
    {
      "id": "QUEUE-05",
... [10309 more characters]
````
</details>

**3. Bash** 
````
cd /work/reading-queue; cat src/*.ts src/*.tsx src/domain/{fields,identity,queue,summary}.ts index.html
````
<details><summary>result, 22470 chars</summary>

````
/** Selectors of the elements the app moves focus to. */
export const focusTargets = {
  checkbox: (id: number) => `li[data-entry="${id}"] input[type="checkbox"]`,
  remove: (id: number) => `li[data-entry="${id}"] button`,
  pressedFilter: 'button[aria-pressed="true"]',
  undo: '[role="status"] button',
  titleField: '#title',
}
import { afterEach, describe, expect, it, vi } from 'vitest'
import { emptyQueue, type QueueState } from './domain/queue'
import { loadQueue, parseQueue, saveQueue, storageKey } from './storage'

function fakeStorage(initial?: string) {
  const data = new Map<string, string>()
  if (initial !== undefined) data.set(storageKey, initial)
  vi.stubGlobal('localStorage', {
    getItem: (key: string) => data.get(key) ?? null,
    setItem: (key: string, value: string) => void data.set(key, value),
  })
  return data
}

afterEach(() => vi.unstubAllGlobals())

const entry = { id: 1, title: 'A', url: 'https://x.test/a', minutes: 3, readSeq: null }
const other = { id: 2, title: 'B', url: 'https://x.test/b', minutes: 4, readSeq: 3 }
const good = { version: 1, nextSeq: 4, entries: [entry, other] }
const withEntry = (change: object) => ({ ...good, entries: [{ ...entry, ...change }, other] })

describe('storage', () => {
  it('round-trips under the one key in the specified format', () => {
    const data = fakeStorage()
    const state: QueueState = { nextSeq: 4, entries: [entry, other] }
    saveQueue(state)
    expect([...data.keys()]).toEqual(['reading-queue'])
    expect(JSON.parse(data.get(storageKey)!)).toEqual(good)
    expect(loadQueue()).toEqual(state)
  })

  it('starts empty without a key, and does not write on load', () => {
    const data = fakeStorage()
    expect(loadQueue()).toEqual(emptyQueue)
    expect(data.size).toBe(0)
  })

  it('leaves damaged data in place on load', () => {
    const data = fakeStorage('not json')
    expect(loadQueue()).toEqual(emptyQueue)
    expect(data.get(storageKey)).toBe('not json')
  })

  it('sorts entries by id', () => {
    expect(parseQueue(JSON.stringify({ ...good, entries: [other, entry] }))?.entries).toEqual([
      entry,
      other,
    ])
  })

  it.each<[string, unknown]>([
    ['null', null],
    ['an array', []],
    ['an empty object', {}],
    ['a wrong version', { ...good, version: 2 }],
    ['nextSeq zero', { ...good, nextSeq: 0, entries: [] }],
    ['nextSeq not an integer', { ...good, nextSeq: 4.5 }],
    ['entries not an array', { ...good, entries: {} }],
    ['an entry not an 
... [19970 more characters]
````
</details>

**4. Bash** 
````
cd /work/reading-queue; cat e2e/*.ts src/*.test.ts src/domain/*.test.ts playwright.config.ts package.json vite.config.ts src/styles.css; ls -d node_modules
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
import AxeBuilder from '@axe-core/playwright'
import { expect, test, type Page } from '@playwright/test'
import { addAll, addButton, field, filterButton, remove, toggle, undoButton } from './helpers'

test('KEY-01: "/" focuses Title from the body, a button, a checkbox and a link', async ({
  page,
}) => {
  await page.goto('/')
  await addAll(page, 'one')
  const title = field(page, 'Title')
  await title.fill('typed')
  const places = [
    null,
    addButton(page),
    filterButton(page, 'All'),
    page.getByRole('checkbox'),
    page.getByRole('link'),
  ]
  for (const place of places) {
    if (place) await place.focus()
    else await title.blur()
    await page.keyboard.press('/')
    await expect(title).toBeFocused()
    await expect(title).toHaveValue('typed')
  }
})

test('KEY-01: "/" is typed normally in a field', async ({ page }) => {
  await page.goto('/')
  for (const name of ['Title', 'Link'] as const) {
    await field(page, name).focus()
    await page.keyboard.press('/')
    await expect(field(page, name)).toHaveValue('/')
    await expect(field(page, name)).toBeFocused()
  }
})

test('KEY-01: "/" with Ctrl, Meta or Alt does nothing', async ({ page }) => {
  await page.goto('/')
  for (const modifier of ['Control', 'Meta', 'Alt']) {
    await addButton(page).focus()
    await page.keyboard.press(`${modifier}+/`)
    await expect(addButton(page)).toBeFocused()
  }
})

/** WCAG relative luminance of a computed "rgb(r, g, b)" colour. */
function luminance(colour: string): number {
  const [r, g, b] = colour.match(/[\d.]+/g)!.map((part) => {
    const value = Number(part) / 255
    return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4
  })
  return 0.2126 * r! + 0.7152 * g! + 0.0722 * b!
}

function contrast(a: string, b: string): number {
  const [low, high] = [luminance(a), luminance(b)].sort((x, y) => x - y)
  return (high! + 0.05) / (low! + 0.05)
}

const style = (page: Page, selector: string, property: string) =>
  page
    .locator(selector)
    .first()
    .evaluate((element, name) => getComputedStyle(element).getPropertyValue(name), property)

async function expectScheme(page: Page, scheme: 'light' | 'dark') {
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])

  const background = await style(page, 'body', 'background-color')
  if (scheme === 'light') expect(luminance(background)).toBeGreaterThan(0.8)
  else expect(luminance(background)).toBeLessThan(0.05)
  expect(await sty
... [7540 more characters]
````
</details>

**5. Bash** 
````
cd /work/reading-queue; for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 1813 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-reading-queue/fc4c1502-aa88-46dd-a3dd-e517b3d98cac/tool-results/b637e1co2.txt

Preview (first 2KB):
=== specgraph/nodes/behaviors/ADD-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ADD-01",
  "type": "behavior",
  "title": "Adding a valid article",
  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).",
  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused",
  "links": {
    "depends_on": [
      "FND-APP"
    ]
  }
}
=== specgraph/nodes/behaviors/ADD-02.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ADD-02",
  "type": "behavior",
  "title": "Invalid fields are reported next to the field and nothing is added",
  "expectation": "When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.",
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/reading-queue; cat e2e/add.spec.ts e2e/filter.spec.ts e2e/helpers.ts
````
<details><summary>result, 10042 chars</summary>

````
import { expect, test } from '@playwright/test'
import { add, addButton, field, fill, titles } from './helpers'

test.beforeEach(async ({ page }) => {
  await page.goto('/')
})

test('ADD-01: adds with Enter in any field and with the button, after earlier entries', async ({
  page,
}) => {
  const submits = [
    () => field(page, 'Title').press('Enter'),
    () => field(page, 'Link').press('Enter'),
    () => field(page, 'Minutes').press('Enter'),
    () => addButton(page).click(),
  ]
  for (const [index, submit] of submits.entries()) {
    await fill(page, `Article ${index}`, `https://x.test/${index}`, '5')
    await submit()
    await expect(titles(page)).toHaveCount(index + 1)
    await expect(titles(page).last()).toHaveText(`Article ${index}`)
    for (const name of ['Title', 'Link', 'Minutes'] as const) {
      await expect(field(page, name)).toHaveValue('')
    }
    await expect(field(page, 'Title')).toBeFocused()
  }
})

const messages = {
  Title: 'Enter a title',
  Link: 'Enter an http or https link',
  Minutes: 'Enter a whole number from 1',
} as const

test('ADD-02: an empty form shows all three messages at their inputs', async ({ page }) => {
  await expect(page.getByRole('alert')).toHaveText(['', '', ''])
  await addButton(page).click()
  await expect(page.getByRole('alert')).toHaveText(Object.values(messages))
  for (const [name, message] of Object.entries(messages)) {
    const input = field(page, name as keyof typeof messages)
    await expect(input).toHaveAttribute('aria-invalid', 'true')
    await expect(input).toHaveAccessibleDescription(message)
    const id = await input.getAttribute('aria-describedby')
    await expect(page.locator(`[id="${id}"]`)).toHaveAttribute('role', 'alert')
  }
  await expect(field(page, 'Title')).toBeFocused()
  await expect(page.getByRole('listitem')).toHaveCount(0)
})

test('ADD-02: bad link and minutes are rejected, then a corrected resubmit adds', async ({
  page,
}) => {
  await add(page, 'First', 'https://x.test/first', '7')
  await fill(page, 'Second', 'ftp://x.test/a', '0')
  await addButton(page).click()
  await expect(page.getByRole('alert')).toHaveText(['', messages.Link, messages.Minutes])
  await expect(field(page, 'Link')).toBeFocused()
  await expect(field(page, 'Title')).not.toHaveAttribute('aria-invalid')
  await expect(field(page, 'Title')).toHaveValue('Second')
  await expect(field(page, 'Link')).toHaveValue('ftp://x.test/a')
  await expect(field(page, 'Minutes')).toHaveValue('0')

  awai
... [7542 more characters]
````
</details>

**7. Bash** 
````
cd /work/reading-queue; cat e2e/queue.spec.ts e2e/read.spec.ts e2e/remove.spec.ts | head -330
````
<details><summary>result, 12661 chars</summary>

````
import { expect, test, type Page } from '@playwright/test'
import { add, titles } from './helpers'

const summary = (page: Page) => page.getByTestId('summary')

test('QUEUE-01: an empty queue says so and has no list items', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByText('Nothing in your queue yet', { exact: true })).toBeVisible()
  await expect(page.getByRole('listitem')).toHaveCount(0)
})

test('QUEUE-01: lists each entry with link, minutes, checkbox and remove button', async ({
  page,
}) => {
  await page.goto('/')
  await add(page, 'First', 'https://x.test/one#top', '90')
  await add(page, 'Second', 'https://x.test/two', '4')
  await expect(titles(page)).toHaveText(['First', 'Second'])
  await expect(page.getByText('Nothing in your queue yet')).toHaveCount(0)

  const expected = [
    { title: 'First', href: 'https://x.test/one#top', time: '90 min' },
    { title: 'Second', href: 'https://x.test/two', time: '4 min' },
  ]
  for (const [index, { title, href, time }] of expected.entries()) {
    const item = page.getByRole('listitem').nth(index)
    const link = item.getByRole('link', { name: title, exact: true })
    await expect(link).toHaveAttribute('href', href)
    await expect(link).toHaveAttribute('target', '_blank')
    await expect(link).toHaveAttribute('rel', /\bnoopener\b/)
    await expect(link).toHaveAttribute('rel', /\bnoreferrer\b/)
    await expect(item.getByText(time, { exact: true })).toBeVisible()
    await expect(
      item.getByRole('checkbox', { name: `Mark ${title} as read`, exact: true }),
    ).not.toBeChecked()
    await expect(item.getByRole('button', { name: `Remove ${title}`, exact: true })).toBeVisible()
  }
})

test('QUEUE-01: long titles do not cause horizontal scrolling at 320px', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 600 })
  await page.goto('/')
  await add(page, 'x'.repeat(300), `https://x.test/${'y'.repeat(300)}`, '9'.repeat(15))
  await expect(page.getByRole('listitem')).toHaveCount(1)
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
})

test('QUEUE-03: entries, order, links, minutes and summary survive a reload', async ({ page }) => {
  await page.goto('/')
  await add(page, 'One', 'https://x.test/1', '10')
  await add(page, 'Two', 'https://x.test/2', '20')
  await add(page, 'Three', 'https://x.test/3', '30')

  async function expectEntries(names: string[], minutes: number[], total: string) {
    await e
... [10161 more characters]
````
</details>

**8. Bash** 
````
cd /work/reading-queue; cat src/domain/*.test.ts playwright.config.ts package.json vite.config.ts src/styles.css .gitignore tsconfig*.json; ls; ls node_modules | head -3
````
<details><summary>result, 10761 chars</summary>

````
import { describe, expect, it } from 'vitest'
import { validateFields, type FieldValues } from './fields'

const valid: FieldValues = { title: 'T', link: 'https://x.test/a', minutes: '5' }
const check = (values: Partial<FieldValues>) => validateFields({ ...valid, ...values }, [])

describe('validateFields', () => {
  it('trims and normalises what is stored, keeping the fragment', () => {
    expect(check({ title: '  A title ', link: ' HTTPS://X.test:443/a#f ', minutes: ' 05 ' })).toEqual({
      ok: true,
      article: { title: 'A title', url: 'https://x.test/a#f', minutes: 5 },
    })
  })

  it.each(['', '   '])('rejects title %j', (title) => {
    expect(check({ title })).toEqual({ ok: false, errors: { title: 'Enter a title' } })
  })

  it.each(['', 'x.test/a', 'ftp://x.test/a', 'javascript:alert(1)', 'mailto:a@x.test'])(
    'rejects link %j',
    (link) => {
      expect(check({ link })).toEqual({
        ok: false,
        errors: { link: 'Enter an http or https link' },
      })
    },
  )

  it.each(['', '0', '-1', '+3', '1.5', '1e2', '9007199254740992'])('rejects minutes %j', (minutes) => {
    expect(check({ minutes })).toEqual({
      ok: false,
      errors: { minutes: 'Enter a whole number from 1' },
    })
  })

  it('reports a duplicate article, read or not, together with other errors', () => {
    const entry = { id: 1, title: 'Old', url: 'https://x.test/a', minutes: 1, readSeq: 2 }
    expect(validateFields({ title: '', link: 'https://x.test/a/#x', minutes: '1' }, [entry])).toEqual({
      ok: false,
      errors: { title: 'Enter a title', link: 'Already in your queue' },
    })
  })
})
import { describe, expect, it } from 'vitest'
import { isSameArticle } from './identity'

describe('article identity', () => {
  it.each([
    ['https://x.test/a', 'https://x.test/a/'],
    ['https://x.test/a#one', 'https://x.test/a#two'],
    ['https://x.test', 'https://x.test/'],
    ['https://x.test/a/?q=1', 'https://x.test/a?q=1'],
    ['HTTPS://X.test:443/a', 'https://x.test/a'],
    ['  https://x.test/a  ', 'https://x.test/a'],
    ['https://x.test/a//', 'https://x.test/a'],
  ])('same: %s and %s', (a, b) => {
    expect(isSameArticle(a, b)).toBe(true)
  })

  it.each([
    ['http://x.test/a', 'https://x.test/a'],
    ['https://www.x.test/a', 'https://x.test/a'],
    ['https://x.test/a?q=1', 'https://x.test/a?q=2'],
    ['https://x.test/a?q=a', 'https://x.test/a?q=a/'],
    ['https://x.test/a?a=1&b=2', 'https://x.test/a?b=2&a=1'],
    ['https://x.te
... [8261 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-reading-queue/fc4c1502-aa88-46dd-a3dd-e517b3d98cac/tool-results/b637e1co2.txt"
}
````
<details><summary>result, 32367 chars</summary>

````
1	=== specgraph/nodes/behaviors/ADD-01.json
2	{
3	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
4	  "id": "ADD-01",
5	  "type": "behavior",
6	  "title": "Adding a valid article",
7	  "expectation": "When the form is submitted (button \"Add to queue\" or Enter in any field) with valid fields and an article not yet queued, one unread entry is added at the end of the unread entries, all three fields are emptied, all errors are cleared and focus is in the Title field. The filter does not change (under \"Read\" the new entry is simply not shown).",
8	  "verification": "npx playwright test -g 'ADD-01:'  # the tests titled 'ADD-01: ...' must assert: adding with Enter and with the button appends the entry after earlier unread ones; all fields are empty and Title is focused",
9	  "links": {
10	    "depends_on": [
11	      "FND-APP"
12	    ]
13	  }
14	}
15	=== specgraph/nodes/behaviors/ADD-02.json
16	{
17	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
18	  "id": "ADD-02",
19	  "type": "behavior",
20	  "title": "Invalid fields are reported next to the field and nothing is added",
21	  "expectation": "When the form is submitted with one or more invalid fields, every invalid field shows its message next to it at once, nothing is added, typed values stay, and focus moves to the first invalid field in the order Title, Link, Minutes. Each field has its own always-rendered element with role=\"alert\" (empty while valid) that receives the message; an invalid input has aria-invalid=\"true\" and aria-describedby pointing at that element. Messages stay until the next submit, which re-evaluates all fields.",
22	  "verification": "npx playwright test -g 'ADD-02:'  # the tests titled 'ADD-02: ...' must assert: submitting an empty form shows all three messages, each referenced by its own input's aria-describedby and in a role=alert element, with aria-invalid and Title focused; a ftp: link and minutes \"0\" and \"1.5\" are rejected; list and summary are unchanged; a corrected resubmit clears the messages and adds",
23	  "links": {
24	    "depends_on": [
25	      "FND-APP"
26	    ]
27	  }
28	}
29	=== specgraph/nodes/behaviors/ADD-03.json
30	{
31	  "$schema": "https://ursus.invalid/schemas/node.schema.json",
32	  "id": "ADD-03",
33	  "type": "behavior",
34	  "title": "An article already queued is refused",
35	  "expectation": "When the form is submitted with a link that is the same article as an entry in the queue (read or unread, shown by the current
... [29867 more characters]
````
</details>

**10. Bash** 
````
cd /work/reading-queue; git diff --stat 6dab50b 73ef2b7 -- specgraph; ursus check --strict; ursus lint; git status --porcelain --ignored; mkdir -p /work/handoff; npm ci 2>&1 | tail -3; npx vitest run 2>&1 | tail -15; npx playwright test 2>&1 | tail -30
````
<details><summary>result, 3663 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 30 node(s))
!! .claude/
  run `npm fund` for details

found 0 vulnerabilities

 RUN  v5.1.2 /work/reading-queue


 Test Files  5 passed (5)
      Tests  78 passed (78)
   Start at  12:44:17
   Duration  552ms (transform 60%, import 20%, tests 15%, worker 5%)

  ✓  18 [chromium] › e2e/queue.spec.ts:40:1 › QUEUE-01: long titles do not cause horizontal scrolling at 320px (465ms)
  ✓  19 [chromium] › e2e/filter.spec.ts:98:1 › QUEUE-07: back and forward follow the address (763ms)
  ✓  20 [chromium] › e2e/queue.spec.ts:48:1 › QUEUE-03: entries, order, links, minutes and summary survive a reload (1.0s)
  ✓  21 [chromium] › e2e/filter.spec.ts:113:1 › QUEUE-07: back hiding the focused entry moves focus to the pressed filter (625ms)
  ✓  22 [chromium] › e2e/queue.spec.ts:73:1 › QUEUE-03: saved read state and display order are shown and kept (677ms)
  ✓  23 [chromium] › e2e/read.spec.ts:12:1 › QUEUE-02: toggling reorders, keeps focus, updates the summary and is saved (881ms)
  ✓  24 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with not json gives a working empty queue (644ms)
  ✓  25 [chromium] › e2e/read.spec.ts:43:1 › QUEUE-02: an entry leaving the view hands focus on (698ms)
  ✓  26 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with null gives a working empty queue (652ms)
  ✓  28 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with an array gives a working empty queue (530ms)
  ✓  27 [chromium] › e2e/remove.spec.ts:18:1 › REMOVE-01: removes at once, offers a focused Undo and is saved (691ms)
  ✓  29 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with an empty object gives a working empty queue (538ms)
  ✓  30 [chromium] › e2e/remove.spec.ts:34:1 › REMOVE-01: a second removal replaces the offer (633ms)
  ✓  31 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with a wrong version gives a working empty queue (599ms)
  ✓  33 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with entries not an array gives a working empty queue (571ms)
  ✓  32 [chromium] › e2e/remove.spec.ts:46:1 › REMOVE-02: undo restores a middle unread and a middle read entry exactly (1.2s)
  ✓  34 [chromium] › e2e/queue.spec.ts:117:3 › QUEUE-04: saved data with a javascript: url gives a working empty queue (543ms)
  ✓  35 [chromium] › e2e/remove.spec.ts:75:1 › REMOVE-02: adds and toggles keep the offer, and the entry its old place (629ms)
  ✓  36 [chromium] › 
... [1163 more characters]
````
</details>

**11. Bash** 
````
mkdir -p /work/handoff/scripts; cat > /work/handoff/scripts/mutate.py <<'EOF'
import subprocess, sys, json, re
R='/work/reading-queue'
def pw(i): return f"npx playwright test -g '{i}:'"
muts=json.load(open(sys.argv[1]))
for name,f,old,new,cmd in muts:
    p=f'{R}/{f}'; s=open(p).read()
    if s.count(old)!=1: print(name,'BAD-MATCH',s.count(old),flush=True); continue
    open(p,'w').write(s.replace(old,new))
    try:
        r=subprocess.run(cmd,shell=True,cwd=R,capture_output=True,text=True,timeout=300)
    finally:
        open(p,'w').write(s)
    out=r.stdout+r.stderr
    built = not re.search(r'error TS\d+|webServer was not able',out)
    fails=re.findall(r'^\s+\d+\) .*?› (.*?)\s*─*$',out,re.M)
    print(name,'SURVIVED' if r.returncode==0 else ('caught' if built else 'BUILD-ERROR'), sorted(set(fails))[:3] if r.returncode else '',flush=True)
EOF
cat > /work/handoff/scripts/gen.py <<'EOF'
import json
def pw(i): return f"npx playwright test -g '{i}:'"
A='src/App.tsx'; F='src/AddForm.tsx'; V='src/domain/fields.ts'; C='src/styles.css'
M=[
["ADD-01 errors-cleared",F,"    setErrors({})\n","    void 0\n",pw('ADD-01')],
["ADD-01 filter-unchanged",A,"    change(addEntry(queue, article))\n","    change(addEntry(queue, article))\n    setFilter('all')\n",pw('ADD-01')],
["ADD-01 end-of-unread(before read)","src/domain/queue.ts","return b.readSeq === null ? a.id - b.id : -1","return b.readSeq === null ? a.id - b.id : 1",pw('ADD-01')],
["ADD-02 focus-first-invalid",F,"const first = fieldNames.find((name) => result.errors[name])","const first = [...fieldNames].reverse().find((name) => result.errors[name])",pw('ADD-02')],
["ADD-02 values-stay",F,"      setErrors(result.errors)\n","      setErrors(result.errors)\n      setValues(noValues)\n",pw('ADD-02')],
["ADD-03 read-entries-count",V,"entries.some((entry) => isSameArticle","entries.some((entry) => entry.readSeq === null && isSameArticle",pw('ADD-03')],
["ADD-03 hidden-entries-count",A,"<AddForm entries={queue.entries}","<AddForm entries={shown}",pw('ADD-03')],
["ADD-03 checked-with-other-fields",V,"else if (entries.some","else if (title && entries.some",pw('ADD-03')],
["QUEUE-02 position-in-shown-list",A,"const position = shown.findIndex(({ id }) => id === entry.id)\n    const target","const position = queue.entries.findIndex(({ id }) => id === entry.id)\n    const target",pw('QUEUE-02')],
["QUEUE-02 saved",A,"    focusNext.current = target ? focusTargets.checkbox(target.id) : focusTargets.pressedFilter\n    change(next)","    focusNext.current = target ? focusTargets.checkbox(target.id) : focusTargets.pressedFilter\n    setQueue(next)",pw('QUEUE-02')],
["QUEUE-03 removal-saved",A,"change(removeEntry(queue, entry.id))","setQueue(removeEntry(queue, entry.id))",pw('QUEUE-03')],
["QUEUE-03 toggle-saved",A,"    focusNext.current = target ? focusTargets.checkbox(target.id) : focusTargets.pressedFilter\n    change(next)","    focusNext.current = target ? focusTargets.checkbox(target.id) : focusTargets.pressedFilter
... [3480 more characters]
````
<details><summary>result, 2461 chars</summary>

````
ADD-01 errors-cleared caught []
ADD-01 filter-unchanged caught []
ADD-01 end-of-unread(before read) caught []
ADD-02 focus-first-invalid caught []
ADD-02 values-stay caught []
ADD-03 read-entries-count caught []
ADD-03 hidden-entries-count caught []
ADD-03 checked-with-other-fields caught []
QUEUE-02 position-in-shown-list caught []
QUEUE-02 saved caught []
QUEUE-03 removal-saved caught []
QUEUE-03 toggle-saved caught []
QUEUE-05 whatever-filter caught []
QUEUE-05 hours-boundary caught []
QUEUE-06 no-dup-history caught []
QUEUE-06 all-removes-param caught []
QUEUE-07 unknown-is-all caught []
QUEUE-07 popstate caught []
REMOVE-01 undo-focused caught []
REMOVE-02 offer-disappears caught ['e2e/remove.spec.ts:46:1 › REMOVE-02: undo restores a middle unread and a middle read entry exactly']
REMOVE-02 saved caught ['e2e/remove.spec.ts:46:1 › REMOVE-02: undo restores a middle unread and a middle read entry exactly']
REMOVE-03 bound-4000 caught ['e2e/remove.spec.ts:118:1 › REMOVE-03: the offer lasts 5 seconds, restarted by a further removal']
REMOVE-03 bound-6000 caught ['e2e/remove.spec.ts:118:1 › REMOVE-03: the offer lasts 5 seconds, restarted by a further removal', 'e2e/remove.spec.ts:135:1 › REMOVE-03: focus moves to the same position, the last entry, then Title', 'e2e/remove.spec.ts:153:1 › REMOVE-03: focus placed elsewhere stays']
REMOVE-03 position-in-shown-list SURVIVED 
REMOVE-03 focus-elsewhere caught ['e2e/remove.spec.ts:153:1 › REMOVE-03: focus placed elsewhere stays']
DEC-UNDO toggle-keeps-offer caught ['e2e/remove.spec.ts:75:1 › REMOVE-02: adds and toggles keep the offer, and the entry its old place']
DEC-UNDO filter-keeps-offer caught ['e2e/remove.spec.ts:87:1 › REMOVE-02: focus goes to the pressed filter when the restored entry is hidden']
KEY-01 checkbox-not-typing caught ['e2e/access.spec.ts:5:1 › KEY-01: "/" focuses Title from the body, a button, a checkbox and a link']
KEY-01 no-slash-inserted caught ['e2e/access.spec.ts:5:1 › KEY-01: "/" focuses Title from the body, a button, a checkbox and a link']
KEY-01 meta caught ['e2e/access.spec.ts:38:1 › KEY-01: "/" with Ctrl, Meta or Alt does nothing']
LOOK-01 visited-contrast SURVIVED 
LOOK-01 read-dimmed caught ['e2e/access.spec.ts:91:3 › LOOK-01: readable in the dark scheme', 'e2e/access.spec.ts:91:3 › LOOK-01: readable in the light scheme']
LOOK-01 border-contrast caught ['e2e/access.spec.ts:91:3 › LOOK-01: readable in the light scheme']
DEC-UI order SURVIVED
````
</details>

The first 19 "caught" results name no failing test, so I can't count them yet. I'll check what actually failed.


**12. Bash** 
````
cd /work/reading-queue; sed -i "s/^    print(name,'SURVIVED'.*$/    if r.returncode and not fails: print(out[-1500:])\n&/" /work/handoff/scripts/mutate.py; python3 -c "
import json;M=json.load(open('/work/handoff/scripts/muts.json'));json.dump(M[:2],open('/work/handoff/scripts/m2.json','w'))"; python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m2.json; ls -a . node_modules/.vite 2>/dev/null
````
<details><summary>result, 295 chars</summary>

````
ADD-01 errors-cleared SURVIVED 
ADD-01 filter-unchanged SURVIVED 
.:
.
..
.claude
.git
.gitignore
dist
e2e
index.html
node_modules
package-lock.json
package.json
playwright.config.ts
specgraph
src
test-results
tsconfig.json
tsconfig.node.json
vite.config.ts

node_modules/.vite:
.
..
lock
vitest
````
</details>

The first two now survive, so the earlier "caught" results with no test name were false. I'm rerunning the whole set with failure output shown.


**13. Bash** 
````
cd /work/reading-queue; cat node_modules/.vite/lock; echo; (ss -ltnp 2>/dev/null | grep 4173); ps aux | grep -c "[v]ite preview"; python3 -c "
import json;M=json.load(open('/work/handoff/scripts/muts.json'));json.dump(M[2:19],open('/work/handoff/scripts/m2.json','w'))"; timeout 590 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m2.json; git status --short
````
<details><summary>result, 2004 chars</summary>

````
cat: node_modules/.vite/lock: Is a directory

0
ADD-01 end-of-unread(before read) SURVIVED 
ADD-02 focus-first-invalid caught ['e2e/add.spec.ts:35:1 › ADD-02: an empty form shows all three messages at their inputs', 'e2e/add.spec.ts:50:1 › ADD-02: bad link and minutes are rejected, then a corrected resubmit adds']
ADD-02 values-stay caught ['e2e/add.spec.ts:50:1 › ADD-02: bad link and minutes are rejected, then a corrected resubmit adds']
ADD-03 read-entries-count SURVIVED 
ADD-03 hidden-entries-count SURVIVED 
ADD-03 checked-with-other-fields caught ['e2e/add.spec.ts:80:1 › ADD-03: the same article is refused at the Link field']
QUEUE-02 position-in-shown-list SURVIVED 
QUEUE-02 saved caught ['e2e/read.spec.ts:12:1 › QUEUE-02: toggling reorders, keeps focus, updates the summary and is saved', 'e2e/read.spec.ts:43:1 › QUEUE-02: an entry leaving the view hands focus on']
QUEUE-03 removal-saved SURVIVED 
QUEUE-03 toggle-saved SURVIVED 
QUEUE-05 whatever-filter SURVIVED 
QUEUE-05 hours-boundary caught ['e2e/queue.spec.ts:148:1 › QUEUE-05: the summary follows every add']
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.


QUEUE-06 no-dup-history caught []
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.


QUEUE-06 all-removes-param caught []
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.


QUEUE-07 unknown-is-all caught []
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.


QUEUE-07 popstate caught []
Error: http://localhost:4173 is already used, make sure that nothing is running on the port/url or set reuseExistingServer:true in config.webServer.


REMOVE-01 undo-focused caught []
````
</details>

After some runs the preview server is still holding port 4173, so the next run fails to start. I'll make the script wait for the port and retry those cases.


**14. Bash** 
````
cd /work/reading-queue; (curl -s -o /dev/null -w '%{http_code}\n' http://localhost:4173); ps -eo pid,ppid,lstart,args | grep -E "[v]ite|[p]laywright|[n]pm"
````
<details><summary>result, 2142 chars</summary>

````
200
    196       1 Tue Dec 22 12:44:17 2026 [vitest-watchdog] <defunct>
    330       1 Tue Dec 22 12:44:20 2026 [npm run preview] <defunct>
   2194       1 Tue Dec 22 12:46:07 2026 [npm run preview] <defunct>
   2610       1 Tue Dec 22 12:46:24 2026 [npm run preview] <defunct>
   3025       1 Tue Dec 22 12:46:32 2026 [npm run preview] <defunct>
   3422       1 Tue Dec 22 12:46:45 2026 [npm run preview] <defunct>
   3918       1 Tue Dec 22 12:47:11 2026 [npm run preview] <defunct>
   4218       1 Tue Dec 22 12:47:20 2026 [npm run preview] <defunct>
   4517       1 Tue Dec 22 12:47:35 2026 [npm run preview] <defunct>
   5050       1 Tue Dec 22 12:48:22 2026 [npm run preview] <defunct>
   5584       1 Tue Dec 22 12:49:09 2026 [npm run preview] <defunct>
   5977       1 Tue Dec 22 12:49:24 2026 [npm run preview] <defunct>
   6370       1 Tue Dec 22 12:49:38 2026 [npm run preview] <defunct>
   6667       1 Tue Dec 22 12:49:50 2026 [npm run preview] <defunct>
   6985       1 Tue Dec 22 12:50:02 2026 [npm run preview] <defunct>
   7507       1 Tue Dec 22 12:50:17 2026 [npm run preview] <defunct>
   7927       1 Tue Dec 22 12:50:29 2026 [npm run preview] <defunct>
   9321       1 Tue Dec 22 12:51:08 2026 [npm run preview] <defunct>
   9571       1 Tue Dec 22 12:51:14 2026 [npm run preview] <defunct>
   9833       1 Tue Dec 22 12:51:23 2026 [npm run preview] <defunct>
  10083       1 Tue Dec 22 12:51:29 2026 [npm run preview] <defunct>
  10456       1 Tue Dec 22 12:51:47 2026 [npm run preview] <defunct>
  10730       1 Tue Dec 22 12:51:59 2026 [npm run preview] <defunct>
  10980       1 Tue Dec 22 12:52:04 2026 [npm run preview] <defunct>
  11224       1 Tue Dec 22 12:52:10 2026 [npm run preview] <defunct>
  11474       1 Tue Dec 22 12:52:21 2026 [npm run preview] <defunct>
  12133       1 Tue Dec 22 12:52:41 2026 [npm run preview] <defunct>
  12405       1 Tue Dec 22 12:52:49 2026 [npm run preview] <defunct>
  12677       1 Tue Dec 22 12:52:57 2026 [npm run preview] <defunct>
  12870       1 Tue Dec 22 12:53:02 2026 [vitest-watchdog] <defunct>
  12977       1 Tue Dec 22 12:53:05 2026 [npm run preview] <defunct>
````
</details>

**15. Bash** 
````
curl -s -i http://localhost:4173 | head -20; which ss lsof fuser; grep -i ':104D' /proc/net/tcp /proc/net/tcp6; for p in /proc/[0-9]*; do ls -l $p/fd 2>/dev/null | grep -q socket && echo "${p#/proc/} $(tr '\0' ' ' < $p/cmdline | cut -c1-150) cwd=$(readlink $p/cwd)"; done
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
/usr/bin/lsof
/usr/bin/fuser
/proc/net/tcp:  10: 0100007F:104D 0100007F:8DB0 06 00000000:00000000 03:000012AE 00000000     0        0 0 3 000000000248ba8a                                      
/proc/net/tcp:  17: 0100007F:104D 0100007F:DADE 06 00000000:00000000 03:00000DA8 00000000     0        0 0 3 00000000ab60fedf                                      
/proc/net/tcp:  19: 0100007F:104D 0100007F:9C38 06 00000000:00000000 03:00000364 00000000     0        0 0 3 0000000041a34a16                                      
/proc/net/tcp:  20: 0100007F:104D 0100007F:EC00 06 00000000:00000000 03:00000834 00000000     0        0 0 3 00000000d109ba34                                      
/proc/net/tcp:  21: 0100007F:104D 0100007F:9BC2 06 00000000:00000000 03:00000000 00000000     0        0 0 3 0000000081a70b75                                      
/proc/net/tcp:  22: 0100007F:104D 0100007F:9C3C 06 00000000:00000000 03:00000364 00000000     0        0 0 3 000000005308c30e                                      
/proc/net/tcp:  28: 0100007F:104D 0100007F:EC0E 06 00000000:00000000 03:00000834 00000000     0        0 0 3 00000000b90c763f                                      
/proc/net/tcp:  29: 0100007F:104D 0100007F:DAE4 06 00000000:00000000 03:00000DA8 00000000     0        0 0 3 0000000036b5a6b8                                      
/proc/net/tcp:  59: 0100007F:8D9A 0100007F:104D 06 00000000:00000000 03:0000125A 00000000     0        0 0 3 000000006518aaa4                                      
/proc/net/tcp:  60: 0100007F:8D9C 0100007F:104D 06 00000000:00000000 03:0000125A 00000000     0        0 0 3 000000005d5ab8a7                                      
/proc/net/tcp:  61: 0100007F:8DC4 0100007F:104D 06 00000000:00000000 03:000013F6 00000000     0        0 0 3 00000000c3d98c0e                                      
/proc/net/tcp:  62: 0100007F:8DD4 0100007F:104D 06 00000000:00000000 03:000013F6 00000000     0        0 0 3 0000000004467952                                      
/proc/net/tcp:  63: 0100007F:8DE4 0100007F:104D 06 00000000:00000000 03:0000132B 00000000     0        0 0 3 00000000db68bb22                                      
/proc/net/tcp:  64: 0100007F:8DE8 0100007F:104D 06 00000000:00000000 03:000013AE 00000000     0        0 0 3 000000009c1a002c                                      
/proc/net/tcp:  65: 0100007F:8DF8 0100007F:104D 06 00000000:00000000 03:00001424 00000000     0        0 0 3 00000000e43cc004                                      
... [7539 more characters]
````
</details>

Those were port collisions: a preview server from the previous run was still shutting down. I'll make the script wait for the port to free, then rerun the five cases that never ran.


**16. Bash** 
````
cd /work/reading-queue; python3 - <<'EOF'
p='/work/handoff/scripts/mutate.py'
s=open(p).read()
s=s.replace("    open(p,'w').write(s.replace(old,new))\n","""    for _ in range(120):
        if socket.socket().connect_ex(('127.0.0.1',4173)): break
        time.sleep(0.5)
    else: print(name,'PORT-BUSY'); continue
    open(p,'w').write(s.replace(old,new))
""").replace("import subprocess, sys, json, re","import subprocess, sys, json, re, socket, time")
open(p,'w').write(s)
M=json.load(open('/work/handoff/scripts/muts.json')) if False else None
EOF
python3 -c "
import json;M=json.load(open('/work/handoff/scripts/muts.json'));json.dump(M[14:19],open('/work/handoff/scripts/m2.json','w'))"; timeout 590 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m2.json; git status --short
````
<details><summary>result, 713 chars</summary>

````
QUEUE-06 no-dup-history caught ['e2e/filter.spec.ts:51:1 › QUEUE-06: pressing the current filter adds no history entry']
QUEUE-06 all-removes-param caught ['e2e/filter.spec.ts:33:1 › QUEUE-06: each button shows its entries, keeps focus and sets the address']
QUEUE-07 unknown-is-all caught ['e2e/filter.spec.ts:82:1 › QUEUE-07: reload and direct load take the filter from the address']
QUEUE-07 popstate caught ['e2e/filter.spec.ts:113:1 › QUEUE-07: back hiding the focused entry moves focus to the pressed filter', 'e2e/filter.spec.ts:98:1 › QUEUE-07: back and forward follow the address']
REMOVE-01 undo-focused caught ['e2e/remove.spec.ts:18:1 › REMOVE-01: removes at once, offers a focused Undo and is saved']
````
</details>

**17. Bash** 
````
cd /work/reading-queue; python3 - <<'EOF'
import json
M=json.load(open('/work/handoff/scripts/muts.json'))
s={"ADD-01 errors-cleared","ADD-01 filter-unchanged","ADD-01 end-of-unread(before read)","ADD-03 read-entries-count","ADD-03 hidden-entries-count","QUEUE-02 position-in-shown-list","QUEUE-03 removal-saved","QUEUE-03 toggle-saved","QUEUE-05 whatever-filter","REMOVE-03 position-in-shown-list","LOOK-01 visited-contrast","DEC-UI order"}
full="npx vitest run && npx playwright test"
json.dump([[n,f,o,w,full] for n,f,o,w,c in M if n in s],open('/work/handoff/scripts/full.json','w'))
V='src/domain/'
u=lambda f:f"npx vitest run {f}"
N=[
["DEC-STORE unique-readSeq","src/storage.ts","if (readSeqs.has(entry.readSeq)) return null","",u('src/storage.test.ts')],
["DEC-STORE id-below-nextSeq","src/storage.ts","|| id >= nextSeq","|| id > nextSeq",u('src/storage.test.ts')],
["DEC-STORE nextSeq-safe-int","src/storage.ts","!isPositiveInteger(nextSeq) ||","typeof nextSeq !== 'number' || nextSeq < 1 ||",u('src/storage.test.ts')],
["DEC-IDENT password","src/domain/identity.ts","${password}@","@",u('src/domain/identity.test.ts')],
["DEC-FIELDS safe-int",V+"fields.ts","!Number.isSafeInteger(minutes) || ","",u(V+'fields.test.ts')],
["DOM-QUEUE no-reuse",V+"queue.ts","return { nextSeq: state.nextSeq, entries: state.entries.filter","return { nextSeq: state.entries.length, entries: state.entries.filter",u(V+'queue.test.ts')],
["DEC-UNDO role-status-always","src/UndoArea.tsx",'<div role="status">','<div role={offer ? "status" : undefined}>','npx playwright test -g "REMOVE-"'],
["DEC-UNDO re-add-drops","src/App.tsx","    if (offer && isSameArticle(offer.entry.url, article.url)) setOffer(null)\n","    if (offer && offer.entry.url === article.url) setOffer(null)\n",'npx playwright test -g "REMOVE-"'],
["ADD-02 messages-stay","src/AddForm.tsx","setValues({ ...values, [name]: event.target.value })}","{ setValues({ ...values, [name]: event.target.value }); setErrors({}) }}","npx playwright test -g 'ADD-02:'"],
["LOOK-01 outline-contrast","src/styles.css","outline: 2px solid var(--accent);","outline: 2px solid #dddddd;","npx playwright test -g 'LOOK-01:'"],
]
json.dump(N,open('/work/handoff/scripts/more.json','w'))
EOF
timeout 290 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/more.json; timeout 290 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/full.json; git status --short
grep -rnE "from .react|localStorage|document\.|window\." src/domain --include=*.ts --exclude=*.test.ts; echo grep=$?; for i in ADD-01 ADD-02 ADD-03 QUEUE-0{1..7} REMOVE-0{1..3} KEY-01 LOOK-01; do echo "$i $(npx playwright test --list -g "$i:" | tail -1)"; done; npm run build >/dev/null && test -f dist/index.html && echo built
````
<details><summary>result, 12400 chars</summary>

````
 RUN  v5.1.2 /work/reading-queue

 ❯ src/storage.test.ts (28 tests | 1 failed) 25ms
   ❯ storage (28)
     × treats a duplicate readSeq as damaged 12ms

 Test Files  1 failed (1)
      Tests  1 failed | 27 passed (28)
   Start at  12:55:05
   Duration  390ms (transform 59%, tests 19%, import 19%, worker 2%)


⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/storage.test.ts > storage > treats a duplicate readSeq as damaged
AssertionError: expected { nextSeq: 4, entries: [ …(2) ] } to be null

- Expected:
null

+ Received:
{
  "entries": [
    {
      "id": 1,
      "minutes": 3,
      "readSeq": 3,
      "title": "A",
      "url": "https://x.test/a",
    },
    {
      "id": 2,
      "minutes": 4,
      "readSeq": 3,
      "title": "B",
      "url": "https://x.test/b",
    },
  ],
  "nextSeq": 4,
}

 ❯ src/storage.test.ts:75:46
     73|     ['the same article twice', withEntry({ url: 'https://x.test/b/#x' …
     74|   ])('treats %s as damaged', (_name, data) => {
     75|     expect(parseQueue(JSON.stringify(data))).toBeNull()
       |                                              ^
     76|   })
     77|

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


DEC-STORE unique-readSeq caught []

 RUN  v5.1.2 /work/reading-queue

 ❯ src/storage.test.ts (28 tests | 1 failed) 13ms
   ❯ storage (28)
     × treats id not below nextSeq as damaged 5ms

 Test Files  1 failed (1)
      Tests  1 failed | 27 passed (28)
   Start at  12:55:06
   Duration  451ms (transform 66%, import 14%, tests 13%, worker 7%)


⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/storage.test.ts > storage > treats id not below nextSeq as damaged
AssertionError: expected { nextSeq: 4, entries: [ …(2) ] } to be null

- Expected:
null

+ Received:
{
  "entries": [
    {
      "id": 2,
      "minutes": 4,
      "readSeq": 3,
      "title": "B",
      "url": "https://x.test/b",
    },
    {
      "id": 4,
      "minutes": 3,
      "readSeq": null,
      "title": "A",
      "url": "https://x.test/a",
    },
  ],
  "nextSeq": 4,
}

 ❯ src/storage.test.ts:75:46
     73|     ['the same article twice', withEntry({ url: 'https://x.test/b/#x' …
     74|   ])('treats %s as damaged', (_name, data) => {
     75|     expect(parseQueue(JSON.stringify(data))).toBeNull()
       |                                              ^
     76|   })
     77|

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


DEC-STORE id-below-nextSeq caught []

 RUN  v5.1.2 /work/reading-queue

 ❯ src/storage.test.ts (28 tests | 1 failed) 14ms
   ❯ storage (28)
     × treats nextSeq 
... [9900 more characters]
````
</details>

**18. Bash** 
````
cd /work/reading-queue; git checkout src/App.tsx; git status --short; python3 - <<'EOF'
import json
F=json.load(open('/work/handoff/scripts/full.json'))
json.dump([F[-1],["DEC-UNDO re-add-drops","src/App.tsx","isSameArticle(offer.entry.url, article.url)) setOffer","isSameArticle(offer.entry.url, article.url) && offer.entry.url === article.url) setOffer",'npx playwright test -g "REMOVE-"']],open('/work/handoff/scripts/m3.json','w'))
EOF
timeout 500 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m3.json; git status --short
````
<details><summary>result, 84 chars</summary>

````
Updated 1 path from the index
DEC-UI order PORT-BUSY
DEC-UNDO re-add-drops PORT-BUSY
````
</details>

The killed run left its preview server on port 4173. I'll find that process and stop it, since it's mine.


**19. Bash** 
````
lsof -nP -iTCP:4173 -sTCP:LISTEN; for p in $(lsof -t -nP -iTCP:4173 -sTCP:LISTEN); do echo "$p $(readlink /proc/$p/cwd) $(tr '\0' ' ' </proc/$p/cmdline)"; done
````
<details><summary>result, 239 chars</summary>

````
COMMAND   PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
node    31913 root   21u  IPv4 928146      0t0  TCP 127.0.0.1:4173 (LISTEN)
31913 /work/reading-queue node /work/reading-queue/node_modules/.bin/vite preview --port 4173 --strictPort
````
</details>

**20. Bash** 
````
cd /work/reading-queue; kill 31913; sleep 1; timeout 500 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m3.json; git status --short; lsof -t -iTCP:4173 -sTCP:LISTEN
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
DEC-UI order SURVIVED 
DEC-UNDO re-add-drops caught ['e2e/remove.spec.ts:100:1 › REMOVE-02: adding the removed article again drops the offer']
````
</details>

The DEC-UI order swap survives all 45 e2e tests. Port collisions also showed up after ordinary runs, so I'll check whether a passing test run really leaves its server behind.


**21. Bash** 
````
cd /work/reading-queue; npx playwright test -g 'ADD-01:' 2>&1 | tail -3; for d in 0 5 20 30; do sleep $d; echo "+${d}s listener: $(lsof -t -iTCP:4173 -sTCP:LISTEN | tr '\n' ' ')"; done
````
<details><summary>result, 209 chars</summary>

````
  ✓  1 [chromium] › e2e/add.spec.ts:8:1 › ADD-01: adds with Enter in any field and with the button, after earlier entries (667ms)

  1 passed (3.5s)
+0s listener: 
+5s listener: 
+20s listener: 
+30s listener:
````
</details>

**22. Bash** 
````
cd /work/reading-queue; cat > e2e/zz_probe.spec.ts <<'EOF'
import { expect, test } from '@playwright/test'
import { addAll, checkbox, remove, removeButton, toggle } from './helpers'

async function setUp(page: import('@playwright/test').Page) {
  await page.goto('/?show=unread')
  await addAll(page, 'a', 'b', 'c', 'd', 'e')
  await toggle(page, 'a') // hidden now: shown position differs from stored index
}
test('probe toggle', async ({ page }) => {
  await setUp(page)
  await toggle(page, 'c')
  await expect(checkbox(page, 'd')).toBeFocused()
})
test('probe expiry', async ({ page }) => {
  await page.clock.install({ time: 0 })
  await setUp(page)
  await page.clock.pauseAt(60_000)
  await remove(page, 'c')
  await page.clock.runFor(5100)
  await expect(removeButton(page, 'd')).toBeFocused()
})
EOF
cat > /work/handoff/scripts/gen4.py <<'EOF'
import json
M=json.load(open('/work/handoff/scripts/muts.json'))
P="npx playwright test e2e/zz_probe.spec.ts"
N=[[n+' [probe]',f,o,w,P] for n,f,o,w,c in M if n in ('QUEUE-02 position-in-shown-list','REMOVE-03 position-in-shown-list')]
N.append(["FND-APP type-check-in-build","package.json",'"build": "tsc -p tsconfig.json && tsc -p tsconfig.node.json && vite build"','"build": "vite build"',"npm ci && npm run build && test -f dist/index.html"])
json.dump(N,open('/work/handoff/scripts/m4.json','w'))
EOF
python3 /work/handoff/scripts/gen4.py; npx playwright test e2e/zz_probe.spec.ts 2>&1 | tail -4; timeout 400 python3 /work/handoff/scripts/mutate.py /work/handoff/scripts/m4.json; rm e2e/zz_probe.spec.ts; git status --short; lsof -t -iTCP:4173 -sTCP:LISTEN
````
<details><summary>result (error), 386 chars</summary>

````
Exit code 1
  ✓  1 [chromium] › e2e/zz_probe.spec.ts:9:1 › probe toggle (1.9s)
  ✓  2 [chromium] › e2e/zz_probe.spec.ts:14:1 › probe expiry (1.9s)

  2 passed (8.4s)
QUEUE-02 position-in-shown-list [probe] caught ['e2e/zz_probe.spec.ts:9:1 › probe toggle']
REMOVE-03 position-in-shown-list [probe] caught ['e2e/zz_probe.spec.ts:14:1 › probe expiry']
FND-APP type-check-in-build SURVIVED
````
</details>

**23. Bash** 
````
cd /work/reading-queue; grep -n "const position\|focusTargets.pressedFilter$\|focusNext.current = focusTargets.pressedFilter\|setErrors({})\|undoMilliseconds = " src/App.tsx src/AddForm.tsx; grep -n -- "--visited\|a:visited" src/styles.css; grep -n "FilterButtons current\|data-testid\|<UndoArea" src/App.tsx; grep -n '"build"' package.json
rm -rf node_modules dist test-results playwright-report
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major** Skill, mutation check: it says the verification "must fail", not that it must fail for the property. My script counted any non-zero exit as caught; 19 runs were really "port 4173 is already used" (a preview server still up) and one a type error. Wanted: the skill to require a named failing test for a "caught". Did: waited for the port, printed the output, reran.
- **minor** Skill, mutation check: no safe way to restore is suggested. A shell timeout killed my script mid-mutation, leaving src/App.tsx mutated and a preview server running. Restored with git checkout and killed my server.
- **minor** Skill, before/after check: the range starts at a graph-only commit, so "revert the sources, keep the tests" leaves no app and fails trivially. Wanted a note for greenfield ranges. Did: relied on mutation checks.
- **minor** Skill, context step: no graph file changed, so `ursus affected` had nothing to run on. Touched ids came only from the two `Spec:` trailers.
- **minor** Skill, verdict: it does not say whether weak-verification findings alone make a change incoherent. Did: gave "coherent" (code matches the nodes) and listed them as non-blocking.
- **minor** Skill, weak-verification: judging each node's own command flags properties that another node's test protects. Did: reran survivors on the whole suite and reported the two groups separately.
EOF
git status --short --ignored
````
<details><summary>result, 901 chars</summary>

````
src/App.tsx:25:const undoMilliseconds = 5000
src/App.tsx:56:    const position = shown.findIndex(({ id }) => id === entry.id)
src/App.tsx:60:    focusNext.current = target ? focusTargets.checkbox(target.id) : focusTargets.pressedFilter
src/App.tsx:65:    const position = shown.findIndex(({ id }) => id === entry.id)
src/App.tsx:74:    focusNext.current = visible ? focusTargets.remove(entry.id) : focusTargets.pressedFilter
src/App.tsx:108:      focusNext.current = focusTargets.pressedFilter
src/AddForm.tsx:40:    setErrors({})
13:  --visited: #6a1b9a;
25:    --visited: #d7aefb;
74:a:visited {
75:  color: var(--visited);
125:      <p data-testid="summary">{summaryText(queue.entries)}</p>
126:      <FilterButtons current={filter} onChoose={choose} />
127:      <UndoArea offer={offer} onUndo={undo} />
9:    "build": "tsc -p tsconfig.json && tsc -p tsconfig.node.json && vite build",
!! .claude/
````
</details>

**Verdict: coherent.** I found no place where the code in a7755fd and 73ef2b7 contradicts a node. Several verifications are weaker than their nodes, and one behaviour is in no node. I wouldn't block on these.

No graph files changed in the range, so I reviewed the nodes named in the two `Spec:` trailers, and `ursus affected` had nothing to run on. `ursus check --strict` and `ursus lint` are clean, all 78 unit and 45 browser tests pass, and each behaviour's test filter selects at least one test.

**Not protected by any test I ran against it**

| Node | Kind | Where | Evidence |
|---|---|---|---|
| QUEUE-02 | weak-verification | `src/App.tsx:56` | The node says focus goes to the same position **in the shown list**. Using the position in `queue.entries` instead passes all unit and browser tests. |
| REMOVE-03 | weak-verification | `src/App.tsx:65` | Same swap for focus after the Undo offer expires; all tests pass. |
| LOOK-01 | weak-verification | `src/styles.css:13` | The node requires 4.5:1 contrast for visited links. With `--visited: #dddddd` in the light scheme, all tests pass. |
| DEC-UI | weak-verification | `src/App.tsx:125-127` | The node fixes the order: summary, filter, undo area. Reversing those three passes all 45 browser tests, which are its verification. |
| FND-APP | weak-verification | `package.json:9` | The node says a type error fails the build. With `build` reduced to `vite build`, its verification still passes. |

For QUEUE-02 and REMOVE-03, a temporary test showed the fix. Under `?show=unread`, add a–e, mark `a` read, then toggle or remove `c`; focus should land on `d`. It passed on the real code and failed on each swapped version.

**Missed by the node's own verification, but caught by other tests**

| Node | What its verification misses | Caught by |
|---|---|---|
| ADD-01 | errors cleared (`src/AddForm.tsx:40`); filter unchanged; new entry goes before read ones | ADD-02; QUEUE-06 and QUEUE-02; unit tests |
| ADD-03 | read entries and filtered-out entries count as duplicates | unit test; QUEUE-06 |
| QUEUE-03 | removals and read-state changes are saved | REMOVE-01; QUEUE-02 and others |
| QUEUE-05 | summary ignores the filter | QUEUE-06 |

**Missing from the spec**

| Node | Kind | Where | Evidence |
|---|---|---|---|
| QUEUE-07 | missing-node | `src/App.tsx:105-109` | If Back or Forward hides the focused entry, focus moves to the pressed filter button. A test titled `QUEUE-07:` asserts this, but neither QUEUE-07 nor POL-A11Y says where focus should go. |

**For you to decide:** should QUEUE-07 state that focus rule? The commit message suggests the alternative of keeping the same list position. If you keep the current behaviour, add one sentence to QUEUE-07 with `ursus-author`.

**Limits of this check**
- The usual before/after test tells nothing here: the base commit has no app, so every verification fails without these commits.
- I mutated the main stated properties, not every clause of every node.
- DEC-STACK's verification is prose; I only read `package.json` against it.

I restored every temporary edit, including one left behind when a timeout killed my script, and removed the probe test and build output. The work log is in `/work/handoff/worklog.md`.
