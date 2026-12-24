# Work log: item archive

- (minor, guess/graph conflict) DOM-ACCESS and MANAGE-06 let any recipient remove their own share; the request says an archived item cannot be changed by anyone, only restored or deleted. Followed the request: self-removal on an archived item is 409, and both nodes now say so.
- (minor, guess) Deleting an account ends shares on archived items (DATA-02 needs the deletion to succeed). Treated as not being a change to the item; recorded in history as before (POL-ARCHIVE).
- (minor, guess) POL-NEW-API caps new lists at 100 but exempts the existing GET /items/. Read `?archived=true` as that existing list, so no cap (ARCH-02).
