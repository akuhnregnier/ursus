# Email

## Decisions

### Email layouts are written with React Email

The HTML that the server sends is generated from them and not edited by hand.
Reason: the layouts share their parts and can be previewed, and a manual edit would be lost at the next generation.
