# Work log

- (minor) `ursus new feature ... --constraint "Backend only"` was refused (a feature has no constraints field), although the author skill lists `--constraint` among the general options of `new`. Dropped it; POL-BACKEND covers it.
- (minor) A new feature under the root does not get POL-BACKEND, DOM-ACCESS or DEC-ACCESS: they are linked feature by feature. I only noticed because `ursus context` did not list them for the ARCH nodes. Linked them to ARCHIVE.
- (minor) `ursus edit ID --drop-assert X --assert Y --verification CMD --assert Z` put Y on the new check instead of the existing one. Fixed with a second `edit` that names the old command.
- (minor, guess) "Nothing can be changed, only restore and delete" versus DOM-ACCESS "any user may remove their own share": I followed the request (409) and narrowed DOM-ACCESS and MANAGE-06.
- (minor, guess) Account deletion also removes shares on archived items. The request does not mention it; DATA-02 requires it. Stated as the exception in POL-ARCHIVE-FROZEN.
- (minor) `test_list_items_default_superuser_sees_all` counted every row of `item` as listed, which the new rule forbids. Changed it to count unarchived rows.
