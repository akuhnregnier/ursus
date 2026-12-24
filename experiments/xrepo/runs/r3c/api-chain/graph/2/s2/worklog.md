# Work log: archive

- (minor, guess) The request and DOM-ACCESS ("any user may remove their own share") clash on archived items. Followed the request: 409, and narrowed that sentence.
- (minor, guess) The request does not say what account deletion does to archived items. It still deletes own items and ends shares, recorded as `unshared` (DOM-ARCHIVE).
- (minor, guess) Requests on an archived item that would change nothing (empty PUT, same share again, removing a missing share) answer 409, not 200/404.
