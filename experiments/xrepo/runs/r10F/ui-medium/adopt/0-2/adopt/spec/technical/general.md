# Building the app

## Constraints

### The app runs in the browser and is served as static files

Any static web host or content delivery network can deliver it.
It gets its data from a backend over HTTP, whose address is a setting.

## Decisions

### Code is grouped by feature and flows one way

A feature doesn't import from another feature; the application layer puts them together.
Features use shared code, never the other way round, and the linter enforces both.
Reason: features stay independent and the code stays understandable as it grows.

### Shared components are part of the code

They are built on unstyled libraries and live in the repository instead of coming from a styled component package.
Reason: they can be changed and styled as needed.
