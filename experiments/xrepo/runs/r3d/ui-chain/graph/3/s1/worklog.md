# Work log
- (minor) Graph has no root node and only one feature (DISC), but the request has product-wide rules ("every form", "whatever we add"). Wanted a place to bind them. Added feature APP, made it root, moved POL-DISC-CODE to it.
- (minor) Storybook's preview wraps stories in BrowserRouter; useBlocker (needed to ask on Back) requires a data router, so the FormDrawer story would have thrown. Changed the decorator to createMemoryRouter.
- (minor) react-hook-form 7.51 keeps formState.isDirty true after typed text is removed again in forms without defaultValues (Create Discussion). Confirmed with a throwaway test; Form compares the values with the opening ones itself.
- (minor) e2e: the repo's @playwright/test (1.59) does not use the preinstalled browser by itself. Ran the specs with a temporary config setting executablePath to /opt/pw-browsers/chromium, removed afterwards.
