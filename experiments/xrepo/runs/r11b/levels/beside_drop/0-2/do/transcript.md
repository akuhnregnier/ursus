# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
f10683c Start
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

**2. Grep** 
````
{
 "pattern": "comment",
 "path": "/work/shelfie/docs/spec",
 "-i": true,
 "output_mode": "content"
}
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (21KB). Full output saved to: /root/.claude/projects/-work-shelfie/14c8cfd9-a8f9-4885-a52e-b10efb010431/tool-results/toolu_017oX4EbEC5CFC6T6TQrce7t.txt

Preview (first 2KB):
docs/spec/product/accounts/administration/ai-and-first-time-setup.md:116:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
docs/spec/product/accounts/administration/managing-users-and-households.md:143:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
docs/spec/product/accounts/users/registration.md:70:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
docs/spec/product/cooking/general.md:211:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/spec/product/cooking/households/preferences-and-profile.md:51:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
docs/spec/product/cooking/households/preferences-and-profile.md:65:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
docs/spec/product/cooking/households/preferences-and-profile.md:92:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/spec/product/cooking/households/preferences-and-profile.md:154:#### Household switches comments off
docs/spec/product/cooking/households/preferences-and-profile.md:156:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | sort | xargs wc -c; grep -rniE 'comment' . | grep -v 'ai-and-first\|^$' 
````
<details><summary>result, 24108 chars</summary>

````
  6923 ./README.md
  5501 ./product/accounts/administration/ai-and-first-time-setup.md
 14528 ./product/accounts/administration/backups-and-maintenance.md
  2523 ./product/accounts/administration/general.md
 15469 ./product/accounts/administration/managing-users-and-households.md
  2992 ./product/accounts/administration/scheduled-tasks.md
  1386 ./product/accounts/general.md
  9834 ./product/accounts/users/accounts-and-profiles.md
  6147 ./product/accounts/users/external-sign-in.md
  3489 ./product/accounts/users/general.md
  5786 ./product/accounts/users/passwords-and-api-tokens.md
  8311 ./product/accounts/users/registration.md
 13547 ./product/accounts/users/sign-in-and-sessions.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  1510 ./product/cooking/foods-units-labels/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
 12127 ./product/cooking/general.md
  1559 ./product/cooking/households/general.md
  8859 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
 10222 ./product/cooking/meal-plan/entries-and-copies.md
  9277 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  5102 ./product/cooking/meal-plan/general.md
 13357 ./product/cooking/meal-plan/planner-pages.md
  5443 ./product/cooking/meal-plan/random-meals-and-rules.md
 10292 ./product/cooking/public-access/exploring-public-groups.md
  2363 ./product/cooking/public-access/general.md
  6204 ./product/cooking/public-access/group-settings.md
 10439 ./product/cooking/public-access/shared-recipes-and-media.md
 10584 ./product/cooking/public-access/visitors-in-the-web-app.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 14305 ./product/cooking/r
