# Reading queue

I keep a pile of articles to read in open tabs. Build a small single-page web app that holds the queue instead. React with TypeScript, built with Vite, managed with npm; `npm run build` must leave a static site in `dist/`. No backend: everything stays in the browser and survives a reload. If the saved data is damaged, start with an empty queue instead of a broken page.

**Adding.** A form with fields labelled "Title", "Link" and "Minutes" (reading time, whole number from 1) and a button "Add to queue". Title is required and the link must be an http or https address. Problems are shown next to the field they belong to, in a way a screen reader announces, and nothing is added. The same article can't be queued twice: a link that differs only by a trailing slash or by its `#fragment` is the same article, and the message is "Already in your queue". After adding, the form is empty again and ready for the next title.

**The queue.** A list; each entry shows the title as a link that opens in a new tab, its minutes, a checkbox "Mark <title> as read" and a button "Remove <title>". Unread entries come first in the order they were added; read ones follow, most recently read first.

**Filter.** Show "All", "Unread" or "Read". The choice is part of the address (`?show=unread`, `?show=read`, nothing for all), so reloading keeps it and the browser's back button undoes it.

**Summary.** Above the list, what is left to read, always for the whole queue whatever the filter: `3 unread · 42 min`, and from an hour on `3 unread · 1 h 12 min` (`2 h` when it is even).

**Removing** happens at once, with an "Undo" button on offer for 5 seconds that puts the entry back exactly where and how it was.

**Keyboard.** Pressing `/` jumps to the Title field, except while typing in a field. Everything works without a mouse, and after removing an entry the keyboard focus must not get lost.

It should follow the system's light or dark appearance and be readable in both.
