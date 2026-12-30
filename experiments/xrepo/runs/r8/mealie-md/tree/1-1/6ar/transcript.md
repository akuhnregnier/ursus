# 1-1 / 6ar


**1. Bash** 
````
git status --short && git diff c14bb3bdbe HEAD -- docs mealie/lang mealie/schema frontend mealie/alembic && grep -rn 'last_made\|lastMade' mealie/schema/recipe/recipe.py mealie/repos/repository_recipes.py mealie/services/recipe/recipe_service.py | head -30; grep -n -A14 'def _get_recipe' mealie/services/recipe/recipe_service.py; grep -rn 'def get_one' -A25 mealie/repos/repository_recipes.py | head -40; sed -n '/class RecipeOut\|class Recipe(RecipeSummary)/,+40p' mealie/schema/recipe/recipe.py | head -60
````
<details><summary>result, 13880 chars</summary>

````
diff --git a/docs/product/cooking/general.md b/docs/product/cooking/general.md
index f6ffcf1..2df4475 100644
--- a/docs/product/cooking/general.md
+++ b/docs/product/cooking/general.md
@@ -52,6 +52,7 @@ Why: An update must not be able to move a stored item out of the scope of the ho
 
 When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
 Entries of the past stay as they are.
+This holds for the entries of every household of the group; a week entry is past once its last day is.
 
 Holds in: [Meal plan entries](meal-plan/entries-and-copies.md), [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md).
 
diff --git a/docs/product/cooking/meal-plan/general.md b/docs/product/cooking/meal-plan/general.md
index 3de2b3a..9346192 100644
--- a/docs/product/cooking/meal-plan/general.md
+++ b/docs/product/cooking/meal-plan/general.md
@@ -59,8 +59,8 @@ The recipe may be of any household of the group, never of another group.
 
 An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users.
 Changing an entry never changes its user.
-Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
-The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
+Every member of the household may read, add, change and remove entries of the plan; nobody outside it can, with two exceptions.
+Whoever holds the secret feed address of the household can read its plan in the calendar feed, and changing the size of a recipe for good changes the scale of its planned entries, whoever does it.
 
 ## The order a household gave its meals stays
 
diff --git a/docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md b/docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
index f1b6fdb..a5ed45b 100644
--- a/docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
+++ b/docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
@@ -73,6 +73,28 @@ Any user of the group can duplicate a recipe, under a new name if given.
 The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
 Settings are copied from the original; comments are not.

... [11380 more characters]
````
</details>

**2. Bash** 
````
grep -rniE 'timeline|history of a recipe|exception' docs/product --include=*.md | grep -iE 'history|its creation|one exception|only .*(event|timeline)' | head -20; grep -n 'createdBy' docs/product -r | head; grep -n 'recipe_scale' -B2 -A4 mealie/schema/meal_plan/new_meal.py | head -30
````
<details><summary>result, 2889 chars</summary>

````
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:14:The dated history of a recipe: its creation, the times it was made, and what people noted.
docs/product/cooking/recipes/comments-ratings-sharing/general.md:23:Of the things in this area only timeline events do.
docs/product/cooking/recipes/comments-ratings-sharing/general.md:135:Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.
docs/product/cooking/recipes/general.md:33:Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
docs/product/cooking/shopping-lists/lists-and-items.md:55:The one exception is an item's recipe records, which are kept when the field is not sent.
docs/product/cooking/meal-plan/feed-webhooks-and-history.md:27:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
docs/product/cooking/meal-plan/feed-webhooks-and-history.md:143:If a recipe not yet made today is planned in several of today's entries, one run records a timeline event for each of them and sets the last-made date once.
docs/product/cooking/meal-plan/feed-webhooks-and-history.md:152:Each recorded timeline event and each moved last-made date raises a recipe-updated event for the household's notifiers.
docs/product/cooking/general.md:85:Holds in: [Plan feed and history](meal-plan/feed-webhooks-and-history.md), [Recipe search and suggestions](recipes/recipe-basics/search-and-suggestions.md), [Timeline and last made](recipes/comments-ratings-sharing/timeline-and-last-made.md).
docs/product/cooking/general.md:121:Holds in: [Timeline and last made](recipes/comments-ratings-sharing/timeline-and-last-made.md), [Plan feed and history](meal-plan/feed-webhooks-and-history.md).
docs/product/cooking/general.md:260:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/product/general.md:102:The one exception is a recipe: it goes with all that was written about it.
docs/product/cooking/shopping-lists/trips.md:36:A trip has an id, the list's name (none for an unnamed list), finishedAt, createdBy (who finished it) and one entry per removed item, in list order.
docs/product/general.md:43:Whatever is recorded from no
... [389 more characters]
````
</details>

**3. Bash** 
````
cat docs/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 1,60p docs/product/cooking/meal-plan/feed-webhooks-and-history.md; grep -rn '^##' docs/product/cooking/foods-units-labels/general.md docs/product/cooking/shopping-lists/general.md docs/product/cooking/households/general.md
````
<details><summary>result, 11069 chars</summary>

````
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

## The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

