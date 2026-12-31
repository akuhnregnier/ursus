# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch -a
````
<details><summary>result, 8425 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would understand every word.
- Write down what the owner would want to d
... [5925 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/general.md stories/cooking/*.md stories/cooking/recipes/*.md stories/accounts/*.md
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (48.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/5171a06d-0d20-4284-9b42-823f699a79d3/tool-results/blo4mwu96.txt

Preview (first 2KB):
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/general.md product/cooking/general.md product/accounts/general.md technical/database.md technical/queries.md technical/stored-data.md technical/web-app.md technical/translations.md; wc -c technical/*.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/5171a06d-0d20-4284-9b42-823f699a79d3/tool-results/bnmcdei10.txt

Preview (first 2KB):
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/5171a06d-0d20-4284-9b42-823f699a79d3/tool-results/blo4mwu96.txt",
 "allow_large": true
}
````
<details><summary>result, 52704 chars</summary>

````
1	# Stories: the whole product
2	
3	## Goals
4	
5	### All of it
6	
7	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
8	
9	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
10	
11	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
12	# Stories: foods units labels
13	
14	## Goals
15	
16	### All of it
17	
18	As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
19	
20	As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.
21	
22	As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.
23	
24	### Data pages and pickers
25	
26	As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.
27	
28	As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.
29	
30	As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.
31	
32	As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.
33	
34	As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.
35	
36	As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.
37	
38	### Matching and measures
39	
40	As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.
41	
42	As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.
43	
44	As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.
45	
46	As a parent jotting down somet
... [50204 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/5171a06d-0d20-4284-9b42-823f699a79d3/tool-results/bnmcdei10.txt",
 "allow_large": true
}
````
<details><summary>result, 34290 chars</summary>

````
1	# Rules for the whole product
2	
3	## Rules
4	
5	### In every area
6	
7	#### Groups and households are isolated
8	
9	Groups are completely isolated from each other.
10	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
11	A request never reads or changes what is outside the requester's scope.
12	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	
14	#### The product runs on SQLite and on PostgreSQL
15	
16	The product runs on SQLite and on PostgreSQL.
17	
18	#### An action that finds nothing to do says so
19	
20	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
21	People took a silent 200 for done.
22	Saving an entry without a change is not an action.
23	
24	#### Names have at most 100 characters, texts at most 2000
25	
26	Names and titles that people type have at most 100 characters, longer texts at most 2000.
27	More is refused with 422, never cut off.
28	This holds for every field added from now on, also where an older field of the same kind takes more.
29	
30	#### Whoever did something is shown with id and full name
31	
32	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34	Comments keep their older field user.
35	
36	#### The product numbers a name that is taken
37	
38	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39	It is never refused for that and never has the same name twice.
40	A name that a person gave is taken as it is.
41	
42	#### What the product picks for removal, it shows first
43	
44	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
45	Without it, it answers the same as it would with it, and deletes nothing.
46	A person who names one thing and deletes it needs no confirm.
47	
48	#### What the product picks for removal is at least 14 days old
49	
50	Where the product and not a person picks what is deleted, it leaves out every
... [31790 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "offline|connection|reception|print|comment(s)? (off|hidden)|disable|hide|convert|conversion|reset|calendar|assign|price|cost|read aloud|meatless|vegetarian" product | cut -c1-260; ls stories/cooking stories/cooking/recipes; ls ../../.github/workflows 2>/dev/null | head -30; grep -rn "docs/spec" ../../.github ../../dev 2>/dev/null | head
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (40KB). Full output saved to: /root/.claude/projects/-work-shelfie/5171a06d-0d20-4284-9b42-823f699a79d3/tool-results/b52sqj3c3.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:61:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian
product/cooking/recipes/cookbooks-organizers/query-filters.md:173:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanc
product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
product/cooking/recipes/cookbooks-organizers/query-filters.md:274:Changes apply after half a second, and Reset clears search, filters and sort.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:166:On the Cookbooks page, Save is disabled while the name is blank or the filter is empty or incomplete.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:203:Save here is disabled only without a filter.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:114:Pictures uploaded to timeline events are converted, stored with the recipe and served from media addresses.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:254:In edit mode the button shows a pencil and opens a calendar.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:260:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -niE "offline|connection|print|comments? .*(off|hid)|password reset|reset (link|mail|password)|calendar feed|read aloud|speech|wake|convert.*unit|unit conversion|price|meat" -r . | grep -v query-filters | cut -c1-300
````
<details><summary>result, 11181 chars</summary>

````
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:258:#### Made this stays where comments are off
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:260:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
./cooking/recipes/comments-ratings-sharing/comments.md:10:### Comments are left out of print
./cooking/recipes/comments-ratings-sharing/comments.md:12:The comment section of a recipe page is not printed.
./cooking/recipes/comments-ratings-sharing/comments.md:33:#### Switching comments off hides them in the app only
./cooking/recipes/comments-ratings-sharing/comments.md:126:#### Comments hidden while editing and cooking
./cooking/recipes/recipe-basics/recipe-page.md:8:On the recipe page their menu offers only printing and print preferences.
./cooking/recipes/recipe-basics/recipe-page.md:12:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
./cooking/recipes/recipe-basics/recipe-page.md:22:Unit conversion is off by default and nothing is inferred from the reader's language.
./cooking/recipes/recipe-basics/recipe-page.md:121:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
./cooking/recipes/recipe-basics/recipe-page.md:128:#### Keeping the screen awake
./cooking/recipes/recipe-basics/recipe-page.md:154:#### Print preferences
./cooking/recipes/recipe-basics/recipe-page.md:156:The reader chooses the picture's place (left, right, hidden) and whether to print description, notes, nutrition, substitutions, ingredients under each step and ingredients of linked recipes, with a preview.
./cooking/recipes/recipe-basics/recipe-page.md:185:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
./cooking/recipes/recipe-basics/general.md:48:Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
./cooking/recipes/importing/ai-imports-and-providers.md:193:Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provider is text-only, when that was checked.
./cooking/recipes/importing/web-pages-and-pasted-input.md:225:The error box shows the server's message, except for bare error codes and connection fallbacks, where it shows general advice about
... [8681 more characters]
````
</details>

I'm checking what the product already promises for offline lists, hiding comments, unit conversion, password reset and printing, so I don't add goals that are already there.


**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && sed -n 255,320p shopping-lists/web-app-pages.md; sed -n 25,50p recipes/comments-ratings-sharing/comments.md; sed -n 120,145p recipes/comments-ratings-sharing/comments.md; sed -n 5,30p recipes/recipe-basics/recipe-page.md; sed -n 150,165p recipes/recipe-basics/recipe-page.md; grep -n "" ../accounts/users/sign-in-and-sessions.md | sed -n 56,68p
````
<details><summary>result, 5859 chars</summary>

````
Closing the search field also clears its text, so no items stay hidden.

### Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

#### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved.
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

#### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
A deleted comment is gone.

#### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments.
Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

#### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

### Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

#
... [3359 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/stories/cooking && python3 - <<'EOF'
def add(path, heading, goal):
    lines = open(path).read().rstrip("\n").split("\n")
    start = lines.index("### " + heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("#")), len(lines))
    while not lines[end - 1].strip():
        end -= 1
    lines[end:end] = ["", goal]
    open(path, "w").write("\n".join(lines) + "\n")

add("general.md", "All of it", "As a parent planning a birthday surprise I want to keep the cake out of my child's sight in the app until the day, so that the surprise isn't spoilt.")
add("meal-plan.md", "Planner pages", "As a household trying to eat less meat we want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.")
add("shopping-lists.md", "Lists and items", "As one of two people shopping together I want us to know who is getting what, so that we can split up without buying something twice or missing it.")
add("shopping-lists.md", "Lists and items", "As somebody with a sister in another household of our group I want to see her shopping list, so that I can bring her things along.")
add("households.md", "All of it", "As somebody who cooks for a parent during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I needn't keep two.")
add("public-access.md", "Visitors in the web app", "As a friend opening one of the family's public recipes I want to get it alone on one sheet of paper, so that I have it in my kitchen without the rest of the page.")
add("recipes/recipe-basics.md", "All of it", "As somebody for whom money is tight by the end of the month I want to know roughly what a dish costs, so that we can decide what to cook by it.")
add("recipes/recipe-basics.md", "Pictures, files and exports", "As somebody moving out I want to take the recipes I wrote into an installation of my own, so that I can go on cooking them there.")
add("recipes/recipe-basics.md", "Viewing, editing and cooking from a recipe", "As a cook who no longer sees well I want to have a recipe read out to me, so that I can cook from it without having to read it.")
add("recipes/recipe-basics.md", "Recipe search and suggestions", "As a cook choosing what to make I want the list of recipes to come up without a wait, so that looking through it isn't a chore.")
add("recipes/recipe-basics.md", "Writing and deleting recipes", "As a cook removing a recipe of mine I want what the others wrote below it to stay there to read, so that my clearing up doesn't take their words away.")

p = "shopping-lists.md"
s = open(p).read()
old = "As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost."
assert s.count(old) == 1
s = s.replace(old, "As a shopper in a shop with bad reception or none at all I want my list to go on working, so that my shopping doesn't stall and nothing I did is lost.")
... [169 more characters]
````
<details><summary>result, 5854 chars</summary>

````
 docs/spec/stories/cooking/general.md               |  2 ++
 docs/spec/stories/cooking/households.md            |  2 ++
 docs/spec/stories/cooking/meal-plan.md             |  2 ++
 docs/spec/stories/cooking/public-access.md         |  2 ++
 docs/spec/stories/cooking/recipes/recipe-basics.md | 10 ++++++++++
 docs/spec/stories/cooking/shopping-lists.md        |  6 +++++-
 6 files changed, 23 insertions(+), 1 deletion(-)
diff --git a/docs/spec/stories/cooking/general.md b/docs/spec/stories/cooking/general.md
index b598eea..75e74db 100644
--- a/docs/spec/stories/cooking/general.md
+++ b/docs/spec/stories/cooking/general.md
@@ -11 +11,3 @@ As the one who does the shopping I want the meals we planned to turn into what I
 As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
+
+As a parent planning a birthday surprise I want to keep the cake out of my child's sight in the app until the day, so that the surprise isn't spoilt.
diff --git a/docs/spec/stories/cooking/households.md b/docs/spec/stories/cooking/households.md
index d43e948..3643558 100644
--- a/docs/spec/stories/cooking/households.md
+++ b/docs/spec/stories/cooking/households.md
@@ -12,2 +12,4 @@ As a grandparent who borrows the family tablet I want the household of whoever s
 
+As somebody who cooks for a parent during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I needn't keep two.
+
 ### Members and invitations
diff --git a/docs/spec/stories/cooking/meal-plan.md b/docs/spec/stories/cooking/meal-plan.md
index 43cd0d5..d1808ef 100644
--- a/docs/spec/stories/cooking/meal-plan.md
+++ b/docs/spec/stories/cooking/meal-plan.md
@@ -58,2 +58,4 @@ As a grandparent on a tablet I want to rearrange meals by dragging them, so that
 
+As a household trying to eat less meat we want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.
+
 ### Meal plan rules
diff --git a/docs/spec/stories/cooking/public-access.md b/docs/spec/stories/cooking/public-access.md
index 24bbfe1..6f29c8f 100644
--- a/docs/spec/stories/cooking/public-access.md
+++ b/docs/spec/stories/cooking/public-access.md
@@ -67 +67,3 @@ As a friend of the family I want to pass on the address of a search I made, so t
 As a family member who is private by nature I want visitors to see our recipes without seeing who we ar
... [3354 more characters]
````
</details>

**10. Bash** 
````
grep -n -A30 -i "writing style" CONTRIBUTING.md; ls docs/spec
````
<details><summary>result, 2492 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
README.md
product
stories
technical
````
</details>

**11. Bash** 
````
git add docs/spec/stories && git commit -q -F - <<'EOF'
docs: add user goals from the owner's notes to the spec

Add goals for the user notes that the spec did not cover.
Extend the goal for shops with bad reception to shops with no reception.

The goals about a sister's shopping list and about comments below a removed recipe disagree with current rules.
The owner decides these points before the code follows.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -10
````
<details><summary>result, 484 chars</summary>

````

 docs/spec/stories/cooking/general.md               |  2 ++
 docs/spec/stories/cooking/households.md            |  2 ++
 docs/spec/stories/cooking/meal-plan.md             |  2 ++
 docs/spec/stories/cooking/public-access.md         |  2 ++
 docs/spec/stories/cooking/recipes/recipe-basics.md | 10 ++++++++++
 docs/spec/stories/cooking/shopping-lists.md        |  6 +++++-
 6 files changed, 23 insertions(+), 1 deletion(-)
````
</details>

I committed the goals on this branch with `Code: none (follows)`. I changed only `docs/spec/stories/`, and I ran no tests or spec check.

**Decide these before anything is built**
- **Sister's list (9):** the current rule says a household's shopping lists are accessible only within that household.
- **Deleted recipes (16):** the current rule says a recipe is deleted with everything written about it, as the one exception to keeping what others wrote.
- **Basement shopping (2):** the spec says offline changes are silently thrown away if the list on the server changed too long after they last synced (over 5 minutes). Two people splitting up could easily hit this, and it already breaks "nothing I did is lost".

I didn't open `open.md` for these, because it keeps CI red and they don't block writing goals.

**Each note**

| # | Note | What I did |
|---|---|---|
| 1 | Meatless dinners | Added a goal (meal plan). |
| 2 | No signal in the supermarket | Widened the existing bad-reception goal to cover no reception at all. |
| 3 | Recipes read aloud | Added a goal. |
| 4 | Newest database by March | Not added: it's a constraint and a deadline, not a goal. When you take it up, say which database (SQLite, PostgreSQL or both). |
| 5 | Who gets what | Added a goal (shopping lists). |
| 6 | Niece takes over recipes | Already there: passing recipes to somebody else. |
| 7 | Hide the discussion | Already there: keeping remarks out of my view. The product rules only switch comments off per recipe or household, not per person. |
| 8 | Green button | Not added: a design choice, not a goal. |
| 9 | Sister's shopping list | Added a goal; see above. |
| 10 | Cost of a dish | Added a goal. |
| 11 | Cups to grams | Already there: reading recipes in my own measures. Doing it automatically is limited by the rule against guessing between volume and weight, so someone has to state the weight for each food. |
| 12 | Take my recipes when I move out | Added a goal. |
| 13 | Dinners in the phone calendar | Already there, and the rules describe a calendar feed. |
| 14 | Typo in the German invitation | Not a spec matter. Fix it in Crowdin, since German texts aren't edited in the repository. |
| 15 | Two kitchens, one account | Added a goal (households). |
| 16 | Keep others' comments after deleting | Added a goal; see above. |
| 17 | Public recipe on one sheet | Added a goal for visitors. Printing exists, but nothing promises one sheet. |
| 18 | Reset a forgotten password | Already there, including a reset link by email. If it didn't work for this person, check that mail is set up and that they don't sign in through an outside service. |
| 19 | Redis for the slow list | Added only the wish for a fast list. Redis is a choice for whoever builds it. |
| 20 | Surprise birthday cake | Added a goal. |

**Wording to check:** the notes often gave no reason or role, so I supplied them. For 19, "looking through it isn't a chore" is my wording, and for 20 I wrote "a parent" and "my child". No decisions changed.
