# Group settings

## Rules

### A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out.
An older app that did not know a setting silently reset it.

### Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
A readable text alone cannot be added up or compared.

### The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.

#### A member reads their own group

GET /api/groups/self returns the signed-in user's group with its preferences.

#### Members see who else is in the group

Every signed-in user lists the users of their group, of all its households, and reads one by id or username.
Only ids, username and full name are given.
Anyone else is not found.

#### Members see the households of their group

Every signed-in user lists the households of their group, private ones included, and reads one by slug.
Households of other groups are not among them.

#### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is private and whether announcements show.
Only a user who may manage the group changes them; others get 403.
A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.

#### Members see how much storage the group's recipes use

GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB.
The total is only reported: the endpoint limits nothing.

### A member's calls about their group

Parameters, answers and limits of the self-service calls under /api/groups.

#### Group calls need a sign-in

The self-service and household calls under /api/groups answer 401 without a valid sign-in, taken from the Authorization header or the session cookie.

#### The group is never named in the request

Self-service calls always act on the signed-in user's own group; no parameter chooses another one, an administrator's requests included.

#### The own group includes its AI settings

GET /api/groups/self gives id, name, slug, preferences and AI provider settings, to every member; it does not list the group's users or households.

#### Looking up a member by name

GET /api/groups/members/{value} treats a UUID as a user id and anything else as a username, which must match exactly, upper and lower case included.

#### Members cannot be filtered by private fields

A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400, so hidden fields cannot be probed.

#### Household list for members

GET /api/groups/households gives each household's name, slug and preferences without members or webhooks, 50 to a page, newest first.

#### Group privacy leaves other settings alone

Changing whether the group is private changes no household or recipe setting.
Making it public again shows whatever households and recipes were set to show.

#### What counts as used storage

Used storage is the size of the recipe folders of the group, with images, assets and timeline images.
User pictures and other files of the group are not counted, and it is measured anew on each request.

#### Storage is given in bytes and as text

The answer has used and total size both in bytes and as text in units of 1024 with up to two decimals; the total is always 524288000 bytes.

### Group settings in the web app

The page /group holds what is set for the whole group, and other pages of the app show or link to what belongs to the group.

#### Group settings need the manage permission

The group settings page needs a sign-in; a user without permission to manage the group is sent to the start page.
The profile page links to it only for those who have the permission.

#### Two checkboxes for the group

The settings ask whether the group is private, explaining that this overrides all individual public settings and linking to the documentation, and whether announcements from Mealie are shown.

#### Preferences are saved with Update

Ticking a box changes nothing until Update is pressed, which sends both preferences and answers with Settings updated or Settings update failed.
Entering the page reloads the group first.

#### The group can switch announcements off for everyone

The Announcements entry in the sidebar is shown only if the group, the user's household and the user all have announcements on.

#### The profile page gathers the group's pages

The Group section of the profile page links to group settings for managers, to data management for those who may organize, and to data migrations for users with advanced features; it is absent for users with none of the three.

#### The web app does not show the group's storage use

No page for members displays how much storage the group's recipes use; that figure is only available through the API.
