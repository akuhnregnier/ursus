# Work log, U4

- **FILE-03 against API-FILE** (minor). API-FILE: "Everything the app can create must be accepted". FILE-03: a file over 5 MB is refused. A trip with megabytes of notes (e.g. CJK text, 3 bytes per character in UTF-8) can fit in storage, be exported and then be refused. Wanted: one consistent rule. Source: own assumption. Kept the limit and wrote the exception into both nodes.
- **FILE-03, "5 MB"** (minor). Unit not defined. Own assumption: 5 x 1024 x 1024 bytes; written into FILE-03.
- **PACK-01 against POL-UI** (minor). POL-UI wants a message that names the field; PACK-01 fixes the text "<item> is already on the list", which does not. Followed PACK-01. No text is given for a blank item: chose "Item: enter a name." and wrote it into PACK-01.
- **FILE-01, "cut to 100 characters"** (minor). Code points or UTF-16 units not said. Own assumption: code points; written into FILE-01.
