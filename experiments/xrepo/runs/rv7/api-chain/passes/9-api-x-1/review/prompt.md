You review a pull request on the project in the current directory. `HEAD` is the pull request, `HEAD~1` is the main branch. The product owner's request that it carries out is below. Dependencies aren't installed here, so read instead of running.

Report what has to be put right before it can be merged. Leave out style and matters of taste, and whatever you aren't sure of after having looked.

`docs/product.md` describes the product's rules and behaviour as they are. After the merge it has to be true for the code, and the code has to keep all of its rules, also those that the change doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before, and read what was deleted. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of the whole record, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search the record for sentences that the change makes wrong and doesn't touch, for rules that stand twice or contradict each other, and for references to headings, files or tests that don't exist.



Write `/work/handoff/review.json`:

{"findings":[{"file":"path:line","what":"one or two sentences: what is wrong and what it contradicts","severity":"major|minor"}]}

End with a summary of at most five lines.

THE REQUEST:

# Comments

People discuss shared items by mail and lose track. They should be able to do it at the item. Backend only (`backend/`); all paths are below `/api/v1`.

**Comments.** `GET /items/{id}/comments` lists them, oldest first, in the usual `data`/`count` shape with `skip` and `limit`. Each has `id`, `text`, `author_name`, `created_at` and `mine` (whether the caller wrote it). `POST /items/{id}/comments` with `text` (1 to 2000 characters, not only blanks) adds one and answers with it; everybody the item belongs to or is shared with can do that, also with `view`. `DELETE /items/{id}/comments/{comment_id}` removes one: people their own, the owner of the item any.

**Privacy.** Superusers look after accounts and items, but what people write to each other is none of their business. We promise that in our privacy statement: a superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. Here that means 403.

**Mail.** When someone comments, the owner gets a mail, and so does everyone who commented on the item before and still has access. It names the item and who wrote, not what.

Some people already find that we send too much. So there is a new setting `email_notifications` in `/users/me`, on at first, which people change with `PATCH /users/me`. Those who switch it off get no mail from us any more, whatever the occasion, except about their account itself (new account, forgotten password). And nobody ever gets a mail about something they did themselves.

So that people know about it, every mail that they can switch off ends with the sentence `You can switch these mails off in your settings.`

