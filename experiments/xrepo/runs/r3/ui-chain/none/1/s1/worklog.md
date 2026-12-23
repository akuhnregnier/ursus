# Work log

- (minor, guess) "Same answer as a discussion that doesn't exist": PATCH/DELETE of an unknown id returned 200 `null`, and POST /comments on an unknown id created a comment. Wanted a defined "not found". Decided: 404 for both unknown and hidden ids on these routes.
- (minor, guess) "Every form that can be closed" read as the four FormDrawer forms; login/register and the search box cannot be closed. Also guarded browser Back (same dialog) and reload/tab close (native browser prompt, text cannot be customised).
- (minor, guess) With two submit buttons, Enter in the title field triggers the first one. Put "Save as draft" first so Enter never publishes by accident.
- (major) Real browser only: react-hook-form `isDirty` is true from the start for a form without default values under StrictMode, so untouched forms asked "Discard changes?". The first jsdom tests (no StrictMode, renderApp not covering reopen) passed. Used `dirtyFields` instead and added a StrictMode regression test.
- (major) Real browser only: the MSW worker switches mocking off on `beforeunload`; after "stay on page" all requests went to the real API URL and failed. Added re-activation in `src/testing/mocks/index.ts`. No automated test (needs a service worker); checked with a throwaway Playwright script.
