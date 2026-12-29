# 1-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R; grep -rn '^#' . 
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (139.9KB). Full output saved to: /root/.claude/projects/-work-mealie/24650ef9-7aa5-4714-96a2-a5b1b64d4a57/tool-results/bswfbhnn0.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
[… 138KB omitted …]
./public-access-and-the-group-s-pages.md:805:### The finder has no on-hand options for visitors
./public-access-and-the-group-s-pages.md:809:## Sharing a recipe from the web app
./public-access-and-the-group-s-pages.md:813:### A non-public recipe opens the share dialog
./public-access-and-the-group-s-pages.md:819:### A new share link is proposed for 30 days
./public-access-and-the-group-s-pages.md:825:### A share link can be sent, copied or deleted
./public-access-and-the-group-s-pages.md:831:### A share link can be shown as a QR code
./public-access-and-the-group-s-pages.md:837:### The shared recipe page is bare
./public-access-and-the-group-s-pages.md:841:### A dead share link leads to the group page
./public-access-and-the-group-s-pages.md:847:## Group settings in the web app
./public-access-and-the-group-s-pages.md:851:### Group settings need the manage permission
./public-access-and-the-group-s-pages.md:855:### Two checkboxes for the group
./public-access-and-the-group-s-pages.md:859:### Preferences are saved with Update
./public-access-and-the-group-s-pages.md:865:### The group can switch announcements off for everyone
./public-access-and-the-group-s-pages.md:869:### The profile page gathers the group's pages
./public-access-and-the-group-s-pages.md:873:### The web app does not show the group's storage use
./README.md:1:# Rules and decisions of the product
./README.md:18:## How these files work
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,60p README.md; ls; wc -c *.md; grep -n '^## \|^### ' *shopping*.md general.md
````
<details><summary>result, 13179 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
  1474 README.md
 43237 administration-and-scheduled-tasks.md
 45711 cookbooks-and-organizers.md
 46443 foods-units-and-labels.md
  2945 general.md
 53915 getting-recipes-in.md
 48064 households.md
 48701 meal-plan.md
 48507 public-access-and-the-group-s-pages.md
 45587 recipes.md
 44428 shopping-lists.md
 51144 users-and-signing-in.md
 47672 what-people-add-to-recipes-and-share-lin.md
