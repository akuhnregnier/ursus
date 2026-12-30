The owner of the library software Shelfie and its developer went through the product. Their notes are below, everything in them is agreed and already built. Write the spec from them in `docs/spec/`, as `docs/spec/README.md` says. The code isn't here. Nobody can answer questions, and nothing has to be asked.

THE NOTES:

- Volunteers spend their evenings phoning people about overdue books. They want to be rid of that.
- A member can have at most five books at a time.
- Everything has to run on the Raspberry Pi in the library. There is no internet in the reading room.
- We took SQLite, so that somebody can copy one file to a stick every evening.
- A reminder goes out two days before a book is due.
- The search answers within a second, also with 20,000 books.
- Parents want to see what their children have borrowed, so that they find it before it is due.
- What a child has borrowed is visible to its parents and to nobody else.
- There is no money for paid services.
- Due dates are kept as days without a time. With times, reminders for evening loans came a day early.
- The due date is worked out in `loans/due.py`.
- If a member is deleted, their loans stay in the statistics without a name.
- The town only allows software with an open source licence.
- Reminders wait in a table and a loop sends them every ten minutes; a queue server would have eaten the Pi's memory.
- Do the reminders first, then the search.
- An overdue book costs 10 cents a day, at most 5 euros.
- Until last year it was only three books.
- People give up extending a book because they have forgotten their password, so there is a link in the reminder that extends it without logging in. We sign these links instead of storing them, because the stick with the copy gets lost sometimes and must not open anything.

