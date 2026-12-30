# AI and first-time setup

## Rules

### AI setup calls for a group

The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.

#### Secrets of a provider are write-only

Answers never contain a provider's API key, and show each request header and parameter value as ********.
In an edit, an empty key or a value sent back as ******** keeps what is stored.

Why: Headers and parameters routinely carry credentials, just as the API key does.

#### A changed base URL needs the secrets again

An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.

Why: A stored secret must never be sent to a host it was not saved for.

#### What an AI provider needs

A provider needs a non-empty name, API key and model; the base URL is optional.
The timeout is 300 by default and may not be negative.

#### Provider names are unique within a group

A second provider with the same name in one group is refused with 409 and This item already exists.

#### A provider is reached only through its own group

Reading a provider through the address of a group that does not own it answers 404.

#### The prompt list shows built-in text and changes

Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
An overridden prompt is flagged when the built-in text has changed since the override.

#### Limits of a prompt change

A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.

#### One change per prompt, and reset is harmless

Saving a change again replaces the previous one for that prompt.
Resetting a prompt that has no change succeeds and returns the unchanged list.

#### Testing an AI provider

POST /api/admin/debug/openai/{provider id} sends a greeting, with an optional image, to a provider of any group.
It answers 200 either way, with success and the reply, or with the failure or Provider not found as text.

### First-time setup wizard

A step-by-step page that leads the first administrator through account, site and AI settings.

#### First sign-in leads to the wizard

An administrator who signs in while the installation still counts as at its first login is taken to the setup wizard, except in demo mode.

#### Start of the wizard

The first step lets the administrator choose the language, go to the backups page to restore an earlier instance, or skip to the home page.
The steps after it are account details, site settings, AI providers, summary and completion.

#### Account step

The account step asks for username, full name, e-mail, a password of 8 to 258 characters typed twice, and whether to show advanced content.
It does not advance while a field is invalid or the username or e-mail is taken.

#### Site settings step

Two switches are offered: public access, off by default, which sets whether the group and household are private and their recipes public; and seed data, on by default, which adds foods and units in the chosen language.

#### AI step is optional

The AI step lets providers be added, changed and removed, each saved at once, and can be passed without adding any.

#### A failed step does not stop the wizard

If saving a part fails on Submit, a notice says that something went wrong, but the wizard still moves on to the completion page.

#### Completion page

The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.

### Developer test pages

Two pages under Debug let an administrator try out AI providers and the ingredient parser.

#### Testing an AI provider: developer test pages

An administrator picks a group, then one of its providers, optionally attaches an image with a preview, and runs a test.
The run button is disabled until a provider is chosen, and the answer's text is shown.

#### Trying the ingredient parser

An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
Five example lines can be clicked to parse them, and an empty text does nothing.
