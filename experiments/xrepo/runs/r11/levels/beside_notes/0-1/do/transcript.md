# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && cat docs/spec/README.md && ls -R docs/spec && wc -c docs/spec/* docs/spec/**/*
````
<details><summary>result (error), 8579 chars</summary>

````
Exit code 1
On branch change
nothing to commit, working tree clean
c6936ea Start
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry tha
... [6079 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md technical/*.md; git -C /work/shelfie branch -a; ls open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product && for f in $(find . -name '*.md' | sort); do echo "=== $f"; awk '/^## Goals/{g=1;next} /^## /{g=0} g&&NF' $f; grep '^### ' $f | tr '\n' ';'; echo; done
````
<details><summary>result, 2113 chars</summary>

````
<persisted-output>
Output too large (68.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/83b4a496-c7ec-4593-9049-2a5b488444eb/tool-results/b0k0tt807.txt

Preview (start and end):
=== ./accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
[… 66.9KB omitted …]
As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.
As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.
As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
### Lists are offered by name, all at once;### Only your own lists unless Show All is ticked;### Actions on many items or a whole list ask first;### Dragging on touch screens needs a short hold;### Item changes show before they are saved;### Shopping lists overview page;### A shopping list's page;### Adding and editing items in the web app;### Searching a long list;### Staying in step with the server and working offline;
=== ./general.md
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
### In every area;### In several areas;
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/83b4a496-c7ec-4593-9049-2a5b488444eb/tool-results/b0k0tt807.txt",
 "allow_large": true
}
````
<details><summary>result, 72054 chars</summary>

````
1	=== ./accounts/administration/ai-and-first-time-setup.md
2	As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
3	As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
4	As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
5	As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
6	As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
7	As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
8	### AI setup calls for a group;### First-time setup wizard;### Developer test pages;
9	=== ./accounts/administration/backups-and-maintenance.md
10	As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
11	As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
12	As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
13	As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
14	As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
15	As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
16	As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
17	### New files for download are named by their time;### Only one job on the whole installation runs at a time;### Secret settings are shown only as set or not set;### One bad file does not stop a maintenance action;### B
... [69554 more characters]
````
</details>

**5. Bash** 
````
tail -c 10500 general.md; for f in $(find . -name 'general.md' ! -path ./general.md); do echo "=== $f"; cat $f; done | head -c 30000
````
<details><summary>result, 2056 chars</summary>

````
<persisted-output>
Output too large (39.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/83b4a496-c7ec-4593-9049-2a5b488444eb/tool-results/bmwktfuqo.txt

Preview (start and end):
### An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

#### Error sentences show nothing of the server's insides

[… 37.8KB omitted …]
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item m
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/83b4a496-c7ec-4593-9049-2a5b488444eb/tool-results/bmwktfuqo.txt",
 "allow_large": true
}
````
<details><summary>result, 43457 chars</summary>

````
1	### An uploaded file is judged by its content
2	
3	Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
4	Renamed phone files failed with errors nobody understood.
5	
6	#### Error sentences show nothing of the server's insides
7	
8	In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
9	People could not act on them, and they ended up in screenshots.
10	
11	#### There is one filter language
12	
13	A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
14	People had to learn each one and their saved filters could not be reused.
15	
16	#### Equal entries keep one order
17	
18	Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
19	Without that, an entry showed up on two pages and another on none.
20	
21	#### A change to several existing records is all or nothing
22	
23	A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
24	Half-done changes left people checking entry by entry.
25	
26	#### Only fields declared filterable can be filtered or sorted on
27	
28	A query filter or orderBy reaches only fields that are declared filterable, also through relations.
29	Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
30	A request naming another field gets 400.
31	
32	#### Search ignores accents
33	
34	Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
35	People created a second entry because they could not find the first.
36	
37	#### Colours are six-digit hex
38	
39	Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422.
40	Colour words and short forms showed up as invisible chips.
41	
42	#### Ready-made content comes in the chosen language
43	
44	Any further ready-made content that the product puts into a group or household is written in the locale the request name
... [40957 more characters]
````
</details>

**7. Bash** 
````
grep -n -iE -A6 '^### .*(offline|print|Forgot and reset|Calendar feed|Subscribe to Cal|Deleting a recipe|Copies and removals|Admin rights|Conversations have|Public visibility|Images, assets|Export and bulk|Stars in|Comments on the recipe|Adapting|Standard measures|Recipe: owned|Who may change|User account|Household: a part|Mealie)' $(find . -name '*.md') | cut -c1-600; grep -rniE 'owner of a recipe|change.{0,20}owner|another owner|meat|nutrition|price|cost|cups|imperial|offline|hidden from|read aloud|speak' . | cut -c1-300
````
<details><summary>result, 23911 chars</summary>

````
./cooking/recipes/comments-ratings-sharing/comments.md:21:### Conversations have one level
./cooking/recipes/comments-ratings-sharing/comments.md-22-
./cooking/recipes/comments-ratings-sharing/comments.md-23-Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
./cooking/recipes/comments-ratings-sharing/comments.md-24-Deeper ones can't be read on a phone.
./cooking/recipes/comments-ratings-sharing/comments.md-25-
./cooking/recipes/comments-ratings-sharing/comments.md:26:### Comments are left out of print
./cooking/recipes/comments-ratings-sharing/comments.md-27-
./cooking/recipes/comments-ratings-sharing/comments.md-28-The comment section of a recipe page is not printed.
./cooking/recipes/comments-ratings-sharing/comments.md-29-
./cooking/recipes/comments-ratings-sharing/comments.md-30-### Recipe comments
./cooking/recipes/comments-ratings-sharing/comments.md-31-
./cooking/recipes/comments-ratings-sharing/comments.md-32-Written remarks on a recipe.
--
./cooking/recipes/comments-ratings-sharing/comments.md:105:### Comments on the recipe page
./cooking/recipes/comments-ratings-sharing/comments.md-106-
./cooking/recipes/comments-ratings-sharing/comments.md-107-The comment section under a recipe, where people read, write and delete remarks.
./cooking/recipes/comments-ratings-sharing/comments.md-108-
./cooking/recipes/comments-ratings-sharing/comments.md-109-#### Comment box for signed-in users
./cooking/recipes/comments-ratings-sharing/comments.md-110-
./cooking/recipes/comments-ratings-sharing/comments.md-111-A signed-in user sees their avatar, a text box with the placeholder 'Join the Conversation' that grows with the text, and a Submit button above the comments.
--
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:119:### Stars in the app
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-120-
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-121-The star ratings on the recipe page and on recipe cards, and sorting by them.
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-122-
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-123-#### Rating by clicking stars
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-124-
./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md-125-A member of the group rates by clicking one of five whole star
... [21411 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product; s(){ awk -v h="$2" 'index($0,h){p=1;print;next} p&&/^### /{exit} p' "$1"; }; s cooking/shopping-lists/web-app-pages.md "### Staying in step"; s cooking/recipes/recipe-basics/writing-and-deleting.md "#### Handing a recipe" | head -30; s accounts/users/passwords-and-api-tokens.md "### Forgot and reset" ; grep -n -A14 -E '### Reset mail|#### Asking for a reset' accounts/users/passwords-and-api-tokens.md | head -50; grep -n -A8 -iE '^#### .*(print|units|zip|export)' cooking/recipes/recipe-basics/recipe-page.md cooking/recipes/recipe-basics/pictures-files-exports.md; grep -rn -iE 'reset (mail|link|token)|smtp|e-mail is (not )?configured|mail is not set' accounts | head -20; ls /work/shelfie/mealie/lang /work/shelfie/mealie/lang/messages | head -20; grep -rn -i -E 'invit' /work/shelfie/mealie/lang/messages/de-DE.json /work/shelfie/mealie/services/email/email_service.py | head
````
<details><summary>result, 13731 chars</summary>

````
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
#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.

#### Deleting recipes

Deleting a recipe, or several at once, removes it with its image and assets.
A bulk delete that includes a recipe the requester may not delete deletes none.

#### Tagging, categorizing and settings in bulk

Several recipes of the requester's household are tagged, categorized or given the same settings at once.
Tags and categories are added to 
... [11231 more characters]
````
</details>

I'm checking the notes against the goals and rules already in the spec. Two notes touch existing rules, so I'm reading those before writing.


**9. Bash** 
````
cd /work/shelfie/docs/spec/product; grep -n -A10 '^#### Deleting never takes' general.md; grep -rn -A8 '^### No conversion between volume' cooking/general.md; python3 -I -c 'import json;print(json.load(open("/work/shelfie/mealie/lang/messages/de-DE.json"))["emails"]["invitation"])'
````
<details><summary>result, 1421 chars</summary>

````
95:#### Deleting never takes along what somebody else wrote
96-
97-When a person deletes something, what other people wrote stays and can still be read in the same place.
98-If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
99-The one exception is a recipe: it goes with all that was written about it.
100-
101-#### Times are sent with their time zone
102-
103-Every time field added from now on is returned in ISO 8601 UTC ending in Z.
104-Times without a zone were shown hours off, and evening entries landed on the next day.
105-
157:### No conversion between volume and weight by guess
158-
159-Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
160-A cup of flour is not a cup of sugar in grams.
161-
162-### Ingredients left off are named
163-
164-When a further way of putting recipes on a list adds at least one item and leaves ingredients out, its answer has skipped, with the text of each ingredient left out.
165-People came home without something they thought was on the list.
{'subject': 'Einladung, Mealie beizutreten', 'header_text': 'Du wurdest eingeladen!', 'message_top': 'Du wurdest zu Mealie eingeladen.', 'message_bottom': 'Bitte klicke auf den Button oben, um die Einladung anzunehmen.', 'button_text': 'Einladung annehmen'}
````
</details>

**10. Bash** 
````
cd /work/shelfie && cat > /tmp/spec_goals.py <<'EOF'
import pathlib
R = pathlib.Path("/work/shelfie/docs/spec/product/cooking")

def add(f, *goals):
    """Append goals at the end of the file's Goals section."""
    p = R / f
    t = p.read_text()
    a = t.index("\n## Goals\n") + 1
    b = t.find("\n## ", a + 5)
    b = len(t) if b < 0 else b
    body = t[a:b].rstrip("\n")
    p.write_text(t[:a] + body + "\n\n" + "\n\n".join(goals) + "\n" + t[b:])

def change(f, old, new):
    p = R / f
    t = p.read_text()
    assert t.count(old) == 1, (f, old)
    p.write_text(t.replace(old, new))

add("meal-plan/planner-pages.md", "As a parent in a family that is trying to eat less meat I want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.")
change("shopping-lists/web-app-pages.md", "As a shopper in a shop with bad reception I want to carry on ticking things off,", "As a shopper in a shop with bad reception or none at all I want to have my list and carry on ticking things off,")
add("recipes/recipe-basics/recipe-page.md", "As somebody who no longer sees well, I want to have a recipe read out to me, so that I can cook more often.")
change("recipes/recipe-basics/recipe-page.md", "As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.", "As a cook used to other measures than the recipe's, I want to read it in mine without working it out, cups of flour as grams, so that I can cook from an American recipe without converting.")
add("shopping-lists/general.md",
    "As one of two people shopping together who split up in the shop I want us to know who gets what, so that nothing is bought twice or left behind.",
    "As somebody whose sister lives in another household of our group I want to see her shopping list, so that I can bring her things along.")
add("meal-plan/general.md", "As the one who has to make the money last to the end of the month I want to know roughly what a dish costs, so that we can decide by it what to cook.")
add("recipes/recipe-basics/pictures-files-exports.md", "As a grown child moving out, I want to take the recipes that I wrote into an installation of my own, so that I can go on cooking and changing them there.")
add("households/general.md", "As somebody who cooks for a parent during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I don't have to keep two.")
add("recipes/comments-ratings-sharing/comments.md", "As a cook who deletes a recipe of mine I want what others wrote below it to stay readable, so that their words are not lost with my dish.")
add("public-access/visitors-in-the-web-app.md", "As a friend of the family who opens one of its public recipes I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.")
add("recipes/recipe-basics/search-and-suggestions.md", "As a cook looking for a dish I want t
... [407 more characters]
````
<details><summary>result, 3276 chars</summary>

````
 docs/spec/product/cooking/general.md                                  | 2 ++
 docs/spec/product/cooking/households/general.md                       | 2 ++
 docs/spec/product/cooking/meal-plan/general.md                        | 2 ++
 docs/spec/product/cooking/meal-plan/planner-pages.md                  | 2 ++
 docs/spec/product/cooking/public-access/visitors-in-the-web-app.md    | 2 ++
 .../spec/product/cooking/recipes/comments-ratings-sharing/comments.md | 2 ++
 .../product/cooking/recipes/recipe-basics/pictures-files-exports.md   | 2 ++
 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md        | 4 +++-
 .../product/cooking/recipes/recipe-basics/search-and-suggestions.md   | 2 ++
 docs/spec/product/cooking/shopping-lists/general.md                   | 4 ++++
 docs/spec/product/cooking/shopping-lists/web-app-pages.md             | 2 +-
 11 files changed, 24 insertions(+), 2 deletions(-)
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that scre
... [776 more characters]
````
</details>

**11. Bash** 
````
git diff -U0 | grep '^[+-]' && git commit -qam "docs(spec): add goals from user notes

The owner collected notes from users. This commit records the wants as goals.
Rules and code follow after the owner sets the priority.

Some new goals conflict with current rules. The owner must decide these:
- another household's shopping list, against the isolation of households
- comments after a recipe deletion, against the recipe exception
- one account for two kitchens, against one household for each account
- a hidden surprise cake, against shared recipes and household plans

Code: none (follows)
````
<details><summary>result, 3773 chars</summary>

````
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
+As a parent planning a birthday surprise for my child I want the cake to stay hidden from them in the app until the day, so that the surprise isn't spoilt.
+
--- a/docs/spec/product/cooking/households/general.md
+++ b/docs/spec/product/cooking/households/general.md
+As somebody who cooks for a parent during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I don't have to keep two.
+
--- a/docs/spec/product/cooking/meal-plan/general.md
+++ b/docs/spec/product/cooking/meal-plan/general.md
+As the one who has to make the money last to the end of the month I want to know roughly what a dish costs, so that we can decide by it what to cook.
+
--- a/docs/spec/product/cooking/meal-plan/planner-pages.md
+++ b/docs/spec/product/cooking/meal-plan/planner-pages.md
+As a parent in a family that is trying to eat less meat I want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.
+
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+As a friend of the family who opens one of its public recipes I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.
+
--- a/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
+++ b/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
+As a cook who deletes a recipe of mine I want what others wrote below it to stay readable, so that their words are not lost with my dish.
+
--- a/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
+As a grown child moving out, I want to take the recipes that I wrote into an installation of my own, so that I can go on cooking and changing them there.
+
--- a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
-As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.
+As a cook used to other measures than the recipe's, I want to read it in mine without working it out, cups of flour as grams, so that I can cook from an American recipe without converting.
+As somebody who no longer sees w
... [1273 more characters]
````
</details>

I added goals for the notes to the spec and committed them on branch `change` with `Code: none (follows)`. I changed no rules or code and pushed nothing.

**Decide soon**
- **Note 4 has a deadline.** March is about three months away, and it is a task rather than a goal, so the spec doesn't record it.
- **Four new goals conflict with current rules** (notes 9, 15, 16 and 20). I left the rules as they are and did not create `open.md`, since nothing is blocked until you choose what to build.

**Each note**
1. **Meatless dinners:** added a goal to see the week's count. The existing meatless-day goal only covers suggestions.
2. **No signal:** widened the shopping goal to "bad reception or none at all". A current rule silently drops unsent changes if the list on the server changed more than 5 minutes after the device was last in step. That works against this goal.
3. **Reading recipes aloud:** added a goal.
4. **Newest database:** not in the spec. The note doesn't say which database or version; the product runs on both SQLite and PostgreSQL.
5. **Who gets what:** added a goal.
6. **Niece takes over recipes:** no change. The goal exists, and a recipe can already be handed to another user in the same group, but not to another group.
7. **Hiding comments for yourself:** no change. The goal exists, but I found only per-recipe and household-default settings for switching comments off.
8. **Green button:** left out, as a detail for whoever builds it.
9. **Sister's shopping list:** added a goal. It conflicts with the rule that only a household can see its own shopping lists.
10. **Cost of a dish:** added a goal.
11. **Cups to grams:** sharpened the existing goal about reading in your own measures. A rule allows volume-to-weight conversion only where a person has stated the relation for that food, so "by itself" needs those values from somewhere.
12. **Moving out with your recipes:** added a goal.
13. **Dinners in the phone calendar:** no change. This already exists, under "Subscribe to Calendar" in the planner's menu.
14. **German typo:** not in the spec. German texts are corrected in Crowdin, not in this repository. I saw no typo in the five German invitation strings, so ask the reporter for the exact words.
15. **Two kitchens, one account:** added a goal. It conflicts with the rule that an account belongs to one household.
16. **Comments after deleting a recipe:** added a goal. It conflicts with the rule that names recipes as the one exception: everything written about them is deleted too.
17. **Public recipe on one sheet:** added a goal for visitors.
18. **Forgotten password:** no change. Self-service reset exists, but it sends nothing if mail isn't set up, so check that first.
19. **Redis:** added a goal that the recipe list appears without a wait. Whether Redis is the way to get there is for whoever builds it.
20. **Surprise cake:** added a goal to hide it from the child until the day. It conflicts with recipes being shared across the group and meal plans across the household.
