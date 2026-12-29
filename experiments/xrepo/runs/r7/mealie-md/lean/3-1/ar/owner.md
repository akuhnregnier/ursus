Decisions in the record that the request didn't ask for, most consequential first:
1. Copying needs the permission to organize group data; the other cookbook calls don't (“A cookbook of the group can be copied into one's own household”).
2. Another household's cookbook can't be copied if that household is private: 404 (same heading).
3. A copy that would be a household's 31st cookbook is refused; plain creating doesn't check this yet (“A household has at most 30 cookbooks”).
4. Without a name, a name the household already has gets (2), (3); a given name is kept, at most 100 characters; an inherited one may be longer (“A copy is named after the original unless a name is given”).
5. A copy is never public, goes to the end and is announced; a stored filter is taken over even if it would be refused today (“A cookbook of the group can be copied…”).
6. Repeats with the same Idempotency-Key add nothing for 24 hours (“A repeated request adds only once”, “A repeated copy request copies once”).
To decide: only 10 cookbooks in a group can take their address from one name, so the next same-named copy is refused until another name is given (“Numbered slugs for equal names”). Keep that limit?