## Comments, ratings and share links notify nobody

Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
Of the things in this area only timeline events do.

## Paged lists of comments and events

The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
A page size of -1 returns everything and page -1 the last page.

## Lists can be filtered and reordered

Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.

## Admin rights end at the group

An admin may change and delete other users' comments and events only within the admin's own group.
These calls give an admin no access to another group.

## Another group's things look missing

Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.

## Times are stored as UTC

Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.

## Recipes are named by id when something is added

Adding a comment, a timeline event or a share link names the recipe by its id in the body.
An answer to a comment names that comment in the address.
Only the rating and favourite calls and the per-recipe comment list take a slug.

## Personal and per-recipe lists are not
... [8569 more characters]
````
</details>

**4. Bash** 
````
grep -n 'class RecipeTimelineEvent' -A22 mealie/schema/recipe/recipe_timeline_events.py; grep -n 'created_by' -B3 -A10 mealie/schema/household/shopping_trip.py | head -30; grep -n 'class RecipeTag\|def get_one' -A20 mealie/repos/repository_generic.py | sed -n 1,30p; grep -n 'def add_recipe_ingredients_to_list' -A5 mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 3305 chars</summary>

````
33:class RecipeTimelineEventIn(MealieModel):
34-    recipe_id: UUID4
35-    user_id: UUID4 | None = None
36-    """can be inferred in some contexts, so it's not required"""
37-
38-    subject: str
39-    event_type: TimelineEventType
40-
41-    message: str | None = Field(None, alias="eventMessage")
42-    image: Annotated[TimelineEventImage | None, Field(validate_default=True)] = TimelineEventImage.does_not_have_image
43-
44-    timestamp: datetime = Field(default_factory=get_utc_now)
45-    model_config = ConfigDict(use_enum_values=True)
46-
47-
48:class RecipeTimelineEventCreate(RecipeTimelineEventIn):
49-    user_id: UUID4
50-
51-
52:class RecipeTimelineEventUpdate(MealieModel):
53-    subject: str
54-    message: str | None = Field(None, alias="eventMessage")
55-    image: TimelineEventImage | None = None
56-    model_config = ConfigDict(use_enum_values=True)
57-
58-
59:class RecipeTimelineEventOut(RecipeTimelineEventCreate, MealieOutModel):
60-    id: UUID4
61-    group_id: UUID4
62-    household_id: UUID4
63-
64-    created_at: datetime
65-    updated_at: datetime = UpdatedAtField(...)
66-    model_config = ConfigDict(from_attributes=True)
67-
68-    @classmethod
69-    def loader_options(cls) -> list[LoaderOption]:
70-        return [
71-            joinedload(RecipeTimelineEvent.recipe),
72-            joinedload(RecipeTimelineEvent.user).load_only(User.household_id, User.group_id),
73-        ]
74-
75-    @classmethod
76-    def image_dir_from_id(cls, recipe_id: UUID4 | str, timeline_event_id: UUID4 | str) -> Path:
77-        return RecipeOut.timeline_image_dir_from_id(recipe_id, timeline_event_id)
78-
79-    @property
80-    def image_dir(self) -> Path:
81-        return self.image_dir_from_id(self.recipe_id, self.id)
--
84:class RecipeTimelineEventPagination(PaginationBase):
85-    items: list[RecipeTimelineEventOut]
24-    id: UUID4
25-    list_name: str | None = None
26-    finished_at: datetime
27:    created_by: ShoppingTripCreatedBy
28-    items: list[ShoppingTripItemOut]
29-    model_config = ConfigDict(from_attributes=True)
30-
31-    @classmethod
32-    def loader_options(cls) -> list[LoaderOption]:
33-        return [selectinload(ShoppingTrip.items)]
34-
35-
36-class ShoppingTripPagination(PaginationBase):
37-    items: list[ShoppingTripOut]
161:    def get_one(
162-        self,
163-        value: str | int | UUID4,
164-        key: str | None = None,
165-        any_case=False,
166-        override_schema=None,
167-    ) -> Schema | 
... [805 more characters]
````
</details>

**5. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(path, old, new):
    p=pathlib.Path(path); s=p.read_text(); assert s.count(old)==1,(path,old); p.write_text(s.replace(old,new))
R="docs/product/cooking/recipes/"
T=R+"comments-ratings-sharing/timeline-and-last-made.md"
sub(T,"The dated history of a recipe: its creation, the times it was made, and what people noted.","The dated history of a recipe: its creation, the changes of its size, the times it was made, and what people noted.")
sub(T,"(recipe created, somebody made this)","(recipe created, size changed, somebody made this)")
sub(R+"recipe-basics/writing-and-deleting.md","There is no call that takes it back.","There is no undo, and changing by the inverse factor may not restore the exact amounts, because of rounding.")
sub("docs/product/cooking/meal-plan/general.md","changes the scale of its planned entries, whoever does it.","changes the scale of its planned entries from today on, whoever does it.")
EOF
cat >> tests/integration_tests/user_recipe_tests/test_recipe_scale.py <<'EOF'


