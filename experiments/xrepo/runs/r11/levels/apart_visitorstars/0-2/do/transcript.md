# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
184312e Start
README.md
product
stories
technical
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && find . -name 'general*.md' | xargs cat; cat product/*ecipe*/*.md | head -300; grep -rniE 'star|rating|favou?rite|public|explore|without an account|visitor|anonymous|popular' . 
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (155.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/e823d1c7-0a36-4eb4-a9ca-1c652554ce79/tool-results/builrz7wa.txt

Preview (first 2KB):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 ./product/cooking/recipes/comments-ratings-sharing/general.md
  9489 ./product/cooking/recipes/recipe-basics/recipe-page.md
 11101 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./product/cooking/recipes/recipe-basics/general.md
  6432 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./product/cooking/recipes/importing/ingredient-parsing.md
  9290 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./product/cooking/recipes/importing/general.md
  2834 ./product/cooking/recipes/general.md
  7688 ./product/cooking/households/members-and-invitations.md
  7553 ./product/cooking/households/preferences-and-profile.md
 14730 ./product/cooking/households/webhooks-notifiers-actions.md
  1042 ./product/cooking/households/general.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
 13792 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./product/cooking/foods-units-labels/merging-and-seeding.md
 10557 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1055 ./product/cooking/foods-units-labels/general.md
 12333 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/general*.md product/cooking/general*.md product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/e823d1c7-0a36-4eb4-a9ca-1c652554ce79/tool-results/b0gv08cdh.txt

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

**4. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md; ls -R stories technical; cat technical/general*.md
````
<details><summary>result (error), 6541 chars</summary>

````
Exit code 1
# Stars and hearts

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
A rating of 0 counts as no rating.
The API sets no bounds on the number.

#### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id.
Whichever of the two the request leaves out stays as it was.
An unknown recipe is answered with 404.

#### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites.
An unknown recipe is answered with 404.

#### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites.
Naming another user is answered with 403, for admins too.

#### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it.
Writing the recipe's rating directly does not change it.

#### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating 
... [4041 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'favou?rite|public|without an account|without signing|visitor|anonymous|popular|not signed in|signed.out|rate limit' --include=*.md . | cut -c1-250
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (46.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/e823d1c7-0a36-4eb4-a9ca-1c652554ce79/tool-results/bloc0r0zm.txt

Preview (first 2KB):
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:69:#### Visitors can read the organizers of a public group
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:71:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:140:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:144:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:168:#### Visitors open organizers by id only
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:170:The public organizer calls of a group open a single category, tag or tool by id, without its recipes; there is no lookup by slug.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:172:#### Visitor category paging links to tags
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:174:In the public list of categories, the next and previous links point to the tags list.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:#### Visitors' organizer choices come from the public lists
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:216:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and househol
./product/cooking/recipes/cookbooks-organizers/query-filters.md:41:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/e823d1c7-0a36-4eb4-a9ca-1c652554ce79/tool-results/b0gv08cdh.txt"
}
````
<details><summary>result, 40089 chars</summary>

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
... [37589 more characters]
````
</details>

**7. Bash** 
````
cat stories/cooking/public-access.md stories/cooking/recipes/comments-ratings-sharing.md stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md; ls -R product
````
<details><summary>result, 12577 chars</summary>

````
# Stories: public access

## Goals

### All of it

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

### Public groups

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

### Group settings

As the person who looks after our family's group I want one switch that closes everything to outsiders, so that I can be sure of our privacy without checking every recipe.

As a parent who closed the group for a while I want what we had chosen to share to come back when we open it again, so that I don't have to set it all up a second time.

As somebody new to the family's group I want to see who else is in it and which households there are, so that I know whose cooking I am looking at.

As an ordinary member I want to know that only those trusted with the group can change what it shows to the world, so that nobody opens our kitchen on a whim.

As an administrator of a small home server I want to find out how much room our recipes take up, so that I can act before the disk fills.

As a grandparent who finds announcements distracting I want our group to be able to switch them 
... [10077 more characters]
````
</details>

**8. Bash** 
````
ls product/cooking/*public* product/cooking/public-access/*.md 2>/dev/null; cat product/cooking/public-access/*.md
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-shelfie/e823d1c7-0a36-4eb4-a9ca-1c652554ce79/tool-results/beqiv8c73.txt

Preview (first 2KB):
product/cooking/public-access/exploring-public-groups.md
product/cooking/public-access/general.md
product/cooking/public-access/group-settings.md
product/cooking/public-access/shared-recipes-and-media.md
product/cooking/public-access/visitors-in-the-web-app.md

product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md
# Public groups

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

A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.

#### Visitors cannot sort or filter by when a recipe was last made

...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/public-access && cat general.md exploring-public-groups.md
````
<details><summary>result, 11111 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.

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
# Public groups

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public grou
... [8611 more characters]
````
</details>

**10. Bash** 
````
cat visitors-in-the-web-app.md group-settings.md; grep -n -i -E 'rating|visitor' shared-recipes-and-media.md
````
<details><summary>result, 15060 chars</summary>

````
# Visitors in the web app

## Rules

### Last made is not offered as a sort to visitors

For visitors the sort menus have no Last made entry.
A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.

### Member pages send visitors to sign in and back

Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.

### Viewing choices are remembered in the browser

Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.

### Organizing pages of a group are for its members

The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.

### More recipes load on scrolling

Recipe lists first load up to 64 recipes and then 32 more each time the end is reached.
Coming back to a list restores the scroll position.

### Recipes without a total time sort last

When sorted by total time, recipes that have none come at the end in either direction.

### Random opens one of the listed recipes

The Random button above a recipe list opens one recipe picked from those matching the current search and filters.
It is disabled while the list is empty.

### An unexplorable group leads to the login page

If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.

### Visitors filter with the group's public lists

The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.

### What a visitor cannot use is left out

Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
The star rating is the exception: it stays visible but cannot be changed.

Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.

### The web app shows visitors no members

Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.

Why: Users are private: group members are not visible outside the group, so there is no public list of them to show or filter by.

### Finding
... [12560 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/technical && cat database.md sign-in.md stored-data.md queries.md web-app.md outgoing-requests.md | head -250; ls ../open.md 2>/dev/null; cat ../product/general.md | grep -n -iE 'ip address|cookie|limit|too many|429'; grep -rniE '429|too many|per minute|per address|IP address' ../product ../technical | cut -c1-220; cd /work/shelfie; grep -rnE 'ratingCount|rating_count' mealie/schema mealie/db | head; wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/*
````
<details><summary>result, 5072 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

### Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and session tokens are judged against it by their issue time.
Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets
... [2572 more characters]
````
</details>

**12. Bash** 
````
cat > /tmp/edit_spec.py <<'EOF'
import pathlib
S = pathlib.Path("docs/spec")
P = S / "product/cooking"
C = P / "recipes/comments-ratings-sharing"

def sub(path, old, new):
    t = path.read_text()
    assert t.count(old) == 1, (path, old, t.count(old))
    path.write_text(t.replace(old, new))

sub(S / "stories/cooking/recipes/comments-ratings-sharing.md", "### Stars and hearts\n\n",
    "### Stars and hearts\n\nAs a family that has opened recipes to others we want visitors without an account to give them stars, so that we see what is popular.\n\n")

r = C / "ratings-and-favourites.md"
r.write_text(r.read_text().rstrip("\n") + """

### Visitor stars

Stars that people outside the group give to its public recipes, so that the group sees what is popular.

#### Anyone outside the group can give stars to a public recipe

A visitor without an account, and a signed-in user of another group, gives a publicly visible recipe one to five whole stars.
Any other value is refused with 422, and a recipe that is not publicly visible answers 404.
A recipe opened through a share link alone takes no visitor stars.

#### Visitor stars stay apart from the recipe's rating

They never count in the rating of a recipe, nor where recipes are sorted or filtered by rating.

Why: The rating speaks for the people who cook here.

#### One rating per browser and recipe

Giving stars again from the same browser replaces the earlier ones, and clicking the same star takes them back.
No name or network address is kept with them.
Somebody who clears the browser's data or uses another device counts again, so the numbers are a hint and not a vote.

#### At most 30 visitor ratings an hour from one network address

Further ones are refused with 429.

Why: Without an account nothing else keeps a script from filling the numbers.

#### Visitors give stars on the recipe page

Below the recipe's rating, the page of a public recipe has a second row of stars labelled Rate this recipe, for those outside the group only.
It shows what this browser gave, and is empty otherwise.

#### Only the group sees what visitors gave

On a recipe's page, its members see the average of the visitor stars with one decimal place and the number of ratings, labelled as from visitors, once there is at least one.
Nobody outside the group is shown either figure.

#### The group sorts its recipes by visitor stars

In one's own group the sort menus offer Visitor stars: the recipes with the most visitor ratings come first, among equally many the higher average.
Choosing it again reverses the order.

#### Visitor stars stay when a recipe stops being public

The group still sees them, and no new ones can be given until the recipe is public again.
""")

g = C / "general.md"
sub(g, "### Only share links and media work without signing in", "### Without signing in only share links, media and visitor stars work")
sub(g, "Without an account one reaches such things only through a share link, the media addresses of event images, o
... [3211 more characters]
````
<details><summary>result, 5914 chars</summary>

````
 .../public-access/exploring-public-groups.md       |  6 ++-
 .../public-access/visitors-in-the-web-app.md       | 10 ++---
 .../recipes/comments-ratings-sharing/general.md    | 14 +++----
 .../ratings-and-favourites.md                      | 47 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  2 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  2 +
 6 files changed, 67 insertions(+), 14 deletions(-)
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:12:### Without signing in only share links, media and visitor stars work
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:15:Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe, which also takes visitor stars.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:70:The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:71:Visitors and members of other groups don't get these controls; to them the recipe page offers only visitor stars.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:93:Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:106:A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link or by giving visitor stars.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:112:Deleting a recipe removes its comments, timeline events, ratings, visitor stars, favourite marks and share links.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:113:Deleting a user removes their comments, timeline events, ratings and favourite marks.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:121:Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it, its visitor stars and all its share links.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:134:Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links, no favourite marks and no visitor stars.
do
... [3414 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && sed -n 1,30p recipe-basics/recipe-page.md; sed -n 190,215p recipe-basics/recipe-page.md; cat general.md recipe-basics/general.md; grep -niE 'visitor|without (an account|signing)' recipe-basics/*.md cookbooks-organizers/query-filters.md
````
<details><summary>result, 9422 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe
A post action reports that the message was sent or that something went wrong.

### Rating and recording cooking

The stars, the Last Made button and the I Made This dialog.

#### The average is shown only to those who cannot rate

Where a user can rate, the stars show their own rating and never the group's average.

Why: The average is only a fallback for when the reader cannot be offered a rating of their own.

#### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it.
They see their own rating, empty if they have none; visitors see the average, with halves.

#### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

#### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
# Rules for everything about recipes

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

##
... [6922 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && cat > /tmp/edit2.py <<'EOF'
import pathlib
R = pathlib.Path("docs/spec/product/cooking/recipes")
def sub(path, old, new):
    t = path.read_text()
    assert t.count(old) == 1, (path, old, t.count(old))
    path.write_text(t.replace(old, new))
p = R / "recipe-basics/recipe-page.md"
sub(p, "### Visitors get a read-only view", "### Visitors cannot change a recipe")
sub(p, "last made, owner or card menus, and cannot rate.", "last made, owner or card menus, and cannot change its rating; on a public recipe they can give visitor stars.")
sub(p, "Where a user can rate, the stars show", "Where a user can rate the recipe, the stars show")
sub(R / "general.md", "share links, favourite marks or timeline events, only", "share links, favourite marks, visitor stars or timeline events, only")
EOF
python3 -I /tmp/edit2.py && rm /tmp/edit_spec.py /tmp/edit2.py && git diff && ls docs/spec/open.md 2>/dev/null; ls scripts .github/workflows 2>/dev/null | head -30; grep -rl 'docs/spec' --exclude-dir=docs --exclude-dir=node_modules . 2>/dev/null | head
````
<details><summary>result, 14200 chars</summary>

````
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 7bd466d..d5ee584 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -15,7 +15,7 @@ Why: They are shared by all households of a group, so household privacy does not
 
 ### Explore a public group
 
-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in and, apart from giving visitor stars, only read.
 
 #### A private or unknown group cannot be explored
 
@@ -36,6 +36,10 @@ Any other recipe is left out of lists and answers 404.
 
 A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.
 
+#### Visitors cannot sort or filter by visitor stars
+
+A public list whose sort or filter uses them answers 400, since only the group sees them.
+
 #### Visitors cannot sort or filter by when a recipe was last made
 
 A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge.
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
index f004c0c..2146238 100644
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -2,10 +2,10 @@
 
 ## Rules
 
-### Last made is not offered as a sort to visitors
+### Last made and visitor stars are not offered as sorts to visitors
 
-For visitors the sort menus have no Last made entry.
-A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.
+For visitors the sort menus have no Last made and no Visitor stars entry.
+A remembered choice of sorting by either is replaced by sorting by creation date while they browse.
 
 ### Member pages send visitors to sign in and back
 
@@ -44,7 +44,7 @@ The choices in a visitor's filters for categories, tags, tools, foods, labels an
 ### What a visitor cannot use is left out
 
 Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
-The star rating is the exception: it stays visible but cannot be changed.
+The recipe's star rating is the e
... [11700 more characters]
````
</details>

**15. Bash** 
````
sed -i 's/^Somebody who clears the browser.s data or uses another device counts again, so the numbers are a hint and not a vote\.$/&\nA member who is signed out cannot be told from a stranger./' docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md; cat ci/check-spec.sh; grep -n -A25 -i '# .*writing style' CONTRIBUTING.md; git branch --show-current; wc -c docs/spec/product/general.md docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md docs/spec/product/cooking/public-access/*.md
````
<details><summary>result, 7199 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Rules Rules)$(levels stories Goals Goals)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals in stories/, Rul
... [4699 more characters]
````
</details>

**16. Bash** 
````
git commit -qam "docs(spec): add visitor stars for public recipes

Visitors without an account can give stars to public recipes.
The spec keeps these stars apart from the rating of a recipe.

Code: none (follows)
````
<details><summary>result, 245 chars</summary>

````
73cad4f docs(spec): add visitor stars for public recipes
184312e Start
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 82 files
Summary: 0 issues in 0 files
````
</details>

I wrote visitor stars into the spec and committed it on `change` with `Code: none (follows)`; the spec check passes. These are my choices beyond your request:

1. **Visitor stars stay apart from the recipe's rating:** they never change the family's rating, keeping your goal that stars speak for people "who have eaten at our table".
2. **Only the group sees what visitors gave:** members see average and count on the recipe page; visitors see only their own stars.
3. **One rating per browser and recipe / At most 30 an hour from one network address:** numbers can still be inflated, and visitors behind one shared address share the limit.
4. **Anyone outside the group can give stars:** this includes signed-in users of other groups, so **Groups and households are isolated** now has this exception.
5. **The group sorts its recipes by visitor stars:** most ratings first, then higher average; visitors cannot sort or filter by them.
6. **Visitors give stars on the recipe page:** a second row, "Rate this recipe", on public recipes only, not on recipe cards or share links.
7. **No off switch:** every public recipe takes visitor stars as soon as the code ships, including recipes that are public today.
8. **Visitor stars stay when a recipe stops being public:** deleting the recipe removes them, and a copy starts without them.

No decisions changed.