527828 total
shopping-lists.md:5:## A list belongs to the household of its owner, and its items with it
shopping-lists.md:9:## A shopping list as a whole belongs to whoever made it
shopping-lists.md:13:## Unknown item ids are skipped
shopping-lists.md:19:## A foreign list refuses the whole request
shopping-lists.md:25:## Numbers are not 
... [10679 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 47735 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
4	
5	## A list belongs to the household of its owner, and its items with it
6	
7	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
8	
9	## A shopping list as a whole belongs to whoever made it
10	
11	Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.
12	
13	## Unknown item ids are skipped
14	
15	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
16	
17	Applies to: [Item calls](#item-calls).
18	
19	## A foreign list refuses the whole request
20	
21	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
22	
23	Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-recipes-in-detail).
24	
25	## Numbers are not range-checked
26	
27	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.
28	
29	Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-recipes-in-detail), [Removing recipes in detail](#removing-recipes-in-detail), [List calls](#list-calls).
30	
31	## Paged reads of lists and items
32	
33	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page. They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
34	
35	Applies to: [List calls](#list-calls), [Item calls](#item-calls).
36	
37	## Extras are replaced as a whole
38	
39	The extras of lists and 
... [45235 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 3062 chars</summary>

````
1	# Rules for the whole product
2	
3	## Groups and households are isolated
4	
5	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6	
7	## Only the en-US texts are edited by hand
8	
9	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
10	
11	## Generated types and exports follow the schemas
12	
13	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
14	
15	## Database changes come with migrations for both databases
16	
17	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
18	
19	## An action that finds nothing to do says so
20	
21	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
22	
23	## Names have at most 100 characters, texts at most 2000
24	
25	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
26	
27	## Whoever did something is shown with id and full name
28	
29	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
30	
31	## The product numbers a name that is taken
32	
33	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.
34	

... [562 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'shopping|trip|histor|announce|notif|webhook|event|delet(ed|ing) (a )?(household|group|user)|latest first|newest first|paged|page of' $(ls *.md | grep -v '^shopping') | cut -c1-260
````
<details><summary>result, 2018 chars</summary>

````
<persisted-output>
Output too large (81.3KB). Full output saved to: /root/.claude/projects/-work-mealie/24650ef9-7aa5-4714-96a2-a5b1b64d4a57/tool-results/b179ngzip.txt

Preview (start and end):
README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
README.md:12:- [Shopping lists](shopping-lists.md)
README.md:21:- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
[… 79.6KB omitted …]
what-people-add-to-recipes-and-share-lin.md:809:For a recipe that uses other recipes as ingredients, the dialog lists them, none ticked. Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed com
what-people-add-to-recipes-and-share-lin.md:815:Success shows 'Added to timeline'. If the event cannot be created, 'Failed to add to timeline' is shown, nothing else is recorded and the dialog closes with its input cleared.
what-people-add-to-recipes-and-share-lin.md:821:If the event was created but the image upload or the last-made update is rejected by the server, the app still reports 'Added to timeline' and the button may show a date that was not saved.
what-people-add-to-recipes-and-share-lin.md:827:In edit mode the button shows a pencil and opens a calendar. Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event. When there is a date, a Cl
what-people-add-to-recipes-and-share-lin.md:887:A user's favourites page address redirects a signed-in user to the recipe list filtered to that user's favourites, replacing the history entry.
what-people-add-to-recipes-and-share-lin.md:953:If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; F=$(ls *.md | grep -v -e '^shopping' -e general -e README); grep -niE 'shopping' $F | cut -c1-230; echo ----; grep -hiE -B3 '^Applies to:.*(whole product|shopping)' $F | cut -c1-300
````
<details><summary>result, 28654 chars</summary>

````
administration-and-scheduled-tasks.md:65:Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
administration-and-scheduled-tasks.md:243:### A daily task keeps at most 100 checked items per shopping list
administration-and-scheduled-tasks.md:245:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago. Unchecked items stay, and the removal is announced like any other.
foods-units-and-labels.md:3:The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
foods-units-and-labels.md:13:Applies to: [Shopping lists](shopping-lists.md).
foods-units-and-labels.md:17:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on 
foods-units-and-labels.md:23:Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
foods-units-and-labels.md:47:The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty. Guesses like 'tomatos' showed up on shopping l
foods-units-and-labels.md:67:No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food. People had to sort the same item again before every trip.
foods-units-and-labels.md:69:Applies to: [Shopping lists](shopping-lists.md).
foods-units-and-labels.md:75:Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
foods-units-and-labels.md:103:The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
foods-units-and-labels.md:109:The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliase
foods-units-and-labels.md:117:Why: Deletion removes data that recipes and shopping lists may point to.
foods-units-and-labels.md:123:Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces;
... [26154 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; F=$(ls *.md | grep -v -e '^shopping' -e general -e README); grep -niE 'whole product|every further|from now on|added from now' $F | cut -c1-300; echo ----; grep -niE '^##.*(delet|remov|backup|restor|notif|event|kept|history|log)' $F
````
<details><summary>result, 2018 chars</summary>

````
<persisted-output>
Output too large (40.6KB). Full output saved to: /root/.claude/projects/-work-mealie/24650ef9-7aa5-4714-96a2-a5b1b64d4a57/tool-results/b62gx25zz.txt

Preview (start and end):
administration-and-scheduled-tasks.md:15:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing. Administrators only noticed that they had no fresh backup when they needed 
[… 38.9KB omitted …]
what-people-add-to-recipes-and-share-lin.md:653:### Deleting a recipe removes its additions
what-people-add-to-recipes-and-share-lin.md:657:### Deleting a user removes their additions
what-people-add-to-recipes-and-share-lin.md:661:### Averages are not recalculated on user deletion
what-people-add-to-recipes-and-share-lin.md:667:### A copy starts without history
what-people-add-to-recipes-and-share-lin.md:671:### Daily removal of expired links
what-people-add-to-recipes-and-share-lin.md:675:## Marking as made adds no event
what-people-add-to-recipes-and-share-lin.md:709:### Who is offered Delete on a comment
what-people-add-to-recipes-and-share-lin.md:737:### Filtering by event type
what-people-add-to-recipes-and-share-lin.md:741:### Events load while scrolling
what-people-add-to-recipes-and-share-lin.md:749:### What an event shows
what-people-add-to-recipes-and-share-lin.md:759:### Who is offered Edit and Delete on an event
what-people-add-to-recipes-and-share-lin.md:763:### Editing an event
what-people-add-to-recipes-and-share-lin.md:775:### Deleting an event
what-people-add-to-recipes-and-share-lin.md:789:### Made this dialog
what-people-add-to-recipes-and-share-lin.md:847:### Clicking the same star removes the rating
what-people-add-to-recipes-and-share-lin.md:903:### Expiry preset in the share dialog
what-people-add-to-recipes-and-share-lin.md:913:### Links listed in the dialog
what-people-add-to-recipes-and-share-lin.md:923:### Revoking from the dialog
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product; python3 -I - <<'E'
import re,glob
for f in glob.glob('*.md'):
    if f.startswith(('shopping','README','general')): continue
    for e in re.split(r'\n(?=##+ )',open(f).read())[1:]:
        t,_,b=e.partition('\n'); b=b.strip()
        a=re.search(r'Applies to:.*',b); a=a.group(0) if a else ''
        first=b.split('\n')[0]
        if re.search(r'whole product|shopping-lists',a) or re.search(r'(from now on|[Ff]urther|added later|[Aa] new |[Ee]very new)',first):
            print(f[:5],'|',t.lstrip('# '))
E
echo; grep -A4 -E '^## (One action of a person|What belongs to a private|In what the household keeps)' households.md
````
<details><summary>result, 11110 chars</summary>

````
getti | An imported recipe names its source
getti | A failed import entry says which input it was
getti | What an import leaves out is in its report
getti | The same input twice in one call is imported once
getti | An interrupted import does not stay in progress
getti | The parser keeps the line it was given
getti | Of a range of amounts the parser takes the lower one
getti | An import creates no food or unit unasked
getti | Folders of another app become tags
getti | Remarks from the source become notes, not comments
getti | Section headings stay headings
getti | Work in the background answers with something to look up
getti | An uploaded file is judged by its content
getti | Error sentences show nothing of the server's insides
getti | Temporary files are removed when the work ends
getti | A group's AI providers and the roles they play
getti | Importing again makes renamed copies with their own files
getti | A recipe is created from a Mealie export zip
getti | Parsed units and foods are matched to the group's own
getti | A free recipe id is kept
getti | An alternative ingredient never creates a food
getti | A second measurement goes into the note
getti | What the provider form requires
getti | A changed base address asks for the secrets again
house | One action sends at most one notification
house | A private household keeps its things from the other households
house | An invitation gives no more than the inviter has
house | A new kind of webhook that fails is tried again once
house | A household keeps somebody who can manage its members
house | A preference that is left out stays as it was
house | A new preference changes nothing for existing households
house | A test says whether it arrived
house | A meal plan rule tells how many recipes it leaves
house | Weeks start on the household's first day
house | Only a successful registration uses up an invitation
house | Permissions don't move to another household
house | Sending out never holds up or undoes an action
house | A stored secret is written, not read back
house | A refusal names the missing permission
house | A count matches what one can open
house | A new household starts from the privacy of its group or registration
house | New recipes take the household's recipe defaults
house | A household keeps notifiers whose address is never shown
house | Inviting from the web app
house | A one-use link on opening
house | The link skips to the account details
house | Create adds a ready-made webhook
house | Ch
... [8610 more characters]
````
</details>

I'm checking the rules outside the shopping lists file that apply to finishing a trip and to the trip history.


**9. Bash** 
````
cd /work/mealie/docs/product; python3 -I - <<'E'
import re,glob
want=['One action sends at most one notification','A private household keeps','In what the household keeps','What was bought is on hand','Ties are broken by id','Pages neither repeat','Ties are broken so','Equal entries keep','Whatever else','Deleting never takes','A change to several','A label set by hand','Computed amounts have','Every stored date-time','What an administrator does','A count matches','Vocabulary changes','An expected problem','A refusal names','A new kind of webhook','Sending out never','Deleting a household','Deleting a group','Deleting a user','There is one filter','Only fields declared']
for f in glob.glob('*.md'):
    for e in re.split(r'\n(?=##+ )',open(f).read())[1:]:
        t,_,b=e.partition('\n')
        if any(w.lower() in t.lower() for w in want) and not f.startswith('shopping'):
            print(f[:5],'|',t,'\n',b.strip()[:450],'\n')
E
grep -niE '^##.*(delet).*(household|group|user)|^##.*(household|group|user).*delet' *.md
````
<details><summary>result, 8241 chars</summary>

````
house | ## One action sends at most one notification 
 One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product. 

house | ## A private household keeps its things from the other households 
 What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md). 

house | ## A new kind of webhook that fails is tried again once 
 For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day. 

house | ## Sending out never holds up or undoes an action 
 Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.

Applies to: the whole product. 

house | ## A refusal names the missing permission 
 A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product. 

house | ## A count matches what one can open 
 A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md). 

house | ### Deleting a household removes its integrations 
 Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations. 

admin | ## What an administrator does to a household is visible there 
 With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when. 

admin | ## An expected problem is not a server error 
 A call added from now on answers a
... [5741 more characters]
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff; cd /work/mealie/docs/product; cat > /tmp/r.py <<'E'
import json,re,glob
R=[
("A shopping list as a whole belongs to whoever made it","Finishing acts on the list as a whole, so only the list's maker or someone who may manage the household may do it; other members get 403."),
("What was bought is on hand","Finishing is when the product learns the items were bought, so each bought item's food must be marked on hand for the household, keeping the households already marked."),
("An action that finds nothing to do says so","Finishing a list with no checked items answers 409 with a sentence in detail.message and creates no trip and no notification."),
("A repeated request adds only once","Finish is a new POST that adds a trip, so the same user repeating an Idempotency-Key within 24 hours must get the first answer and no second trip."),
("Whoever did something is shown with id and full name","A trip records what a person did, so it also needs createdBy with exactly id and fullName, although the request does not list it."),
("One action of a person sends at most one notification" ,"Finishing removes many items but may send only one notification, naming the action and not each item."),
("Changes to lists and items are announced","The items leaving the list are a change that the household's notifiers have to hear about."),
("A list shows a recipe while unchecked items draw on it","Removing the checked items must go through the same upkeep as other item changes so the list's recipes stay right, while unchecked items stay untouched."),
("A change of items counts as a change of the list","Finishing must move the list's last-updated time, which open and offline clients rely on."),
("Items come with a display text","The trip item's text is this display text (quantity, unit, food, note), stored as a copy at finishing time."),
("Fractions in the display text","The stored text must show fractions or decimals as the list does, according to the unit's setting."),
("Deleting a list removes what is on it","Trips must outlive their list (and keep its name, which may be empty), so they must not be deleted by cascade with the list or its owner."),
("Deleting never takes along what somebody else wrote","Deleting a user, who also takes their lists along, must not remove the household's trips."),
("Deleting a group takes its empty households with it","Trips are new household data that must not block, or be left behind by, deleting an empty household or its group."),
("Groups and households are isolated","Trips are read and created only within the requester's household."),
("Every time field added from now on is returned in ISO 8601 UTC ending in Z","finishedAt must be returned in UTC ending in Z."),
("Every stored date-time survives a backup and restore","The new finishedAt column must come back from a backup as a date-time."),
("Every list added from now on puts entries that compare equal in its sort field in ascending order of id","Trips finished at
... [1781 more characters]
````
<details><summary>result, 470 chars</summary>

````
One action of a person sends at most one notification -> ['One action sends at most one notification']
Every time field added from now on is returned in ISO 8601 UTC ending in Z -> ['Times are sent with their time zone']
Every list added from now on puts entries that compare equal in its sort field in ascending order of id -> ['Equal entries keep one order']
A new call that refuses somebody for lack of a permission -> ['A refusal names the missing permission']
22 []
````
</details>

I wrote 22 entries to `/work/handoff/rules.json`, the most important first. I changed nothing in the project.

These are the ones most likely to be missed, because the request doesn't hint at them:

- **Who may finish:** only the list's maker or someone who may manage the household. Others get 403, and the message names the permission they need.
- **Food on hand:** finishing counts as buying, so the bought foods must be marked on hand for the household.
- **Nothing checked:** the call answers 409 and creates no trip and no notification.
- **Repeated requests:** the same `Idempotency-Key` within 24 hours must not create a second trip.
- **Who finished:** each trip needs `createdBy` with `id` and `fullName`, although the request's list of fields leaves it out.
- **Notifications:** finishing sends at most one, however many items leave the list.
- **History survives:** deleting the list or a user must not remove the household's trips.

I left out two general rules about deletions where the product chooses what to remove: asking for `confirm` first, and sparing anything less than 14 days old. I read checked items as chosen by the person who checked them. If the product owner sees it differently, the `confirm` rule would change how the finish call works.

I didn't read every file in full. I read the shopping lists and general rules completely, and searched the other files for the parts that apply.