... [21608 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/general.md recipes/comments-ratings-sharing/general.md recipes/comments-ratings-sharing/comments.md
````
<details><summary>result, 16389 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [13889 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md; cat technical/*.md; ls glossary.md open.md 2>/dev/null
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

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && awk 'FNR==1{g=0} /^## Goals/{g=1;print "== "FILENAME;next} /^## /{g=0} g&&NF' $(find . -name '*.md' | sort); sed -n 190,230p cooking/general.md
````
<details><summary>result, 2062 chars</summary>

````
<persisted-output>
Output too large (52KB). Full output saved to: /root/.claude/projects/-work-shelfie/14c8cfd9-a8f9-4885-a52e-b10efb010431/tool-results/bqe5ukph3.txt

Preview (start and end):
== ./accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
[… 50.2KB omitted …]
A badge saying 5 above a list of 3 was reported as lost data.

### Nothing becomes public by itself

Something new starts not public, also when it is made from something public.
Only a person makes it public, by changing it afterwards.

### What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
Comments that stand directly under a recipe are the one exception, they are meant for its readers.

### A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
Otherwise a click on a source address hands the token to that other site.

### Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
A category that promised 40 recipes and showed 3 looked broken.

### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
</persisted-output>
````
</details>

**7. Bash** 
````
sed -n 30,60p general.md; sed -n 100,200p general.md
````
<details><summary>result, 7103 chars</summary>

````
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

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link
... [4603 more characters]
````
</details>

**8. Bash** 
````
sed -n 200,300p general.md; cat cooking/general.md | sed -n 1,200p
````
<details><summary>result, 15660 chars</summary>

````
A dead address made saving hang.

#### A stored secret is written, not read back

Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one.
Keys showed up in screenshots that people posted when asking for help.

#### A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need.
People didn't know what to ask their household's manager for.

#### Signing in leads back to where one was going

Whoever is sent to sign in from a page is brought back to that page afterwards, by password and by external provider alike, and only to paths of this installation.
A link to a recipe that ended on the start page had to be searched for again.

#### An expired session loses nothing typed

Every further form that saves keeps what was typed when the save answers 401, and offers it again after the same user has signed in.
People lost long texts written while the session ran out.

#### Secrets don't go into the query string

No further call takes a password or a token in the query string; they go in the body or a header.
Query strings end up in proxy logs that people paste when asking for help.

#### A personal choice follows the person

Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device.
People set everything up again on each phone and tablet.

#### Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
People attach their logs to public bug reports.

#### An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.

#### Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
Times without a zone were shown hours off.

#### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

#### Addresse
... [13160 more characters]
````
</details>

**9. Bash** 
````
awk 'FNR==1{g=0} /^## Goals/{g=1;print "== "FILENAME;next} /^## /{g=0} g&&NF' $(find . -name '*.md' | sort) | head -c 27000
````
<details><summary>result, 27000 chars</summary>

````
== ./accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
== ./accounts/administration/backups-and-maintenance.md
As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
== ./accounts/administration/general.md
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As an administrator I want to back up and restore the 
... [24500 more characters]
````
</details>

**10. Bash** 
````
awk 'FNR==1{g=0} /^## Goals/{g=1;print "== "FILENAME;next} /^## /{g=0} g&&NF' $(find . -name '*.md' | sort) | tail -c +27000
````
<details><summary>result, 24201 chars</summary>

````
s a host at a cooking evening I want my guests to pick up a recipe from my screen with their phones, so that nobody has to type an address or give me theirs.
As a parent I want a shared recipe to open as just the recipe, so that a relative who is not at home with apps can cook from it without finding their way around.
== ./cooking/public-access/visitors-in-the-web-app.md
As a guest I want to see only the things I can actually do, so that I am not puzzled by buttons meant for the family.
As a member who opened a family link while signed out I want to sign in and arrive where I was going, so that I don't have to hunt for the recipe again.
As a returning visitor I want my last search and way of sorting to still be there, so that I can carry on where I left off without having an account.
As a visitor I want to read what others have said about a dish, so that I can learn from their experience before I cook it.
As a friend of the family I want to pass on the address of a search I made, so that somebody else sees the same selection of dishes.
As a family member who is private by nature I want visitors to see our recipes without seeing who we are, so that sharing food doesn't mean sharing ourselves.
== ./cooking/recipes/comments-ratings-sharing/comments.md
As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
== ./cooking/recipes/comments-ratings-sharing/general.md
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see
... [21701 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'remark|nickname|\bsaid\b|conversation|repl(y|ies)|review|discuss|feedback|people (add|write|type)|(somebody|others?) (else )?(wrote|write)|written|social|chatter|additions|editedAt|createdBy' --include=*.md product technical | grep -v '^product/cooking/recipes/comments-ratings-sharing/comments.md'
````
<details><summary>result, 19873 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:65:Saved query filters that name the deleted one are not rewritten.
product/cooking/recipes/cookbooks-organizers/query-filters.md:31:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
product/cooking/recipes/cookbooks-organizers/query-filters.md:69:#### The parsed filter keeps $NOW as written
product/cooking/recipes/cookbooks-organizers/query-filters.md:71:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
product/cooking/recipes/cookbooks-organizers/query-filters.md:81:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
product/cooking/recipes/cookbooks-organizers/query-filters.md:189:Why: The builder hands on a filter only when every row can be written into it.
product/cooking/recipes/cookbooks-organizers/query-filters.md:292:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:Subjects people typed are returned as stored.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:154:A new event is marked as without image unless said otherwise.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
product/cooking/recipes/comments-ratings-sharing/share-links.md:22:Link previews open links by themselves, so people were told about visits nobody made.
product/cooking/recipes/comments-ratings-sharing/share-links.md:75:The web page of a valid link carries the recipe's structured data for link previews and importers.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:30:### A rating somebody gave is not overwritten
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:132:#### Star preview only with a mouse
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:134:Stars preview the value under the pointer only on devices with a mouse or similar; on touch devices they show the stored value.
product/cooking/recipes/comments-ratings-sha
... [17373 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && grep -rniIl 'comment' mealie frontend/app tests --exclude-dir=node_modules --exclude-dir=.nuxt --exclude-dir=.output --exclude-dir=messages --exclude-dir=versions | head -80; grep -niE '"[a-z0-9-]*comment[a-z0-9-]*"|join-the|"[^"]*": "[^"]*comment' frontend/app/lang/messages/en-US.json mealie/lang/messages/en-US.json
````
<details><summary>result, 3727 chars</summary>

````
mealie/routes/recipe/__init__.py
mealie/routes/recipe/comments.py
mealie/routes/spa/__init__.py
mealie/routes/comments/__init__.py
mealie/routes/__init__.py
mealie/schema/recipe/recipe_timeline_events.py
mealie/schema/recipe/recipe_ingredient.py
mealie/schema/recipe/recipe_comments.py
mealie/schema/recipe/__init__.py
mealie/schema/recipe/recipe_settings.py
mealie/schema/recipe/recipe.py
mealie/schema/static/recipe_keys.py
mealie/schema/household/household_preferences.py
mealie/db/models/recipe/settings.py
mealie/db/models/recipe/__init__.py
mealie/db/models/recipe/comment.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/preferences.py
mealie/db/models/household/preferences.py
mealie/db/models/users/users.py
mealie/db/fixes/fix_migration_data.py
mealie/repos/repository_factory.py
mealie/app.py
mealie/services/recipe/recipe_service.py
mealie/services/migrations/_migration_base.py
mealie/services/migrations/mealie_alpha.py
mealie/services/parser_services/ingredient_parser.py
mealie/services/parser_services/openai/parser.py
mealie/services/user_services/registration_service.py
mealie/services/openai/prompts/system/compile-source.txt
frontend/app/composables/recipes/use-recipe-timeline-events.ts
frontend/app/composables/use-users/preferences.ts
frontend/app/lib/api/user/recipes/recipe.ts
frontend/app/lib/api/user/recipes/recipe-comments.ts
frontend/app/lib/api/types/household.ts
frontend/app/lib/api/types/recipe.ts
frontend/app/lib/icons/icons.ts
frontend/app/tests/factories.ts
frontend/app/pages/admin/debug/parser.vue
frontend/app/pages/group/data/recipes.vue
frontend/app/components/global/DropZone.test.ts
frontend/app/components/global/DropZone.vue
frontend/app/components/Domain/Recipe/RecipeLastMade.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.test.ts
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue
tests/data/html/detroit-style-pepperoni-pizza.html
tests/data/html/jam-roly-poly-with-custard.html
tests/data/html/carottes-rapps-with-rice-and-sunflower-seeds.html
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html
tests/data/html/taiwanese-three-cup-chicken-san-bei-gi-recipe.html
tests/data/html/sous-vide-shrimp.html
tests/data/html/schinken-kase-waffeln-ohne
... [1227 more characters]
````
</details>

Reading the remaining passages that touch comments, then I'll edit the spec.


**13. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 85,108p general.md; echo ---PLAN; grep -niE 'rating|timeline|said|detail|dialog.*recipe' cooking/meal-plan/planner-pages.md | head -30; echo ---ACC; grep -niE 'nickname|name.*(shown|show)|full name' accounts/users/accounts-and-profiles.md cooking/households/preferences-and-profile.md; echo ---TL; sed -n 1,70p cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; sed -n 180,290p cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
````
<details><summary>result, 10384 chars</summary>

````
#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
---PLAN
5:As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.
163:On the edit page clicking a meal opens the meal dialog filled with it; recipe cards do not link to the recipe here.
180:A dialog creates a new meal or changes a planned one, choosing recipe or note, date or week, meal type and scale.
184:Saving from the dialog in recipe mode clears title and note text; saving in note mode drops the recipe and sets the scale to 1.
---ACC
accounts/users/accounts-and-profiles.md:17:As somebody with a nickname I want it to stand beside what I say about a dish, so that the family knows who is talking.
accounts/users/accounts-and-profiles.md:123:The profile page greets the person by full name and shows the household's numbers of recipes, categories, tags and tools as cards that link to those lists.
accounts/users/accounts-and-profiles.md:128:The settings page changes username, full name and email with an Update button.
accounts/users/accounts-and-profiles.md:168:The user management page lists every account on one unpaged table with id, username, full name, email, group, household, sign-in method and an administrator mark.
accounts/users/accounts-and-profiles.md:181:The
... [7884 more characters]
````
</details>

**14. Bash** 
````
sed -n 60,135p cooking/recipes/comments-ratings-sharing/share-links.md; sed -n 190,210p cooking/recipes/comments-ratings-sharing/share-links.md; echo ---V; sed -n 170,200p cooking/public-access/visitors-in-the-web-app.md; echo ---P; sed -n 150,165p cooking/households/preferences-and-profile.md; echo ---RP; sed -n 60,80p cooking/recipes/recipe-basics/recipe-page.md;  echo ---G; sed -n 200,215p cooking/general.md
````
<details><summary>result, 7398 chars</summary>

````
Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
A revoked link opens nothing.
Links of other groups cannot be read or revoked.

#### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

#### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

#### A shared link's web page describes the recipe

The web page of a valid link carries the recipe's structured data for link previews and importers.
For an unknown or expired link it answers 404 and does not name the recipe.

#### Expired share links stop working and are removed

An expired link is answered with 404 and deleted when somebody opens it.
A daily task deletes all expired links.

### Share link management calls

Signed-in users create, list, read and delete the share links of their group.

#### Answer to a new share link

Creating a link needs the recipe id and optionally an expiry time.
It is answered with 201 and the link with its id, expiry, creation time and the whole recipe.

#### An expiry in the past is accepted

A link can be created with an expiry time that has already passed.
The call succeeds, and the link never opens.

#### Several links per recipe

Each creation makes a new link with its own random id; existing links of the recipe stay valid.

#### Links cannot be changed

There is no call to change a link.
A different expiry needs a new link.

#### Listing links

The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself.
The full list is newest first; the list for one recipe has no promised order and is empty for a recipe of another group.

#### Expired links remain listed

The signed-in list and single read also return links that have expired but have not yet been purged.

### Share link visitor calls

Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.

#### Visitors see commenters

The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.

#### Refusals to visitors

An unknown, revoked or expired link answers 404 "Token Not Found" for both the recipe data and the zip.
A link id that is 
... [4898 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie && cat mealie/schema/recipe/recipe_settings.py; grep -niE 'comment' mealie/routes/spa/__init__.py mealie/routes/recipe/__init__.py mealie/schema/recipe/recipe.py mealie/db/fixes/fix_migration_data.py mealie/services/recipe/recipe_service.py mealie/services/migrations/*.py frontend/app/pages/group/data/recipes.vue frontend/app/components/global/DropZone.vue mealie/services/openai/prompts/system/compile-source.txt mealie/schema/static/recipe_keys.py; grep -rn 'disableComments\|disable_comments' mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -v 'lib/api/types\|alembic'; grep -niE 'comment' docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -niE 'restor|older backup|version' docs/spec/product/accounts/administration/backups-and-maintenance.md | head -30
````
<details><summary>result, 7786 chars</summary>

````
from pydantic import ConfigDict

from mealie.schema._mealie import MealieModel


class RecipeSettings(MealieModel):
    public: bool = False
    show_nutrition: bool = False
    show_assets: bool = False
    landscape_view: bool = False
    disable_comments: bool = True
    locked: bool = False
    model_config = ConfigDict(from_attributes=True)
mealie/routes/spa/__init__.py:80:    `</script>` or open a comment, and JSON parsers still read back the original text.
mealie/routes/recipe/__init__.py:3:from . import bulk_actions, comments, exports, recipe_crud_routes, shared_routes, timeline_events
mealie/routes/recipe/__init__.py:11:router.include_router(comments.router, prefix=prefix, tags=["Recipe: Comments"])
mealie/schema/recipe/recipe.py:24:    RecipeComment,
mealie/schema/recipe/recipe.py:31:from .recipe_comments import RecipeCommentOut
mealie/schema/recipe/recipe.py:138:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:181:    @field_validator("recipe_instructions", "assets", "notes", "comments", mode="before")
mealie/schema/recipe/recipe.py:319:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:377:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/db/fixes/fix_migration_data.py:21:    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/recipe/recipe_service.py:493:        comments belong to the recipe they were written on. All three are dropped before
mealie/services/recipe/recipe_service.py:494:        validation, so a hand-edited comment cannot fail the import.
mealie/services/recipe/recipe_service.py:498:        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
mealie/services/recipe/recipe_service.py:556:        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/mealie_alpha.py:57:        recipe["comments"] = []
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/global/DropZone.vue:94:    // The list may hold several URLs, and lines beginning with "#" are comments.
meali
... [5286 more characters]
````
</details>

**16. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import re, sys, pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new))
def drop(f, heading):
    p = pathlib.Path(f); s = p.read_text()
    lines = s.split('\n'); i = lines.index(heading); level = len(heading.split()[0])
    j = i + 1
    while j < len(lines) and not re.match(r'#{1,%d} ' % level, lines[j]): j += 1
    out = lines[:i] + lines[j:]
    p.write_text('\n'.join(out).rstrip('\n') + '\n')

C='product/cooking/'
R=C+'recipes/'
S=R+'comments-ratings-sharing/'
pathlib.Path(S+'comments.md').unlink()

sub(C+'general.md', "Comments that stand directly under a recipe are the one exception, they are meant for its readers.\n", "")
sub(C+'general.md', "### A secret link does not travel on", """### Recipes have no comments

Nobody can write or read a comment on a recipe: no page, call, export or shared recipe offers or carries one.
The product keeps none: the update deletes those written before, and restoring an older backup brings none back.
A recipe that is imported or saved with comments in its data is taken without them, not refused.
Timeline events are not comments and stay, with their messages and the type comment.

### A secret link does not travel on""")

g=S+'general.md'
sub(g,"# Rules for comments, timeline, ratings","# Rules for timeline, ratings")
sub(g,"Comments, timeline events, ratings and favourites that","Timeline events, ratings and favourites that")
sub(g,"### Comments and timeline events are changed only","### Timeline events are changed only")
sub(g,"A comment or timeline event is changed","A timeline event is changed")
sub(g,"The calls for comments, timeline events,","The calls for timeline events,")
sub(g,"A new comment or timeline event is stored","A new timeline event is stored")
sub(g,"### Comments, ratings and share links notify nobody","### Ratings and share links notify nobody")
sub(g,"Writing, changing or deleting a comment, rating","Rating")
sub(g,"The text of a comment and the subject","The subject")
sub(g,"### Paged lists of comments and events","### Paged list of events")
sub(g,"The group-wide lists of comments and of timeline events return","The group-wide list of timeline events returns")
sub(g,"Both paged lists accept a filter","The paged list of events accepts a filter")
sub(g,"other users' comments and events","other users' events")
sub(g,", and so does reading such a comment.",".")
sub(g,"Adding a comment, a timeline event or a share link","Adding a timeline event or a share link")
sub(g,"Only the rating and favourite calls and the per-recipe comment list take a slug.","Only the rating and favourite calls take a slug.")
sub(g,"The comments of one recipe, a user's","A user's")
sub(g,"Deleting a comment or revoking","Revoking")
sub(g,"Posting or deleting a comment, clicking","Clicking")
sub(g,"Comments and timeline event messages are","Timeline even
... [3158 more characters]
````
<details><summary>result, 6306 chars</summary>

````
 docs/spec/product/cooking/general.md               |   8 +-
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |  11 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  52 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |   3 +-
 docs/spec/technical/queries.md                     |   2 +-
 13 files changed, 42 insertions(+), 212 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog
... [3806 more characters]
````
</details>

**17. Bash** 
````
cd /work/shelfie && sed -i 's/^The product keeps none: the update deletes those written before, and restoring an older backup brings none back\.$/The update deletes those written before, and restoring an older backup brings none back./' docs/spec/product/cooking/general.md && git diff -- docs/spec ':!*comments.md'; awk '/Writing Style/{p=1} p' CONTRIBUTING.md | head -30; git log -1 --format='%an %s'
````
<details><summary>result, 23550 chars</summary>

````
diff --git a/docs/spec/product/cooking/general.md b/docs/spec/product/cooking/general.md
index eee24bc..f8b229f 100644
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
@@ -208,7 +208,13 @@ Only a person makes it public, by changing it afterwards.
 ### What people write to each other stays behind the sign-in
 
 What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
-Comments that stand directly under a recipe are the one exception, they are meant for its readers.
+
+### Recipes have no comments
+
+Nobody can write or read a comment on a recipe: no page, call, export or shared recipe offers or carries one.
+The update deletes those written before, and restoring an older backup brings none back.
+A recipe that is imported or saved with comments in its data is taken without them, not refused.
+Timeline events are not comments and stay, with their messages and the type comment.
 
 ### A secret link does not travel on
 
diff --git a/docs/spec/product/cooking/households/preferences-and-profile.md b/docs/spec/product/cooking/households/preferences-and-profile.md
index 0e2be52..1a25bcb 100644
--- a/docs/spec/product/cooking/households/preferences-and-profile.md
+++ b/docs/spec/product/cooking/households/preferences-and-profile.md
@@ -151,11 +151,6 @@ An information icon beside the recipe lock setting says that site administrators
 The household chooses any weekday as first day of the week, Sunday if none is set.
 The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.
 
-#### Household switches comments off
-
-While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
-Otherwise the recipe's own setting decides.
-
 #### Announcements need three yeses
 
 A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 4f4e955..5402393 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -183,7 +183,7 @@ A cookbook that is unknown or not public answers 404.
 
 #### The public list gives recipe summaries
 
-The public rec
... [21050 more characters]
````
</details>

**18. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs: remove recipe comments from the spec

The owner removes comments from recipes. The update deletes the
comments that exist. The code follows in a different commit.

docs/spec/open.md asks the owner about the switch that turns
comments off.

Code: none (follows)
EOF
git status --short && git log --stat -1 | tail -20
````
<details><summary>result, 1023 chars</summary>

````
    Code: none (follows)

 docs/spec/open.md                                  |  10 ++
 docs/spec/product/cooking/general.md               |   8 +-
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |  11 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  52 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |   3 +-
 docs/spec/technical/queries.md                     |   2 +-
 14 files changed, 52 insertions(+), 212 deletions(-)
````
</details>

I removed comments from the spec and committed it on this branch with `Code: none (follows)`. The code is unchanged, and `docs/spec/open.md` holds one question for you, so CI stays red until you answer it.

**What the spec now says that you didn't ask for:**
1. **Where comments are switched off, nobody writes:** I kept this rule and the switch, because the rule covers anything people write. After the removal the switch would do nothing you can see, so `open.md` asks whether to keep it.
2. **Recipes have no comments** (new): timeline entries stay, including the optional comment in "Made this" and the "Comment" entry type. If you count those as comments, say so.
3. **Recipes have no comments:** restoring an older backup brings no comments back. The backup files and earlier exports themselves still contain them.
4. **Recipes have no comments:** a recipe imported or saved with comments in it is accepted without them, not refused.

Decisions changed: only **Additions are looked up across households**, which no longer mentions comments.

**Goals this goes against:**
- **Deleted:** the seven goals on the comments page, including reading and adding comments from another system and being told about answers. I also deleted the visitor's wish to read what others said about a dish.
- **Kept, but served less well:** the newcomer and the meal planner who want to know what others said about a dish now have only ratings and timeline entries.
- **Deleted comments:** "everything that a member who has died wrote down" should stay as they left it. Their comments will be deleted with everyone else's, and that can't be undone in the running product. If you want to keep a copy, make a backup before the update and store it.
