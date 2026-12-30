1. "Names have at most 100 characters, texts at most 2000": comments and answers are now its one exception (5000, per the commit message). Confirm the exception.
2. "After submitting": the app's box doesn't stop at 5000, so a longer comment vanishes without a message. Decide whether the app should limit the box or keep the text.
3. "Switching comments off hides them in the app": the household's switch alone still lets the API take comments and answers. Decide whether it should refuse them too.
4. "Comment: a text a user wrote on a recipe": older comments over 5000 stay, but any change must shorten them to 5000. Object if they should stay editable at their length.
5. "Switching comments off hides them in the app": where comments are off, existing ones can still be changed and deleted through the API. Object if changing should be refused.
6. Older conflict, left as is: "Where comments are switched off, nobody writes" against "Made this stays where comments are off" (its typed comment is still stored). Decide which holds.
