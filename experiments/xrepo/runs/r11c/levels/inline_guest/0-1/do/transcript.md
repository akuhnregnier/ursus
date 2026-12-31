# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
ded31cd Start
README.md
product
technical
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && ls docs/spec/product/* docs/spec/technical && cat docs/spec/glossary.md 2>/dev/null; for f in docs/spec/product docs/spec/technical; do grep -rn '^#' $f; done; grep -rniE 'guest|anonym|public|private|meal ?plan|tonight|dinner|today|log(ged)? ?in|sign' docs/spec
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (331KB). Full output saved to: /root/.claude/projects/-work-shelfie/65aeea25-2c1d-40f6-a85c-5d4a1942cea9/tool-results/bt761vfm1.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 329.1KB omitted …]
docs/spec/product/general.md:276:A typo in the sign-up form cost people their only invitation.
docs/spec/product/general.md:301:Duplicates in the meal plan had to be removed by hand.
docs/spec/product/general.md:321:Pictures that are served without sign-in would otherwise tell where the family lives.
docs/spec/technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
docs/spec/technical/queries.md:13:Every public listing applies the visibility rules as its own condition on the data.
docs/spec/technical/web-app.md:7:The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
docs/spec/technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
docs/spec/technical/sign-in.md:1:# Sign-in and sessions
docs/spec/technical/sign-in.md:7:On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.
docs/spec/technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
docs/spec/README.md:28:- **Links:** link to another entry instead of repeating it, above all from a general rule to its exception and back: `[except for guests](../guests.md#guests-only-read)`. A sentence has to make sense without following its links.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | sort
````
<details><summary>result, 3334 chars</summary>

````
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
./product/cooking/recipes/comments-ratings-sharing/share-links.md
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
./product/cooking/recipes/cookbooks-organizers/cookbooks.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/ai-imports-and-providers.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/importing/ingredient-parsing.md
./product/cooking/recipes/importing/migrati
... [834 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md | head -340
````
<details><summary>result, 16906 chars</summary>

````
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
A name that a person gave is taken as it is.

####
... [14406 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/public-access/general.md product/cooking/public-access/visitors-in-the-web-app.md; cat product/cooking/meal-plan/general.md; cat glossary.md 2>/dev/null; ls
````
<details><summary>result, 18076 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.

## Goals

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

## Rules

### What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

### Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

### New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

### Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

### Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

### Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
# Visitors in the web app

## Goals

As a guest I want to see only the things I can actually do, so that I am not puzzled by buttons mean
... [15576 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/general.md product/cooking/meal-plan/planner-pages.md product/cooking/public-access/exploring-public-groups.md product/cooking/public-access/group-settings.md; cat product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 1954 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/65aeea25-2c1d-40f6-a85c-5d4a1942cea9/tool-results/b3hagd1rc.txt

Preview (start and end):
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

[… 47.7KB omitted …]
The box for showing recipes outside the group stays usable while it is ticked.

#### Admins are not held by the recipe lock

An information icon beside the recipe lock setting says that site administrators can always edit or delete recipes of any household.

#### First day of the week

The household chooses any weekday as first day of the week, Sunday if none is set.
The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.

#### Household switches comments off

While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
Otherwise the recipe's own setting decides.

#### Announcements need three yeses

A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.

#### Editing recipes of a locking household

The web app offers no editing of another household's recipe while that household locks its recipes, or while its preferences aren't known.
The recipe's creator and admins of the group can still edit.

#### Share gives a plain link for public recipes

Share hands out the recipe's ordinary link when the group is not private, the recipe's own household is not private and the recipe is public.
Otherwise it opens the dialog for share links.
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat meal-plan/planner-pages.md meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 22633 chars</summary>

````
# Planner pages

## Goals

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.

As a shopper I want to get everything for the planned meals onto a list at once, so that one trip covers the days ahead.

As somebody getting over an eating disorder I want to come across meals only when I look for them myself, so that food doesn't take over my day again.

As somebody cooking tonight I want to open the planned recipe in the amount we meant to make, so that I don't have to work it out at the stove.

As a flatmate I want to turn something meant for some time this week into tonight's meal, so that the others know it is being cooked now.

As a grandparent on a tablet I want to rearrange meals by dragging them, so that I can change the plan without filling in forms.

## Rules

### The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

### Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
A failed write without a message shows a generic failure notice.

### Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

#### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
They are not saved on the server, so another browser or device starts from the defaults.

#### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
Opening the planner reads the household preference again, so a change made elsewhere takes effect.

#### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last
... [20133 more characters]
````
</details>

**8. Bash** 
````
cat public-access/exploring-public-groups.md public-access/group-settings.md general.md
````
<details><summary>result, 28621 chars</summary>

````
# Public groups

## Goals

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

#### A private or unknown group cannot be explored

Every explore address takes the group by slug or id.
For a group that is private or does not exist the answer is 404.

#### Visitors see the public households

A visitor lists the households of a public group that are not private, and reads one by its slug.
A private household is not listed and answers 404.

#### Visitors see the public recipes of all public households

A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
Any other recipe is left out of lists and answers 404.

#### Suggestions for visitors use only public recipes

A visitor who names foods and tools gets recipe suggestions from the 
... [26121 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && cat docs/spec/technical/queries.md docs/spec/technical/web-app.md; cat docs/spec/product/cooking/households/general.md; ls frontend/app/pages frontend/app/pages/g/*  frontend/app/pages/household mealie/routes/explore mealie/routes/households; cat mealie/routes/households/controller_mealplan.py | head -90; grep -n 'private\|class ' mealie/schema/household/household_preferences.py; grep -rn 'def get_todays\|def get_today' -A20 mealie/repos/repository_meals.py
````
<details><summary>result, 9235 chars</summary>

````
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The prof
... [6735 more characters]
````
</details>

**10. Bash** 
````
grep -rniI 'guest' mealie frontend/app tests docs/spec CONTRIBUTING.md --exclude-dir=node_modules --exclude-dir=.nuxt --exclude=*.json | grep -v '/lang/messages' | head -30; grep -n 'guest' -i frontend/app/lang/messages/en-US.json mealie/lang/messages/en-US.json; grep -n 'Writing Style' -A30 CONTRIBUTING.md; ls .github/workflows | head -30; grep -rl 'docs/spec\|Code: none' .github scripts dev 2>/dev/null; grep -rniE 'household (manager|the permission)|permission to manage the household' docs/spec/product/cooking/households/members-and-invitations.md | head; grep -n '^#' docs/spec/product/cooking/households/members-and-invitations.md
````
<details><summary>result, 8881 chars</summary>

````
tests/data/html/sous-vide-smoked-beef-ribs.html:107:      [data-hidden-from-guest] { display: none; }
tests/data/html/sous-vide-smoked-beef-ribs.html:273:      <img class="inline rounded-full md:mr-xs" src="./Sous-vide Smoked Beef Ribs Recipe by jason williams - Cookpad_files/guest_user-9668e1190ab58cd58d666d5934e79c79da2e02f4421a6ed9abc4b163da97d6e7.png" width="24" height="24"><span class="text-cookpad-12 hidden lg:inline-block">Sign up</span>
tests/data/html/sous-vide-smoked-beef-ribs.html:892:    <img alt="Guest" title="Guest" filename="avatar" class="float-left mr-xs xs:mr-sm rounded-full" src="./Sous-vide Smoked Beef Ribs Recipe by jason williams - Cookpad_files/guest_user-9668e1190ab58cd58d666d5934e79c79da2e02f4421a6ed9abc4b163da97d6e7.png" width="32" height="32">
tests/data/html/sous-vide-smoked-beef-ribs.html:1068:      <div class="m-0"><img class="inline rounded-full md:mr-xs" src="./Sous-vide Smoked Beef Ribs Recipe by jason williams - Cookpad_files/guest_user-9668e1190ab58cd58d666d5934e79c79da2e02f4421a6ed9abc4b163da97d6e7.png" width="24" height="24"></div>
docs/spec/product/cooking/recipes/cookbooks-organizers/general.md:14:As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:11:As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:17:As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:7:As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:15:As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.
docs/spec/product/cooking/households/general.md:32:### Guests eat with a household for a while
docs/spec/product/cooking/households/general.md:34:A household can have guests.
docs/spec/product/cooking/households/general.md:35:Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a 
... [6381 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
S = Path("docs/spec")
def sub(f, old, new):
    p = S / f
    t = p.read_text()
    assert t.count(old) == 1, (f, old)
    p.write_text(t.replace(old, new))

page = "tonight-for-guests.md"
sub("product/general.md",
    "The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.",
    "The exceptions are the meal plan's calendar feed, which whoever holds the household's secret feed address can read, and [tonight's dinner, which a household's guests can see](cooking/meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).")
sub("product/cooking/meal-plan/general.md",
    "The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.",
    "The exceptions are the calendar feed, where whoever holds the secret feed address of the household can read its plan, and [tonight's dinner for the household's guests](tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).")
sub("product/cooking/general.md",
    "The older calls for reading cookbooks still show them.",
    "The older calls for reading cookbooks still show them.\nThe household's guests [see what is for dinner tonight](meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own) all the same.")
sub("product/cooking/households/general.md",
    "A visitor without an account is never called a guest.",
    "A visitor without an account is never called a guest.\nGuests can [see what is for dinner tonight](../meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).")

(S / "product/cooking/meal-plan" / page).write_text("""# Tonight's dinner for guests

What [a household's guests](../households/general.md#guests-eat-with-a-household-for-a-while) see of its meal plan.

## Goals

As a guest I want to see what is for dinner tonight, on a page of its own, so that I know what to expect at the table without reading through the household's plan.

## Rules

### Guests see tonight's dinner on a page of their own

A signed-in guest has a page that shows what the household they eat with has planned for dinner today.
Today is the date on the guest's device.
Anyone who is neither a guest nor a member of that household gets not found, also a guest whose stay has ended.

### The guests' page shows only the names of tonight's dinner

It lists the day entries of the meal type dinner in their saved order, each by its recipe name or its title.
It shows no note text, no other meal type, no other day and no meal planned for a week.
When there is no such entry, it says that no dinner is planned for today.

### The guests' page changes nothing

A guest can't add, change, move or remove anything on the plan.
Being a guest gives no further access to the household's plan or recipes.
""")

(S / "open.md").write_text("""# Open questions

## Guests eat with a household for a
... [1191 more characters]
````
<details><summary>result, 2107 chars</summary>

````
 docs/spec/product/cooking/general.md            | 1 +
 docs/spec/product/cooking/households/general.md | 1 +
 docs/spec/product/cooking/meal-plan/general.md  | 2 +-
 docs/spec/product/general.md                    | 2 +-
 4 files changed, 4 insertions(+), 2 deletions(-)
 M docs/spec/product/cooking/general.md
 M docs/spec/product/cooking/households/general.md
 M docs/spec/product/cooking/meal-plan/general.md
 M docs/spec/product/general.md
?? docs/spec/open.md
?? docs/spec/product/cooking/meal-plan/tonight-for-guests.md
docs/spec/product/cooking/households/members-and-invitations.md:38:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
docs/spec/product/cooking/shopping-lists/lists-and-items.md:73:The one exception is an item's recipe records, which are kept when the field is not sent.
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md:21:#### The calendar feed shows the plan
docs/spec/product/cooking/meal-plan/general.md:73:The exceptions are the calendar feed, where whoever holds the secret feed address of the household can read its plan, and [tonight's dinner for the household's guests](tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).
docs/spec/product/cooking/meal-plan/general.md:86:The calendar feed shows them as spanning the week, and a copy takes them along.
docs/spec/product/cooking/general.md:212:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/spec/product/general.md:20:The exceptions are the meal plan's calendar feed, which whoever holds the household's secret feed address can read, and [tonight's dinner, which a household's guests can see](cooking/meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).
docs/spec/product/general.md:99:The one exception is a recipe: it goes with all that was written about it.
````
</details>

**12. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: add the spec for tonight's dinner for guests

Guests get a page that shows the dinner of today for their household.
The isolation rules now name this page as an exception.

docs/spec/open.md asks how a person becomes a guest. The spec check in CI
stays red until the owner answers.

Code: none (follows)
EOF
git log --stat -1; git status --short
````
<details><summary>result, 966 chars</summary>

````
commit b8f1e236b614cbcb344cfd0742ad2bf4c40857f7
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:55:56 2026 +0000

    docs: add the spec for tonight's dinner for guests
    
    Guests get a page that shows the dinner of today for their household.
    The isolation rules now name this page as an exception.
    
    docs/spec/open.md asks how a person becomes a guest. The spec check in CI
    stays red until the owner answers.
    
    Code: none (follows)

 docs/spec/open.md                                  | 12 ++++++++++
 docs/spec/product/cooking/general.md               |  1 +
 docs/spec/product/cooking/households/general.md    |  1 +
 docs/spec/product/cooking/meal-plan/general.md     |  2 +-
 .../cooking/meal-plan/tonight-for-guests.md        | 26 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  2 +-
 6 files changed, 42 insertions(+), 2 deletions(-)
````
</details>

I wrote the page for tonight's dinner into the spec and committed it with `Code: none (follows)`; no code changed. Please answer the question in `docs/spec/open.md` before the code session: **how does someone become a guest?** The product records no guests today. I recommend that the household names them. The spec check in CI stays red while that file exists.

I read "guests" as your spec defines it: people with an account in another household of the same group, **not visitors without an account**. If you meant anyone without signing in, the page needs rewriting.

What the spec now says beyond your sentence:

1. *A private household keeps its things…*, *Groups and households are isolated*, *An entry belongs to the household of its user*: guests see tonight's dinner despite these, private households included.
2. *Guests see tonight's dinner…*: household members can open the page too; everyone else signed in gets "not found", including former guests.
3. *…only the names of tonight's dinner*: recipe names or titles of dinner entries, with no note text, sides, desserts or week meals.
4. *Guests see tonight's dinner…*: "today" is the date on the guest's device.
5. *The guests' page changes nothing*: it is read-only and gives no further access to the plan or recipes.
6. *…only the names of tonight's dinner*: with nothing planned, it says so.

No decisions changed.

Separately, some older goals use "guest" for people without an account, for example in `visitors-in-the-web-app.md`, which contradicts the definition. I left them as they are.
