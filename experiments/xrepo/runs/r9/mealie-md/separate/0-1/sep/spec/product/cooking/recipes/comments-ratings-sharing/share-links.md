# Sharing recipes by link

## Rules

### Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
Link previews open links by themselves, so people were told about visits nobody made.

### Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

### Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

### Share links

Links that show one recipe to whoever holds them.

#### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
The link opens that one recipe and nothing else, until it expires or is revoked.

Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.

#### Share link: time-limited access to one recipe

A share link belongs to a group, points to one recipe and has an expiry time.
Its creator may choose that time; without one it is 30 days after creation.
There is no maximum.

#### Making a share link

Any user of the group makes a share link for a recipe of any of its households.
For a recipe of another group the answer is 404.

#### Listing and revoking share links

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
A link id that is not a UUID answers 422.

#### Opening an expired link removes it

When a visitor asks for the data or zip of an expired link, the link is deleted at once.
The web page answers 404 and leaves the link in place.

#### Contents of the shared zip

The zip is named after the recipe's slug and holds one JSON file of the recipe and, if present, the full-size image.
Other assets and timeline images are not in it.

#### The group in a shared page address is not checked

The web page of a share link is found by the link id alone; the group name in the address does not have to be the link's group.

### Sharing from the app

The share menu item, the share dialog with its links and QR codes, and other places that make links.

#### Sharing the normal address

The address goes to the device's share sheet where there is one, else to the clipboard with 'Recipe link copied to clipboard' or a failure message.

#### Expiry preset in the share dialog

Each time the dialog opens, the expiry is preset to 30 days from now, with the hint 'Default 30 Days'.
A day picked in the calendar makes the link expire at the start of that day, so picking today gives a link that has already expired.

#### Making a link

The New button makes a link with the chosen expiry and adds it to the list in the dialog.
Nothing is copied and no message appears.

#### Links listed in the dialog

The dialog lists the recipe's links, whoever made them, each shown by its expiry date with buttons to revoke, copy and show a QR code.

#### Clicking a link shares it

Clicking a link's row opens the device's share sheet with the recipe name and link; without one the link is copied.
Copying, from a row or its copy button, reports 'Recipe link copied to clipboard', a copy failure, or that the clipboard is not supported.

#### Revoking from the dialog

The delete button removes the link from the list at once, without checking whether the server accepted it.

#### QR code of a link

The QR button replaces the dialog's content with the code and a note to scan it with a phone camera.
Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.

#### Downloading a recipe makes a share link

The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog.
If none can be made, 'something went wrong' is shown.

#### Recipe actions can carry a share link

A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
If it cannot be made, the tab is closed again and 'something went wrong' is shown.

### Shared recipe page

The page a share link opens in the browser.

#### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

#### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

#### Comments on the shared page

The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
