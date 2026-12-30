# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

### An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.

### An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.

### A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
People could not tell which of 300 recipes to add by hand.

### What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such as an image or an attachment, the report has an entry with success true that names the recipe and the part.
People found the gaps months later, after they had deleted the old app.

### The same input twice in one call is imported once

A way of importing added from now on that takes a list imports an address or file that is in it twice only once, and reports the repeat as a successful entry saying it was skipped.
Pasted lists left people with doubles to clean up.

### An interrupted import does not stay in progress

If the server stops during a background import of a kind added from now on, at its next start it adds a failed entry saying that the import was interrupted and closes the report, before it takes requests.
People waited for days on imports that were long dead.

### AI entry points are hidden without a default provider

While the group has no AI enabled, the app leaves AI import out of the creation page's drop-down and the sidebar's Create menu, drops the hints that point to it, and leaves the AI parser and the debugger's AI option out.

### After an import the app opens the new recipe

After a successful import from an address, pasted data or AI, the app opens the new recipe, in edit mode if asked to stay there and with the parsing dialog if parsing was asked for.

### Address fields accept only web addresses

Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message.
On the pasted-data and AI pages the address may stay empty.

### A running import shows its progress under the button

While an import from an address, pasted data or AI runs, the button shows a loading state and the latest progress message appears below it.
If the connection ends without an outcome, the page treats it as a failure.

### New tags show up without a reload

After an import that asked for keywords as tags, or an AI import allowed to create organizers, the app reloads the group's tags.

### A failed import keeps what was entered

When an import from an address, pasted data or AI fails, the page stays, shows an error box and keeps the input and options for another try.

### Reports and AI providers are deleted without confirmation

The delete buttons on report lists and on AI providers remove the item at once.
A failure shows a message on the bulk page and for providers, but not on the migrations page.

### Import options are remembered in the browser

The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
Only parsing afterwards starts switched on.

Why: A user who imports repeatedly keeps the same choices; they are per browser, not per account.

### Going back does not import again

Before it opens the new recipe, the app replaces the history entry of the import page with a clean one, so going back shows an empty form.

Why: Back navigation must not repeat the import.

### Import report: what an import did, entry by entry

A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed.
Its status is in progress until the end, then success when all entries succeeded, failure when none did, partial otherwise.
Every member of the group, of any household, can list, read and delete the group's reports.

### Single imports can report their progress as they run

The imports from an address, from pasted input and with AI also exist as streams (the same address ending in /stream).
They send progress events and end with exactly one outcome: done with the new slug, or an error with a message.
An AI failure is shown as a translated message without the provider's or a library's text.
