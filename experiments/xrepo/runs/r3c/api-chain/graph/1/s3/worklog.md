# Work log

- (minor) MAIL-01 asks to export mail templates with bun. There was no node_modules, although the workstation says dependencies are installed. `bun install` worked, so the templates are real exports.
- (minor) POL-BACKEND is titled "conventions for the sharing work" and bound only SHARE, but it is the only node with the backend conventions. I linked it to COMMENTS and MAIL-SETTINGS.
- (minor) The full test suite takes about 140 s, longer than the default 120 s command timeout of my shell tool; it went to the background once.
- (minor) The request meets POL-OWNER and DOM-ACCESS (view only reads; superusers may do everything). Nobody to ask: changed both only as far as comments need, listed under Open decisions in the commit.
- (major, guess) "Shared with them" also covers a share a superuser makes for themselves (MANAGE-01 allows it). So a superuser can get at comments that way, visibly in shares and history. Left as is; the owner should confirm.
- (minor, guess) "No mail about something you did" versus the superuser test mail to their own address: sent, because it is the mail they asked for.
