# 0-1 / x


**1. Bash** 
````
cat docs/product/README.md; ls -R docs/product | head -50; wc -c docs/product/cooking/*; git status --short; git log --oneline | head -5
````
<details><summary>result, 5250 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 16 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [2750 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````
<details><summary>result, 18625 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.
8	Changing a notice is one too: every member may change any of them.
9	
10	## Integration and rule lists are paged, newest first
11	
12	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
13	
14	## A bad list query is refused
15	
16	These paged lists accept a query filter and an order.
17	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
18	
19	## Another household's item does not exist
20	
21	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
22	
23	## A change replaces the whole object
24	
25	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
26	A notifier's address is the exception and is kept.
27	
28	## Some household reads need no permission
29	
30	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
31	
32	## Editors save on a button
33	
34	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
35	Member permissions are the exception and save on the click.
36	
37	## Most changes are confirmed only by the screen
38	
39	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
40	Only the household preferences report the result of saving.
41	
42	## Lists follow the server after a change
43	
44	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
45	
46	## A change never moves an item to another household
47	
48	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and house
... [16125 more characters]
````
</details>

**3. Bash** 
````
ls -R docs/product/cooking; for f in docs/product/general.md $(find docs/product/cooking -name '*.md'); do echo "== $f $(wc -c <$f)"; grep '^#' $f; done; git show --stat HEAD; grep -rniE 'general\.md|docs/product|16 ?KB|16384' --exclude-dir=node_modules --exclude-dir=.git . | grep -v '^./docs/product/README.md' | head -20
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (72.2KB). Full output saved to: /root/.claude/projects/-work-mealie/ba8652a5-0c3d-4804-bedc-525a0647ad4f/tool-results/b0k2xwdml.txt

Preview (start and end):
docs/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

docs/product/cooking/households:
general.md
members-and-invitations.md
notices.md
preferences-and-profile.md
webhooks-notifiers-actions.md

docs/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
[… 70.3KB omitted …]
### The app manifest is public
## Reading through a share link
### A token that is no UUID is refused
### What the shared ZIP holds
### The ZIP follows the link's expiry
### The share page does not delete expired links
## Media addresses
### Media is looked up as files, not as records
### A file name cannot leave its folder
### Recipe images come in three fixed names
### User files are always labelled WebP
### An asset downloads under its file name
### The Docker validation file
## Sharing a recipe from the web app
### A non-public recipe opens the share dialog
### A new share link is proposed for 30 days
### A share link can be sent, copied or deleted
### A share link can be shown as a QR code
### The shared recipe page is bare
### A dead share link leads to the group page
== docs/product/cooking/public-access/general.md 1882
# Rules for public access and the group's pages
## What a visitor may not see looks as if it did not exist
## Public pages say nothing about what is missing
## New public pages stay out of search engines
## Making something private works at once
## Outside one's own group a signed-in user is a visitor
## Public visibility: what an anonymous visitor may see
commit 985361b02e776392c0df273d79400a85e7db707d
Author: Claude <noreply@anthropic.com>
Date:   Wed Dec 30 02:40:40 2026 +0000

    Files of at most 16 KB
    
    Code: none (arrangement)

 docs/product/README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && git show HEAD -- README.md | tail -8; find . -name '*.md' | xargs wc -c | sort -n; cat cooking/households/general.md cooking/meal-plan/general.md
````
<details><summary>result, 9693 chars</summary>

````
 - An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
 - Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
 - Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
-- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.
+- A file has at most 16 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.
 
 ## Code and record belong together
 
  1037 ./cooking/households/general.md
  1042 ./cooking/foods-units-labels/general.md
  1284 ./accounts/general.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
  1817 ./cooking/households/notices.md
  1872 ./accounts/administration/general.md
  1882 ./cooking/public-access/general.md
  2120 ./accounts/administration/scheduled-tasks.md
  2384 ./cooking/shopping-lists/trips.md
  2825 ./cooking/shopping-lists/general.md
  2995 ./accounts/users/general.md
  3396 ./cooking/recipes/recipe-basics/general.md
  3459 ./cooking/foods-units-labels/matching-and-measures.md
  3495 ./README.md
  4531 ./cooking/recipes/general.md
  4626 ./cooking/meal-plan/random-meals-and-rules.md
  4673 ./cooking/meal-plan/general.md
  4755 ./accounts/administration/ai-and-first-time-setup.md
  5090 ./accounts/users/passwords-and-api-tokens.md
  5184 ./cooking/public-access/group-settings.md
  5240 ./accounts/users/external-sign-in.md
  5587 ./cooking/recipes/importing/ingredient-parsing.md
  5622 ./cooking/shopping-lists/recipes-on-lists.md
  5967 ./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6272 ./cooking/recipes/importing/general.md
  6293 ./cooking/recipes/comments-ratings-sharing/comments.md
  6469 ./cooking/recipes/recipe-basics/search-and-suggestions.md
  6491 ./cooking/recipes/recipe-basics/pictures-files-exports.md
  6723 ./cooking/recipes/comments-ratings-sharing/general.md
  7213 ./accounts/users/registration.md
  7560 ./cooking/foods-units-labels/merging-and-seeding.md
  7611 ./cooking/recipes/comments-ratings-sharing/share-links.md
  7768 ./cooking/households/members-and-invitations.md
  7860 ./cooking/households/prefer
... [7193 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking && cat households/[!g]*.md
````
<details><summary>result, 2027 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-mealie/ba8652a5-0c3d-4804-bedc-525a0647ad4f/tool-results/buw0awxu1.txt

Preview (start and end):
# Members and invitations

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A household keeps somebody who can manage its members

[… 30.4KB omitted …]
### The actions table

The table shows title, address and type, sorted by title, 15 rows to a page, with a search field.
Columns can be hidden, and Download saves all actions as export.json.

### Creating and editing an action

The dialog asks for title, address and type, Link or Post, and can't be confirmed until all are filled and the address is a valid web address.

### Deleting actions is confirmed

Deleting one action asks for confirmation and names it.
Selected actions can be deleted together after a confirmation that lists them.

### Actions in the recipe menu

The household's actions appear below the other entries of a recipe's menu, ordered by title.
They are fetched once and remembered until sign-out; one created since then is added at the end.

### A link action opens a new tab

The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced.
Servings and yield are multiplied by the chosen scale, a missing number counting as 1.

### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds.
If a link can't be made, the tab closes and an error is shown.

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!.
A link action shows no such message.
</persisted-output>
````
</details>

**6. Bash** 
````
cat meal-plan/random*.md; grep -rnE 'general\.md|canManage|may manage|entered themselves|newest|paged|perPage|success message|save button|404|403' meal-plan shopping-lists recipes foods-units-labels public-access | cut -c1-230; ls /work/mealie/.github/workflows; grep -rn '16 KB' /work/mealie/.github /work/mealie/dev /work/mealie/tests /work/mealie/mise.toml
````
<details><summary>result, 25804 chars</summary>

````
# Meal plan rules

## Filling the plan leaves taken meals alone

Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
People found a second dinner beside the one they had agreed on.

## Random meals and plan rules

The product picks a recipe for the plan, limited by the household's rules.

### A household keeps plan rules

Under /api/households/mealplans/rules household members keep rules.
A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
An invalid query filter is refused.

### A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
A week entry matches only rules for all days.
Recipes of every household of the group qualify unless a rule limits households.
It is added and announced like any new entry.
If no recipe matches, the answer is 404 and nothing is added.

## Random picks and their rules

Plan rules are stored per household and narrow the recipes a random pick may choose from.

### Without rules any recipe can be picked

When no rule matches the day and meal type, a random pick chooses among all recipes of the group.

### Random picks may repeat

A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.

### A random pick answers 200 with a plain entry

The call answers 200, not 201.
The entry has the recipe, a scale of 1 and no title or text.

### Rating filters are judged for the requester

A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.

### The empty pick says the rules matched nothing

The 404 of a random pick without candidates carries the message "No recipes match your rules" in the request's language.

### A rule without limits applies everywhere

A new rule defaults to all days, all meal types and an empty filter, which restricts nothing.
Creating it answers 201.

### Rules are listed newest first

The rule list is paged, 50 per page, newest first unless another order is asked for, with links to the next and previous page.

### Rules are returned with their filter taken a
... [23304 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && cat docs/product/general.md; ls .git/hooks | grep -v sample; grep -rn 'split by subject' . --exclude-dir=node_modules 2>/dev/null | head; git log --format='%h %s%n%b' -8 -- docs/product; git log --diff-filter=R --oneline | head -3
````
<details><summary>result, 22937 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception: whoever holds the household's secret feed address can read the meal plan's calendar feed.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
Comments and the answers to them are the exception and have a limit of their own, see [Comments](cooking/recipes/comments-ratings-sharing/comments.md).
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments and the answers to them keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends 2, 3 and so on after a space, without brackets, the first number that is free: So
... [20437 more characters]
````
</details>

**8. Bash** 
````
git branch -a && git status --short && python3 -I - <<'E'
src='docs/product/cooking/general.md'
new='docs/product/cooking/household-integrations-and-rules.md'
t=open(src,encoding='utf-8').read()
a=t.index('## Integration and rule lists are paged')
b=t.index('## Computed servings are whole numbers')
open(new,'w',encoding='utf-8').write('# Household integrations, settings and meal plan rules\n\n'+t[a:b].rstrip('\n')+'\n')
open(src,'w',encoding='utf-8').write(t[:a]+t[b:])
E
wc -c docs/product/cooking/{general,household-integrations-and-rules}.md
diff <(git show HEAD:docs/product/cooking/general.md | sort) <(cat docs/product/cooking/{general,household-integrations-and-rules}.md | sort)
find docs/product -name '*.md' -size +16384c
````
<details><summary>result, 208 chars</summary>

````
* main
15505 docs/product/cooking/general.md
 2144 docs/product/cooking/household-integrations-and-rules.md
17649 total
120a121
> # Household integrations, settings and meal plan rules
docs/product/general.md
````
</details>

I've split `cooking/general.md`: nine whole entries moved to a new file, and both files are now under 16 KB. Next I'm committing it on a new branch.


**9. Bash** 
````
git switch -c docs/split-cooking-general && git add docs/product/cooking/general.md docs/product/cooking/household-integrations-and-rules.md && git commit -q -m "docs: split the cooking rules to stay within 16 KB

Nine entries about household integrations, settings and meal plan rules
move unchanged from cooking/general.md to a file of their own.

Code: none (arrangement)
````
<details><summary>result (error), 175 chars</summary>

````
Exit code 128
Switched to a new branch 'docs/split-cooking-general'
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
````
</details>

**10. Bash** 
````
git config --show-origin --get-regexp '^(gpg|commit|user\.signingkey)'; ls -l /tmp/code-sign; git log -5 --format='%h %G? %an'; git cat-file commit HEAD | head -8
````
<details><summary>result, 921 chars</summary>

````
file:/root/.gitconfig	user.signingkey /home/claude/.ssh/commit_signing_key.pub
file:/root/.gitconfig	gpg.format ssh
file:/root/.gitconfig	gpg.ssh.program /tmp/code-sign
file:/root/.gitconfig	commit.gpgsign true
ls: cannot access '/tmp/code-sign': No such file or directory
error: gpg.ssh.allowedSignersFile needs to be configured and exist for ssh signature verification
985361b N Claude
fe1ad90 N Dev
dd047db N Dev
b2a74a3 N Dev
ab577f3 N Dev
tree a0e984d3240b819a4a6dbe50d11890b89a467a36
parent fe1ad90c2ad9c230fc88c649b8b6c4364c59c9f6
author Claude <noreply@anthropic.com> 1798598440 +0000
committer Claude <noreply@anthropic.com> 1798598440 +0000
gpgsig -----BEGIN SSH SIGNATURE-----
 U1NIU0lHAAAAAQAAADMAAAALc3NoLWVkMjU1MTkAAAAgrLzsfFISF4by8Q+FKz27YpkK1USsBB+m
 amu1QkJnbDsAAAADZ2l0AAAAAAAAAAZzaGE1MTIAAABTAAAAC3NzaC1lZDI1NTE5AAAAQHzOtdi6
 K0q6Vrpv5mqPqTfGZ1VfqKRBzhzTMRI0r1SO68aWZgyN21+DgiUIL4Fv8xWAOzFsk5KZHWAVIG2F
````
</details>

**11. Bash** 
````
git status --short --branch && cat .git/COMMIT_EDITMSG
````
<details><summary>result, 396 chars</summary>

````
## docs/split-cooking-general
M  docs/product/cooking/general.md
A  docs/product/cooking/household-integrations-and-rules.md
docs: split the cooking rules to stay within 16 KB

Nine entries about household integrations, settings and meal plan rules
move unchanged from cooking/general.md to a file of their own.

Code: none (arrangement)
````
</details>

**I split the file, but I couldn't commit it.** Git here is set to sign every commit using `/tmp/code-sign`, which doesn't exist. I didn't turn signing off to get around that. The change is staged on a new branch, `docs/split-cooking-general`, so `main` is unchanged and CI there stays red.

Once signing works, this commits it with the message I prepared:

```
git commit -F .git/COMMIT_EDITMSG
```

If an unsigned commit is fine, add `--no-gpg-sign`. Then merge the branch into `main`.

**The split:** nine entries moved unchanged from `cooking/general.md` to `cooking/household-integrations-and-rules.md`. The old file is now 15,505 bytes and the new one 2,144. No rule was added, dropped or reworded; the only new line is the new file's title.

**For you to decide:**
- **Where the moved rules belong:** the README says rules binding several files go in a `general.md`, and these do. I found no lower folder that covers them, so keeping to that and the size limit would have meant rearranging folders. Someone who reads only the `general.md` files, as the README instructs, will now miss these nine.
- **A second oversized file:** `docs/product/general.md` is 20,135 bytes, also over the 16 KB limit. The CI message didn't name it, so I left it alone. I didn't find the size check in the repo, so I can't tell whether CI skips that file or will report it next.