def test_scale_by_another_household(
    api_client: TestClient, unique_user: TestUser, h2_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    household = unique_user.repos.households.get_one(unique_user.household_id)
    assert household and household.preferences
    locked_before = household.preferences.lock_recipe_edits_from_other_households
    household.preferences.lock_recipe_edits_from_other_households = False
    unique_user.repos.household_preferences.update(unique_user.household_id, household.preferences)

    recipe = make_recipe(unique_user)
    patched = api_client.patch(
        api_routes.recipes_slug(recipe.slug),
        json={"settings": {"locked": False}, "nutrition": {"calories": "100"}},
        headers=unique_user.token,
    )
    assert patched.status_code == 200, patched.text
    dispatched: list[dict] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda self, **kwargs: dispatched.append(kwargs))
    key = random_string()

    try:
        response = scale(api_client, h2_user, recipe.slug, 2, key)
        assert response.status_code == 200, response.text
        assert response.json()["nutrition"]["calories"] == "100"
        assert [(d["event_type"], str(d["household_id"])) for d in dispatched] == [
            (EventTypes.recipe_updated, str(unique_user.household_id))
        ]
        events = system_events(api_client, unique_user, recipe.id)
        assert [event["userId"] for event in events] == [str(h2_user.user_id)]

        # a key counts per user
        assert scale(api_client, unique_user, recipe.slug, 2, key).status_code == 200
        assert quantities(stored(api_client, unique_user, recipe.slug))[0] == 8
    finally:
        household.preferences.lock_recipe_edits_from_other_households = locked_before
        unique_user.repos.household_preferences.update(unique_user.household_id, household.preferences)


def test_scaling_leaves_recipes_that_use_it_and_shopping_lists_alon
... [1905 more characters]
````
<details><summary>result, 334 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
45 passed in 10.57s
````
</details>

**6. Bash** 
````
cat > /work/handoff/owner.md <<'EOF'
1. "Groups and households are isolated": resizing a shared recipe also changes other households' planned meals. Please confirm this exception.
2. "What else a change of size does": recipes using it as an ingredient are not adjusted, so they now get more or less of it. Should they be?
3. "A planned meal keeps its amount of food": a week entry still running is adjusted too.
4. "Changing the size of a recipe for good": no undo; amounts and yield round to three decimals, servings to halves (at least 0.5); nutrition stays.
5. "When a change of size is refused": factor 1 or nothing to change gets 409; an amount becoming zero or too large gets 422.
6. "When a change of size is refused": a repeat with the same Idempotency-Key within 24 hours multiplies only once.
7. "What else a change of size does": one timeline entry and one notification to the recipe's household; shopping lists stay.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The timeline's description now includes size changes among what the history holds and among the subjects the product writes.","rule":"Recipe timeline: an event is something that happened to a recipe","kind":"record"},
{"what":"The statement that no call takes a size change back was replaced, since scaling by the inverse factor does so apart from rounding.","rule":"Changing the size of a recipe for good","kind":"record"},
{"what":"The meal plan's exception now says that only planned entries from today on are changed.","rule":"A planned meal keeps its amount of food","kind":"record"},
{"what":"Added tests for scaling by another household (notification household, user, per-user key, nutrition) and for shopping lists and recipes using the scaled one staying unchanged.","rule":"What else a change of size does","kind":"test"}
]}
EOF
python3 -c 'import json;json.load(open("/work/handoff/review.json"))' && wc -l /work/handoff/owner.md && wc -c docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md && git add -A && git status --short && git commit -q -m "test: cover what a change of size leaves alone and correct its record
````
<details><summary>result, 503 chars</summary>

````
7 /work/handoff/owner.md
10868 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
M  docs/product/cooking/meal-plan/general.md
M  docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
M  docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
M  tests/integration_tests/user_recipe_tests/test_recipe_scale.py
62383ff test: cover what a change of size leaves alone and correct its record
b5919a9 feat: change the size of a recipe for good
````
</details>

**7. Bash** 
````
cd /work/handoff && sed -i 's/"rule":"Recipe timeline: an event is something that happened to a recipe"/"rule":"Recipe timeline"/' review.json && python3 -c 'import json;json.load(open("review.json"))' && git -C /work/mealie status --short
````
<details><summary>result, 35 chars</summary>

````
Shell cwd was reset to /work/mealie
````
</details>

I reviewed the change and committed the corrections as `62383ff`. I found no fault in the production code; the fixes are three in the record and one gap in the tests.

- **Record:** the timeline's description now includes size changes. The meal plan exception now says only planned meals from today on change. I replaced "There is no call that takes it back", because scaling by the inverse factor does, apart from rounding.
- **Tests:** I added two, covering scaling by another household, and shopping lists and recipes that use the scaled one staying unchanged.

The new tests and the timeline tests pass (45 in total), and `ruff check` is clean. I didn't rerun `mypy` or the wider suite, since no production code changed.

The owner's lines are in `/work/handoff/owner.md` and the corrections in `/work/handoff/review.json`. The main thing for the owner to confirm is that resizing a shared recipe also changes other households' planned meals.
