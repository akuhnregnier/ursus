# Find and pin discussions

Teams with many discussions can't find anything on the Discussions page (`apps/react-vite`). There is no real backend in this repository, so the mocked API has to learn the same things.

**Search.** A search box labelled "Search discussions" above the list. It matches any part of the title, ignoring upper and lower case. The API does the filtering, across all pages, not the browser. While someone is typing we don't want a request per keystroke. When nothing matches, the page says `No discussions match "<term>"` and offers a "Clear search" button.

**Sorting.** A select labelled "Sort by" with "Newest first" (the default), "Oldest first" and "Title A–Z" (ignoring case).

**Links.** Search term, sorting and page are all part of the address (`q`, `sort`, `page`), so a copied link opens the same view. Changing the search or the sorting goes back to page 1; moving between pages keeps both. Defaults are left out of the address.

**Pinning.** Admins can pin a discussion from the list, with a "Pin" button that turns into "Unpin". Pinned discussions come first whatever the sorting, across pages, but still only when they match the search. Everyone sees that a discussion is pinned (the word "Pinned" in its row); people who aren't admins get no button. A team can have at most three pinned discussions. The API enforces both rules, and a refused fourth pin tells the admin why: "You can pin at most 3 discussions".

Creating, editing and deleting discussions keep working as today, and the list is up to date after each of them.
