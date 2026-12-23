# Work log: archive

- (minor, guessed) The request does not say whether a recipient may still remove their own share of an archived item. "Nothing about it can be changed by anyone" vs. DOM-ACCESS/MANAGE-06 ("any user may remove their own share"). Chose: refused with 409; updated both nodes.
- (minor, guessed) Deleting an account ends shares on archived items, which changes a frozen item. Chose: deletion still succeeds and records `unshared` (DATA-02 requires it to succeed). Written into POL-ARCHIVE.
- (minor) `ursus affected --since HEAD` after adding one APP-wide policy lists nearly every node under "bound by a changed rule". I wanted the few nodes whose text the rule narrows; I searched them by hand (MANAGE-06, ITEM-05/06/07).
