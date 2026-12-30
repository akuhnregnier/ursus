# AI imports

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
Deleting a provider clears the roles it had.
A new group has none.

#### A recipe is created with AI from any mix of sources

A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
The first image becomes the cover.
The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
The older image import answers the same way.

#### Uploaded documents are read as sources

PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
A document that cannot be read answers 400 with a message naming the file.

#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.

#### A video address is read from its subtitles or audio

With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
Without an audio provider the address is read as a web page.

#### Provider keys, headers and parameters are write-only

No response ever holds a provider's API key, and header and parameter values come back redacted.
An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values, so that a secret never goes to another host.

#### Group managers set up providers and test them

Only users who may manage the group can read or change providers, roles and prompts.
A provider can be tested before or after saving by a real request, which also says whether it can read images; an audio-only provider is tested by transcription.
A failed test names the kind of error and status, never the provider's response body.

#### A group can add to or replace the AI prompts

A group can append to a built-in prompt or replace it, give instructions for all prompts (append only), and reset to the default.
Those group-wide instructions are not added to system prompts, which transcribe sources faithfully.
A replaced prompt is marked when the built-in one has changed since.
Customizations apply to that group only.

### AI import processing

Text, images, documents and videos are prepared, sent to the group's AI providers and turned into a drafted recipe.

#### Source text for AI is capped at 100,000 characters

Longer source text is cut and marked as truncated.
Several sources share the limit fairly, so a long web page cannot push out a short note pasted with it.

#### A cut-off or filtered AI answer counts as a failure

An answer that the provider stopped for length or content filtering is not used.
Each request waits as long as the provider's own timeout setting.

#### Several sources are labelled and combined

With more than one usable source, they are given to the recipe builder as labelled sections in the order images, web page, document, pasted content, with the pasted content preferred on disagreement.
A source without a recipe in it is left out.

#### Readable text skips the reading request

Plain text, schema.org JSON and HTML with embedded structured data are used directly; only images and pages without structured data are first transcribed by AI.

#### A video that cannot be read falls back to the page

In an AI import, when an address looks like a video but downloading or transcribing it fails, the address is read as a web page instead.

#### Subtitles are preferred in five languages

A video's subtitles, uploaded or automatic, are used in the order English, French, Spanish, German, Italian; without any, the audio is transcribed.
The operator can give a cookie file for video downloads.

#### A document is recognised by its file name

The file extension decides how a document is read, text and Markdown files must be UTF-8, and a document with fewer than 20 characters of text is unreadable.
Several documents are joined, each under its file name.

#### Images with the same file name overwrite each other

Uploaded images are stored by file name for the import, so of several with the same name only the last one's picture is read.

#### Images are shrunk before they go to the provider

An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.

#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

#### Steps are linked to ingredients and notes

The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
It splits off a heading only for a step that has none.

#### Only 200 existing tags are shown to AI

The organizer request lists all the group's categories and tools but at most 200 tags; suggestions are still matched against all tags.
When the group has none and none may be created, the AI import makes no organizer request.

### The Import with AI page

One form that takes an address, text or JSON, images and documents and makes one recipe of them.

#### The AI page says when AI is not set up

Opened without AI enabled, the page shows only a notice that a default provider must be configured in the group's AI settings; there is no form.

#### AI import needs at least one source

The button stays disabled until there is an address, text, an image or a document.
While the import runs, the inputs and options are disabled.

#### Images are left out without an image provider

Without an image provider the page says one is needed, offers no paste button and accepts only documents; image files that get chosen anyway are dropped without a message.

#### Unsupported files are refused when chosen

A file that is neither a supported document nor an image raises a message naming it; for a .doc file the message suggests converting it to .docx.
Other chosen files are still added.

#### Images can be pasted from the clipboard

With an image provider, an image can be added by a Paste button or by pasting on the page, and several pastes add up.

#### Images can be cropped and rotated before sending

Each image gets a preview in which it can be cropped, rotated or removed.

#### The user picks the cover image

With more than one image, each but the first has a button to set it as cover, which swaps it with the first; the first is marked as the cover.

#### What creating organizers means is told in a tooltip

The explanation that found tags, categories and tools are always matched, and that the option also creates missing ones, is shown only as a tooltip on a help icon.

#### A failed AI import keeps the form

The AI page shows the server's error message, or general advice about the sources if there is none.

### AI provider and prompt settings pages

Where a group's providers, their roles and prompts are set up in the app.

#### Group AI settings need the manage permission

The group settings page, which holds providers and prompts, sends users without that permission home.
Administrators can edit the same for any group on its admin page.

#### Roles are saved with Update, providers at once

Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.

#### Enrichment needs a default provider

The checkbox for enriching non-AI imports is disabled while no default provider is chosen.
With providers but no default, a warning icon with a tooltip says so.

#### What the provider form requires

Name, model and, for a new provider, API key are required before it can be saved or tested; the timeout starts at 300 seconds.
Headers and parameters sit in a folded advanced section.

#### A changed base address asks for the secrets again

When an edited provider's base address changes, the form requires a new API key and, if hidden header or parameter values exist, opens the advanced section, warns, and blocks saving and testing until they are retyped.

#### The test result says whether images work

Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provider is text-only, when that was checked.

#### Editing a prompt

Each prompt can be left as default, appended to or replaced; replacing starts from the built-in text, which can also be viewed read-only.
Changed prompts are labelled, and one whose built-in text has changed gets a warning.

#### Prompts are saved one at a time

A prompt's Save is enabled only when it differs from what is stored and has text, or goes back to default.
Saving keeps unsaved edits in other prompts; saving empty global instructions removes them.
