Decisions the request did not ask for (headings are in general.md or cookbooks-and-organizers.md):
1. Another household's cookbook can't be copied if that household is private, the default in private groups: "A private household keeps its things from the other households".
2. Copying needs the organize permission: "What shapes the household for everybody takes the permission to organize".
3. A household at 30 cookbooks can't copy: "A household has at most 30 cookbooks".
4. A copy starts non-public and goes to the end: "Nothing becomes public by itself", "A new cookbook that the product makes goes to the end".
5. Unnamed copies are numbered ignoring case and may exceed 100 characters: "A copy is named after the original unless a name is given".
6. An Idempotency-Key header prevents double copies: "A repeated request adds only once".
To decide: should private households' cookbooks stay uncopyable? Households in private groups start private, so this can block most of the sharing you asked for.
