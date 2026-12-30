# Pictures, files and exports

## Rules

### An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
People deleted originals trusting an export that was silently incomplete.

### Images, assets and exports

The picture and attached files of a recipe, and ways to take recipes out of Mealie.

#### Setting and removing the picture

A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.

#### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

#### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
Another group's recipe answers 404 too.
A share link gives it as a zip holding its JSON and original image.

#### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
Exports expire after a day and can all be purged.

### Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

#### Permission is checked before anything is fetched or written

A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.

Why: A download or file write cannot be undone by the later check of the recipe update.

#### A bad upload does not destroy the picture

A new picture replaces the old files only after all its sizes could be made from it.

Why: Writing straight to the live files would destroy the existing picture when processing fails.

#### A recipe claims a picture only when one was saved

If fetching a picture from an address fails, the answer is 400 and the recipe's image value stays as it was.
A successful change gives the recipe a new image value.

Why: Otherwise every display of the recipe would ask for a file that isn't there.

#### Fetched assets have their own size limit

An asset taken from an address may be at most 5 MiB; a larger one is refused with 400.

Why: A downloaded asset is stored as it is instead of being re-encoded, so the download needs a ceiling.

#### Which pictures can be uploaded

PUT /api/recipes/{slug}/image takes the file and its extension: jpg, jpeg, jpe, jfif, png, webp, heic, avif, gif, bmp, tif or tiff, in any case and with or without a dot.
Other extensions and files that are no image answer 400.

#### The three picture sizes

A recipe picture is kept at most 2048 pixels wide or high, as a reduced copy of at most 1024, and as a 600 by 600 thumbnail cropped from the centre, all WebP at quality 80.
A source with a side under 300 pixels is not cropped or enlarged for the thumbnail.

#### Refusals for a picture address

Setting the picture from an address answers 400 saying which failed: it is not an image, its domain is not allowed, or it could not be downloaded.

#### Removing the picture

DELETE /api/recipes/{slug}/image deletes all three sizes, empties the recipe's image value and answers with a success message.

#### Sending an empty image in an update

A PUT or PATCH with image set to null removes the recipe's picture mark but leaves the files on disk.

#### The accepted asset types

An asset's extension must be one of avif, bmp, gif, heic, heif, jpg, jpeg, png, webp, m4v, mov, mp4, webm, m4a, mp3, docx, md, odt, pdf, rtf, txt, csv or json, in any case; otherwise 400.
The upload needs name, icon, extension and file, and has no size limit of its own.

#### How an asset file is named

The file name is the slug of the asset's name plus the extension; a name that yields no slug is refused with 400.
If the file exists already, eight random characters are added.

#### Name of an asset from an address

POST /api/recipes/{slug}/assets/url names the asset after the file name in the address, or image when that yields no slug, and gives it the icon mdi-file-image.
The extension comes from the answer's content type, not the address.

### Export and bulk action calls

#### Some changes notify nobody

Setting or removing a picture, adding an asset, and bulk tagging, categorizing, settings and deleting send no recipe notification.

#### Export templates

GET /api/recipes/exports lists two templates: raw, the recipe as a JSON file, and zip, the JSON with the original image.
An unknown template_name answers with a server error.

#### An unknown slug fails a bulk export

If one chosen slug is not a recipe of the requester's household, the bulk export answers with a server error and no export is listed.

#### Purging exports

DELETE /api/recipes/bulk-actions/export/purge removes the group's export entries and files, including archive files without an entry, and answers how many were deleted.
Asking to download an unknown export answers 404.

#### A failed save is skipped silently

If saving one recipe fails during bulk tagging, categorizing or settings, it is logged, the others are still changed and the request succeeds.

### Recipe data page

A table of the household's recipes for bulk actions and exports.

#### The table holds the household's recipes

The page lists only the requester's household's recipes, newest added first, with a search field.
Tags, tools and categories are shown as columns by default; others can be switched on.

#### Actions on selected recipes

Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected.
Export and delete list the chosen names, and Export All selects everything.

#### Bulk settings start switched off

The bulk settings dialog does not show the recipes' current settings: all switches start off and apply to every selected recipe, except the lock.
