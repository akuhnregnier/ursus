# Rules for cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## Goals

As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.

## Rules

### Organizers and cookbooks are listed by name without regard to case or accents

A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
People looked for Äpfel after Zucchini and made it a second time.

### Searching organizers ignores case and accents

Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
People who typed on a phone found nothing and created a twin.

### Links made by the product use the id

A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
Renaming changes the slug, and saved links stopped working.

### Reordering names every entry

A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
A phone with an old list scrambled what somebody else had just arranged.

### Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
Tools and merges publish none.
