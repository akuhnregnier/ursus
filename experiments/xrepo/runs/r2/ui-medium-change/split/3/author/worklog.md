# Work log

- **Minor. Vitest with the real `AppRouter`.** Tried: a throwaway test rendering `AppRouter` inside `AppProvider`, to check a test hint for DISC-PIN-SWITCH. Happened: `useLocation() may be used only in the context of a <Router>` (probably `react-router/dom` loading a second router context). Wanted: to drive the app as it ships. Did: used `renderApp` with extra routes, which worked, and wrote that into the node.
- ursus, its docs and the format: nothing needed a workaround.
