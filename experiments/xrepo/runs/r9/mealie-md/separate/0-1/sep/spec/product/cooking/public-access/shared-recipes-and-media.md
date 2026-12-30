# Shared recipes and media

## Rules

### Recipe text in a link preview stays text

Whatever a recipe contributes to the page that the server sends is escaped: it adds no element, script or attribute, and reads back unchanged.

### Link previews load nothing from elsewhere

A link preview added from now on takes its image from the installation's own address, the product's icon included when there is no picture.
Outside addresses break on home networks and tell a stranger who was sharing what.

### A share link opens its recipe whatever the privacy settings

Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.

Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.

### A public recipe is shared by its own address

If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked.
No share link is made.

Why: The check mirrors what the server requires to serve a recipe to someone without an account, so only then does the plain address work for anyone.

### Shared recipes and link previews

Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.

#### A share link returns its recipe until it expires

GET /api/recipes/shared/{token} returns the recipe without signing in.
A token lasts 30 days unless it was made with another expiry.
An unknown token answers 404; so does an expired one, which is then deleted.

#### A shared recipe can be downloaded as a ZIP

GET /api/recipes/shared/{token}/zip returns, without signing in, a ZIP with the recipe as JSON and its original image if it has one.

#### A recipe page carries preview and schema.org metadata

A recipe page that the server fills carries Open Graph and Twitter tags with the recipe's title, description, image and address, and the recipe as schema.org JSON-LD with ISO 8601 durations.
A recipe without an image shows the product's icon.

#### A recipe's address previews it only if it is public

Without a signed-in member of the group, /g/{group}/r/{recipe} carries the recipe's metadata only if the recipe is publicly visible; otherwise the app page comes with status 404 and nothing of the recipe.

#### Signed-in members get the metadata of any recipe of their group

For a signed-in member of the group, /g/{group}/r/{recipe} carries the metadata of any recipe of that group, whether it is publicly visible or not.

#### A share link's page previews the shared recipe

/g/{group}/shared/r/{token} carries the metadata of the shared recipe without signing in.
An unknown or expired token gives the app page with status 404 and nothing of the recipe.

### Media files

Recipe images, recipe assets and user images, served under /api/media.

#### Recipe and timeline images need no sign-in

The images of a recipe and of its timeline events, in original and reduced sizes, are served to whoever knows the address, whatever the privacy settings of group, household and recipe.
A missing image answers 404.

#### Recipe assets are served as downloads, without sign-in

A recipe asset is served to whoever knows its address, whatever the privacy settings, always as a download with content sniffing off, so that an upload never runs as a page of Mealie.
A name that leads outside the recipe's assets answers 400, a missing file 404.

#### User images need no sign-in

A user's image is served to whoever knows the address.
A name that leads outside that user's folder answers 400, a missing file 404.

### Pages and files the server gives to anyone

The web app's shell, the recipe pages filled for link previews, and the app manifest.

#### Preview addresses come from the configured base URL

The recipe's address and image address in preview data are built from the server's BASE_URL setting, not from the address the request came to.

#### Members are recognised by cookie or bearer token

A recipe page recognises a member by the Authorization header or the session cookie.
An invalid or expired sign-in, or a member of another group, is treated like a visitor rather than refused.

#### Unknown paths get the app

A path that matches no file gets the web app's page with status 200, so that the app can show its own route.
Recipe pages that may not be shown are the exception and answer 404.

#### Pages are revalidated, built assets kept a year

The app's HTML is sent with no-cache, so a new version is picked up at once.
The hashed build files under _nuxt are marked immutable for one year.

#### Ingredient lines in structured data

In the schema.org data an ingredient is its quantity as a plain number, also where the unit is shown in fractions, then unit and food, then the note after a comma.
A line with only a note is the note.

#### Times that are only text are left out

Preparation, cooking and total time are stated in the structured data only where the recipe has them as a length of time; a time kept only as free text is left empty.

#### A share page names the recipe's normal address

The preview data of a share link's page gives /g/{group}/r/{recipe} as the recipe's address, not the share link.
Whoever follows it without the right to see the recipe gets nothing of it.

#### The group in a share page's address is not checked

The page of a share link is filled whatever group the address names; the token alone decides which recipe it shows.

#### A failing recipe page looks like a missing one

If filling a recipe page or share page fails for any reason, the plain app page is answered with status 404.

#### The app manifest is public

GET /manifest.webmanifest needs no sign-in and carries the configured app name and theme colour, with start and scope taken from the path of BASE_URL.
It registers the app as a share target that opens recipe import by address.

### Reading through a share link

What the signed-out calls for a share token answer.

#### A token that is no UUID is refused

The share calls under /api/recipes/shared answer 422 for a token that is not a UUID, and 404 for a well-formed one that is unknown.

#### What the shared ZIP holds

The ZIP is named after the recipe's slug and holds {slug}.json and, if present, original.webp; assets and reduced image sizes are not in it.
The server removes its temporary file after sending it.

#### The ZIP follows the link's expiry

Asking for the ZIP of an expired link answers 404 and deletes the link, as reading it does.

#### The share page does not delete expired links

Opening the web page of an expired link answers 404 but leaves the link stored, until it is read through the API or the daily clean-up runs.

### Media addresses

How files under /api/media are looked up, answered and refused.

#### Media is looked up as files, not as records

A media address is answered from the stored file alone: no sign-in, group, privacy setting or recipe record is consulted.

#### A file name cannot leave its folder

Where a media address takes a free file name, for assets and user files, a name that resolves outside the owner's folder is refused with 400 before anything is read.

#### Recipe images come in three fixed names

Recipe and timeline images are original.webp, min-original.webp and tiny-original.webp, sent as image/webp.
Any other name, or an id that is not a UUID, answers 422.

#### User files are always labelled WebP

Whatever file of a user's folder is asked for is sent with the type image/webp.

#### An asset downloads under its file name

A recipe asset is sent as an attachment carrying its stored file name, whatever its type, images and PDFs included.

#### The Docker validation file

GET /api/media/docker/validate.txt returns, without sign-in, the validation file from the data folder that the admin pages use to check the installation, and 404 when there is none.

### Sharing a recipe from the web app

The share entry of a recipe's menu gives out either the recipe's own address or a share link, and a share link opens a page of its own.

#### A non-public recipe opens the share dialog

For any other recipe, Share opens a dialog that lists the recipe's share links with their expiry dates and makes new ones.

#### A new share link is proposed for 30 days

The dialog's expiry date starts at 30 days from today and can be changed with a date picker, whose weeks begin on the household's first day of the week, before pressing New.

#### A share link can be sent, copied or deleted

Clicking a link in the dialog opens the device's share sheet, or copies it where there is none; separate buttons copy or delete it.
Deleting happens at once, without a confirmation.

#### A share link can be shown as a QR code

The dialog shows a link as a QR code to scan, with Back and a Download button that saves it as a PNG of 1024 by 1024 pixels named after the recipe.

#### The shared recipe page is bare

The page of a share link has a header with only the logo and title: no sidebar, no search box and no Login or Logout button.
It takes its title from the recipe.

#### A dead share link leads to the group page

If the shared recipe cannot be loaded, the web app goes to the group's recipe page without saying that the link is unknown or expired.
