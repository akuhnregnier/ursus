# 1 / build


**1. Bash** 
````
git status && git log --oneline | head -5 && grep -rniE "selectSimilar|select similar|selectAllSimilar|similar" packages/*/src packages/excalidraw --include=*.ts --include=*.tsx --include=*.json -l | grep -v node_modules | grep -v dist; ls /work/handoff
````
<details><summary>result, 1109 chars</summary>

````
On branch main
nothing to commit, working tree clean
363df8d Initial commit
packages/common/src/constants.ts
packages/element/src/shape.ts
packages/element/src/textWrapping.ts
packages/history/src/store.ts
packages/excalidraw/actions/actionSelectSimilar.ts
packages/excalidraw/actions/index.ts
packages/excalidraw/actions/actionSelectAll.ts
packages/excalidraw/actions/actionSelectSimilar.test.tsx
packages/excalidraw/actions/types.ts
packages/excalidraw/actions/shortcuts.ts
packages/excalidraw/data/library.ts
packages/excalidraw/deburr.ts
packages/excalidraw/types.ts
packages/excalidraw/tests/history.test.tsx
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
packages/excalidraw/tests/contextmenu.test.tsx
packages/excalidraw/tests/element/fractionalIndex.test.ts
packages/excalidraw/charts.test.ts
packages/excalidraw/locales/en.json
packages/excalidraw/components/CommandPalette/CommandPalette.tsx
packages/excalidraw/components/App.tsx
packages/excalidraw/components/HelpDialog.tsx
packages/excalidraw/components/App.contextMenu.tsx
packages/excalidraw/components/ConvertElementTypePopup.tsx
````
</details>

**2. Bash** 
````
cd /work/excalidraw/packages/excalidraw && cat actions/actionSelectSimilar.ts* actions/actionSelectSimilar.test.tsx tests/selectSimilarEntryPoints.test.tsx; grep -rniE "selectSimilar|select similar|selectAllSimilar" --include=*.ts --include=*.tsx --include=*.json . ../../excalidraw-app | grep -vE "node_modules|dist|\.test\.|__snapshots__"
````
<details><summary>result, 18907 chars</summary>

````
import {
  getCommonFrameId,
  getNonDeletedElements,
  getSelectedElements,
  isBoundToContainer,
  isElementInGroup,
  isFrameLikeElement,
  isTextElement,
} from "@excalidraw/element";

import { areColorsEqual, CODES, KEYS } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type { ExcalidrawElement } from "@excalidraw/element/types";

import { getSelectionStateForElements } from "../components/App.selection";
import { selectAllIcon } from "../components/icons";
import { t } from "../i18n";

import { register } from "./register";

import type { AppState } from "../types";

const isAvailable = (
  elements: readonly ExcalidrawElement[],
  appState: AppState,
) =>
  !appState.viewModeEnabled &&
  !appState.selectedLinearElement?.isEditing &&
  getSelectedElements(getNonDeletedElements(elements), appState).length > 0;

const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
) => {
  if (
    element.type !== reference.type ||
    !areColorsEqual(element.strokeColor, reference.strokeColor)
  ) {
    return false;
  }

  return isTextElement(element) && isTextElement(reference)
    ? element.fontFamily === reference.fontFamily
    : areColorsEqual(element.backgroundColor, reference.backgroundColor);
};

export const actionSelectSimilar = register({
  name: "selectSimilar",
  label: "labels.selectSimilar",
  icon: selectAllIcon,
  trackEvent: { category: "canvas" },
  viewMode: false,
  predicate: (elements, appState) => isAvailable(elements, appState),
  // `event.code`, as Option changes `event.key` on macOS
  keyTest: (event) =>
    event[KEYS.CTRL_OR_CMD] &&
    event.altKey &&
    !event.shiftKey &&
    event.code === CODES.A,
  perform: (elements, appState) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    const nonDeletedElements = getNonDeletedElements(elements);
    const selected = getSelectedElements(nonDeletedElements, appState).filter(
      (element) => !isBoundToContainer(element),
    );
    const references = selected.filter(
      (element) => !isFrameLikeElement(element),
    );
    const { editingGroupId } = appState;
    const commonFrameId = getCommonFrameId(selected);

    const matches = nonDeletedElements.filter(
      (element) =>
        !element.locked &&
        !isFrameLikeElement(element) &&
        !isBoundToContainer(element) &&
        (!editingGroupId || isElementInGroup(element, editingGroupId)) &&
        (!commonFrameId || 
... [16407 more characters]
````
</details>

**3. Bash** 
````
grep -n "openDialog" types.ts appState.ts actions/*.ts* components/LayerUI.tsx components/App.tsx | head -60; grep -n "openDialog" -A14 types.ts | head -40; grep -n "preferredSelectionTool\|stats:\|objectsSnapModeEnabled\|bindingPreference\|boxSelectionMode" appState.ts types.ts; sed -n 120,200p appState.ts; ls components/*Dialog* components/Dialog*
````
<details><summary>result, 9714 chars</summary>

````
types.ts:207:  openDialog: AppState["openDialog"];
types.ts:423:  openDialog:
appState.ts:155:    openDialog: null,
appState.ts:313:  openDialog: { browser: false, export: false, server: false },
actions/actionCanvas.tsx:93:      appState.openDialog?.name !== "elementLinkSelector"
actions/actionClipboard.tsx:258:            openDialog: { name: "imageExport", confirmClipboardSize: true },
actions/actionElementLink.ts:95:        openDialog: {
actions/actionElementLink.ts:107:      appState.openDialog?.name !== "elementLinkSelector" &&
actions/actionExport.tsx:383:          openDialog: null,
actions/actionMenu.tsx:16:    if (appState.openDialog?.name === "help") {
actions/actionMenu.tsx:22:        openDialog:
actions/actionMenu.tsx:23:          appState.openDialog?.name === "help"
actions/actionToggleSearchMenu.ts:26:    if (appState.openDialog) {
actions/actionToggleSearchMenu.ts:48:        openDialog: null,
components/LayerUI.tsx:203:      appState.openDialog?.name !== "elementLinkSelector",
components/LayerUI.tsx:251:      appState.openDialog?.name !== "imageExport"
components/LayerUI.tsx:263:        onCloseRequest={() => setAppState({ openDialog: null })}
components/LayerUI.tsx:380:      appState.openDialog?.name !== "elementLinkSelector";
components/LayerUI.tsx:385:      appState.openDialog?.name !== "elementLinkSelector";
components/LayerUI.tsx:576:                  appState.openDialog?.name !== "elementLinkSelector" &&
components/LayerUI.tsx:821:      {appState.openDialog?.name === "ttd" && <TTDDialog __fallback />}
components/LayerUI.tsx:893:      {appState.openDialog?.name === "help" && (
components/LayerUI.tsx:896:            setAppState({ openDialog: null });
components/LayerUI.tsx:901:      {defaultUIEnabled && appState.openDialog?.name === "elementLinkSelector" && (
components/LayerUI.tsx:903:          sourceElementId={appState.openDialog.sourceElementId}
components/LayerUI.tsx:906:              openDialog: null,
components/LayerUI.tsx:917:      {defaultUIEnabled && appState.openDialog?.name === "charts" && (
components/LayerUI.tsx:919:          data={appState.openDialog.data}
components/LayerUI.tsx:920:          rawText={appState.openDialog.rawText}
components/LayerUI.tsx:923:              openDialog: null,
components/LayerUI.tsx:995:            dialogOpen={appState.openDialog?.name === "imageExport"}
components/App.tsx:1939:                  (this.state.openDialog?.name === "elementLinkSelector"
components/App.tsx:2354:              this.state.
... [7214 more characters]
````
</details>

**4. Bash** 
````
cat components/Dialog.tsx components/ConfirmDialog.tsx; cat components/CheckboxItem.tsx; sed -n 80,230p actions/manager.tsx; sed -n 340,420p components/CommandPalette/CommandPalette.tsx; grep -n "perform\|executeAction\|actionManager\.\|onClick\|commandPalette\|setAppState\|actionManager.executeAction" components/CommandPalette/CommandPalette.tsx | head -50
````
<details><summary>result, 18319 chars</summary>

````
import clsx from "clsx";
import React, { useEffect, useState } from "react";

import { KEYS, queryFocusableElements } from "@excalidraw/common";

import { useSetAtom } from "../editor-jotai";
import { useCallbackRefState } from "../hooks/useCallbackRefState";
import { t } from "../i18n";

import {
  useExcalidrawContainer,
  useEditorInterface,
  useExcalidrawSetAppState,
} from "./App.context";
import { Island } from "./Island";
import { isLibraryMenuOpenAtom } from "./libraryMenuAtoms";
import { Modal } from "./Modal";
import { CloseIcon } from "./icons";

import "./Dialog.scss";

export type DialogSize = number | "small" | "regular" | "wide" | undefined;

export interface DialogProps {
  children: React.ReactNode;
  className?: string;
  size?: DialogSize;
  onCloseRequest(): void;
  title: React.ReactNode | false;
  /** `true` focuses the first control (after the close button), "dialog" the
   * dialog itself */
  autofocus?: boolean | "dialog";
  closeOnClickOutside?: boolean;
  /** phones always show the button */
  showCloseButton?: boolean;
}

function getDialogSize(size: DialogSize): number {
  if (size && typeof size === "number") {
    return size;
  }

  switch (size) {
    case "small":
      return 550;
    case "wide":
      return 1024;
    case "regular":
    default:
      return 800;
  }
}

export const Dialog = (props: DialogProps) => {
  const [islandNode, setIslandNode] = useCallbackRefState<HTMLDivElement>();
  const [lastActiveElement] = useState(document.activeElement);
  const { id } = useExcalidrawContainer();
  const isFullscreen = useEditorInterface().formFactor === "phone";

  useEffect(() => {
    if (!islandNode) {
      return;
    }

    // the modal's content, which can be focused, too
    const container = islandNode.parentElement!;
    const focusableElements = queryFocusableElements(islandNode);

    setTimeout(() => {
      if (props.autofocus === "dialog") {
        container.focus();
      } else if (focusableElements.length > 0 && props.autofocus !== false) {
        // If there's an element other than close, focus it.
        (focusableElements[1] || focusableElements[0]).focus();
      }
    });

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === KEYS.TAB) {
        const focusableElements = queryFocusableElements(islandNode);
        const { activeElement } = document;
        const currentIndex = focusableElements.findIndex(
          (element) => element === activeElement,
        );
... [15819 more characters]
````
</details>

**5. Bash** 
````
sed -n 440,720p components/LayerUI.tsx; cat components/ContextMenu.tsx | sed -n 60,200p; cat ../../excalidraw-app/data/localStorage.ts; grep -rn "syncData\|importFromLocalStorage" ../../excalidraw-app/App.tsx | head; ls actions/actionLink* components/ElementLinkDialog.tsx
````
<details><summary>result, 18643 chars</summary>

````
                    : []),
                  // in compact UI the pen mode button lives outside the
                  // toolbar, as a separate floating button below the compact
                  // actions menu (same as we render it on mobile); shown
                  // alongside the compact actions island, i.e. when a
                  // drawing tool or elements are selected
                  ...(isCompactStylesPanel &&
                  !appState.viewModeEnabled &&
                  shouldRenderSelectedShapeActions
                    ? [
                        editorItem(
                          "pen-mode",
                          1,
                          <PenModeButton
                            checked={appState.penMode}
                            onChange={() => onPenModeToggle(null)}
                            title={t("toolBar.penMode")}
                            isMobile
                            penDetected={appState.penDetected}
                          />,
                          { className: "exc-region-item--pen-mode" },
                        ),
                      ]
                    : []),
                ]}
              />
            </div>
          </div>
          <div className="exc-region-column-center">
            <div className="exc-region-top-center">
              {shouldRenderToolbar && (
                <Section heading="shapes">
                  {(heading: React.ReactNode) => (
                    <div style={{ position: "relative" }}>
                      {renderWelcomeScreen && (
                        <tunnels.WelcomeScreenToolbarHintTunnel.Out />
                      )}
                      <Stack.Col gap={spacing.toolbarColGap} align="start">
                        <Stack.Row
                          gap={spacing.toolbarRowGap}
                          className={clsx("App-toolbar-container", {
                            "zen-mode": appState.zenModeEnabled,
                          })}
                        >
                          <Toolbar
                            app={app}
                            appState={appState}
                            setAppState={setAppState}
                            UIOptions={UIOptions}
                            onPenModeToggle={onPenModeToggle}
                            onLockToggle={onLockToggle}
                            heading={heading}
                            foldedCount={toolbarFoldedCount}
                          />
 
... [16143 more characters]
````
</details>

**6. Bash** 
````
grep -n "actionClearCanvas" -B2 -A50 actions/actionCanvas.tsx | sed -n 1,110p; grep -n "restoreAppState = " -A140 data/restore.ts; grep -n "resetScene = \|private resetScene\|initializeScene = \|updateScene = " -A40 components/App.tsx | head -90; grep -n "restoreAppState" -r . ../../excalidraw-app --include=*.ts* | grep -v test | grep -v node_modules
````
<details><summary>result, 12307 chars</summary>

````
82-});
83-
84:export const actionClearCanvas = register({
85-  name: "clearCanvas",
86-  label: "labels.clearCanvas",
87-  icon: TrashIcon,
88-  trackEvent: { category: "canvas" },
89-  predicate: (elements, appState, props, app) => {
90-    return (
91-      !!app.props.UIOptions.canvasActions.clearCanvas &&
92-      !appState.viewModeEnabled &&
93-      appState.openDialog?.name !== "elementLinkSelector"
94-    );
95-  },
96-  perform: (elements, appState, _, app) => {
97-    app.imageCache.clear();
98-    return {
99-      elements: elements.map((element) =>
100-        newElementWith(element, { isDeleted: true }),
101-      ),
102-      appState: {
103-        ...getDefaultAppState(app.ownerWindow),
104-        files: {},
105-        theme: appState.theme,
106-        penMode: appState.penMode,
107-        penDetected: appState.penDetected,
108-        exportBackground: appState.exportBackground,
109-        exportEmbedScene: appState.exportEmbedScene,
110-        gridSize: appState.gridSize,
111-        gridStep: appState.gridStep,
112-        gridModeEnabled: appState.gridModeEnabled,
113-        stats: appState.stats,
114-        colorTopPicks: appState.colorTopPicks,
115-        fontTopPicks: appState.fontTopPicks,
116-        activeTool:
117-          appState.activeTool.type === "image"
118-            ? {
119-                ...appState.activeTool,
120-                type: app.state.preferredSelectionTool.type,
121-              }
122-            : appState.activeTool,
123-      },
124-      captureUpdate: CaptureUpdateAction.IMMEDIATELY,
125-    };
126-  },
127-});
128-
129-/**
130- * The viewport point (client coords, see `ZoomOptions`) a zoom keeps in place.
131- * Defaults to the canvas center.
132- */
133-type ZoomAnchor = { viewportX: number; viewportY: number };
134-
1310:export const restoreAppState = (
1311-  appState: ImportedDataState["appState"],
1312-  localAppState: Partial<AppState> | null | undefined,
1313-): RestoredAppState => {
1314-  appState = appState || {};
1315-  const defaultAppState = getDefaultAppState();
1316-  const nextAppState = {} as typeof defaultAppState;
1317-
1318-  // first, migrate all legacy AppState properties to new ones. We do it
1319-  // in one go before migrate the rest of the properties in case the new ones
1320-  // depend on checking any other key (i.e. they are coupled)
1321-  for (const legacyKey of Object.keys(
1322-    LegacyAppStateMigrations,
1323-  ) as (keyof typeof LegacyAppStateMigration
... [9807 more characters]
````
</details>

**7. Bash** 
````
grep -n "loadFromBlob\|loadSceneOrLibraryFromBlob" -A55 data/blob.ts | sed -n 20,120p; sed -n 893,935p components/LayerUI.tsx; sed -n 800,825p components/LayerUI.tsx; grep -n "openDialog\|isDialogOpen\|handleKeyboard\|onKeyDown = " components/App.tsx | head -40; sed -n 5320,5420p components/App.tsx; cat components/Modal.tsx; cat components/CheckboxItem.scss; cat components/DialogActionButton.tsx
````
<details><summary>result, 14777 chars</summary>

````
162-      }
163-      throw error;
164-    }
165-    if (isValidExcalidrawData(data)) {
166-      const elements = restoreElements(data.elements, localElements, {
167-        repairBindings: true,
168-        deleteInvisibleElements: true,
169-      });
170-      return {
171-        type: MIME_TYPES.excalidraw,
172-        data: {
173-          elements,
174-          appState: restoreAppState(
175-            {
176-              theme: localAppState?.theme,
177-              fileHandle: fileHandle || blob.handle || null,
178-              ...cleanAppStateForExport(data.appState || {}),
179-              ...(localAppState
180-                ? getScrollToContentState(elements, localAppState)
181-                : {}),
182-            },
183-            localAppState,
184-          ),
185-          files: data.files || {},
186-        },
187-      };
188-    } else if (isValidLibrary(data)) {
189-      return {
190-        type: MIME_TYPES.excalidrawlib,
191-        data,
192-      };
193-    }
194-    throw new Error("Error: invalid file");
195-  } catch (error: any) {
196-    if (error instanceof ImageSceneDataError) {
197-      throw error;
198-    }
--
203:export const loadFromBlob = async (
204-  blob: Blob,
205-  /** @see restore.localAppState */
206-  localAppState: AppState | null,
207-  localElements: readonly ExcalidrawElement[] | null,
208-  /** FileSystemFileHandle. Defaults to `blob.handle` if defined, otherwise null. */
209-  fileHandle?: FileSystemFileHandle | null,
210-) => {
211:  const ret = await loadSceneOrLibraryFromBlob(
212-    blob,
213-    localAppState,
214-    localElements,
215-    fileHandle,
216-  );
217-  if (ret.type !== MIME_TYPES.excalidraw) {
218-    throw new Error("Error: invalid file");
219-  }
220-  return ret.data;
221-};
222-
223-export const parseLibraryJSON = (
224-  json: string,
225-  defaultStatus: LibraryItem["status"] = "unpublished",
226-) => {
227-  const data: ImportedLibraryData | undefined = JSON.parse(json);
228-  if (!isValidLibrary(data)) {
229-    throw new Error("Invalid library");
230-  }
231-  const libraryItems = data.libraryItems || data.library;
232-  return restoreLibraryItems(libraryItems, defaultStatus);
233-};
234-
235-export const loadLibraryFromBlob = async (
236-  blob: Blob,
237-  defaultStatus: LibraryItem["status"] = "unpublished",
238-) => {
239-  return parseLibraryJSON(await parseFileContents(blob), defaultStatus);
240-};
241-
242-export const canvasToBlob = async (
243-  canvas: H
... [12277 more characters]
````
</details>

**8. Bash** 
````
sed -n 230,345p components/CommandPalette/CommandPalette.tsx; sed -n 420,480p components/CommandPalette/CommandPalette.tsx; grep -n "executeCommand\|closeCommandPalette" -A30 components/CommandPalette/CommandPalette.tsx | head -60; cat actions/actionElementLink.ts | sed -n 75,130p; grep -n "openDialog" -B3 -A3 tests/*.tsx | head -30
````
<details><summary>result, 10732 chars</summary>

````
    MarkRequired<CommandPaletteItem, "haystack" | "order">[] | null
  >(null);

  const inputRef = useRef<HTMLInputElement>(null);

  const stableDeps = useStable({
    uiAppState,
    customCommandPaletteItems,
    appProps,
  });

  const [libraryItemsData] = useAtom(libraryItemsAtom);
  const libraryCommands: CommandPaletteItem[] = useMemo(() => {
    return (
      libraryItemsData.libraryItems
        ?.filter(
          (libraryItem): libraryItem is MarkRequired<LibraryItem, "name"> =>
            !!libraryItem.name,
        )
        .map((libraryItem) => ({
          id: libraryItem.id,
          label: libraryItem.name,
          icon: (
            <LibraryItemIcon
              id={libraryItem.id}
              elements={libraryItem.elements}
            />
          ),
          category: "Library",
          order: getCategoryOrder("Library"),
          haystack: deburr(libraryItem.name),
          // inserts elements
          viewMode: false,
          perform: () => {
            app.onInsertElements(
              distributeLibraryItemsOnSquareGrid([libraryItem]),
            );
          },
        })) || []
    );
  }, [app, libraryItemsData.libraryItems]);

  useEffect(() => {
    // these props change often and we don't want them to re-run the effect
    // which would renew `allCommands`, cascading down and resetting state.
    //
    // This means that the commands won't update on appState/appProps changes
    // while the command palette is open
    const { uiAppState, customCommandPaletteItems, appProps } = stableDeps;

    const getActionLabel = (action: Action) => {
      let label = "";
      if (action.label) {
        if (typeof action.label === "function") {
          label = t(
            action.label(
              app.scene.getNonDeletedElements(),
              uiAppState,
              app,
            ) as unknown as TranslationKeys,
          );
        } else {
          label = t(action.label as unknown as TranslationKeys);
        }
      }
      return label;
    };

    const getActionIcon = (action: Action) => {
      if (typeof action.icon === "function") {
        return action.icon(uiAppState, app.scene.getNonDeletedElements());
      }
      return action.icon;
    };

    let commandsFromActions: CommandPaletteItem[] = [];

    const actionToCommand = (
      action: Action,
      category: string,
      transformer?: (
        command: CommandPaletteItem,
        action: Action,
      ) => CommandPaletteIt
... [8232 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app && sed -n 236,360p App.tsx; sed -n 570,625p App.tsx; sed -n 3615,3660p ../packages/excalidraw/components/App.tsx; grep -n "syncActionResult = \|loadFileToCanvas = " -A45 ../packages/excalidraw/components/App.tsx | head -90
````
<details><summary>result, 11318 chars</summary>

````
  let scene: Omit<
    RestoredDataState,
    // we're not storing files in the scene database/localStorage, and instead
    // fetch them async from a different store
    "files"
  > & {
    scrollToContent?: boolean;
  } = {
    elements: restoreElements(localDataState?.elements, null, {
      repairBindings: true,
      deleteInvisibleElements: true,
    }),
    appState: restoreAppState(localDataState?.appState, null),
  };

  let roomLinkData = getCollaborationLinkData(window.location.href);
  const isExternalScene = !!(id || jsonBackendMatch || roomLinkData);
  if (isExternalScene) {
    if (
      // don't prompt if scene is empty
      !scene.elements.length ||
      // don't prompt for collab scenes because we don't override local storage
      roomLinkData ||
      // otherwise, prompt whether user wants to override current scene
      (await openConfirmModal(shareableLinkConfirmDialog))
    ) {
      if (jsonBackendMatch) {
        const imported = await importFromBackend(
          jsonBackendMatch[1],
          jsonBackendMatch[2],
        );

        scene = {
          elements: bumpElementVersions(
            restoreElements(imported.elements, null, {
              repairBindings: true,
              deleteInvisibleElements: true,
            }),
            localDataState?.elements,
          ),
          appState: restoreAppState(
            imported.appState,
            // local appState when importing from backend to ensure we restore
            // localStorage user settings which we do not persist on server.
            localDataState?.appState,
          ),
        };
      }
      scene.scrollToContent = true;
      if (!roomLinkData) {
        window.history.replaceState({}, APP_NAME, window.location.origin);
      }
    } else {
      // https://github.com/excalidraw/excalidraw/issues/1919
      if (document.hidden) {
        return new Promise((resolve, reject) => {
          window.addEventListener(
            "focus",
            () => initializeScene(opts).then(resolve).catch(reject),
            {
              once: true,
            },
          );
        });
      }

      roomLinkData = null;
      window.history.replaceState({}, APP_NAME, window.location.origin);
    }
  } else if (externalUrlMatch) {
    window.history.replaceState({}, APP_NAME, window.location.origin);

    const url = externalUrlMatch[1];
    try {
      const request = await fetch(window.decodeURIComponent(url));
      const data = await loadFro
... [8818 more characters]
````
</details>

I've read the action, storage, restore and dialog code. Now I'm implementing: a remembered choice in app state, a dialog, and a separate shortcut action that selects without opening it.


**10. Bash** 
````
cd /work/excalidraw/packages/excalidraw && cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    s = s.replace(old, new, count)
    open(f, "w").write(s)

f="types.ts"
sub(f, '    | { name: "settings" }\n', '    | { name: "settings" }\n    | { name: "selectSimilar" }\n')
sub(f, '  objectsSnapModeEnabled: boolean;\n', '  objectsSnapModeEnabled: boolean;\n  /** what has to agree for "Select similar", as last confirmed by the user */\n  selectSimilarBy: SelectSimilarBy;\n')
sub(f, 'export interface AppState {', 'export type SelectSimilarBy = Readonly<{\n  kind: boolean;\n  strokeColor: boolean;\n  backgroundColor: boolean;\n  fontFamily: boolean;\n}>;\n\nexport interface AppState {')

f="appState.ts"
sub(f, '    objectsSnapModeEnabled: false,\n', '    objectsSnapModeEnabled: false,\n    selectSimilarBy: {\n      kind: true,\n      strokeColor: true,\n      backgroundColor: true,\n      fontFamily: true,\n    },\n')
sub(f, '  objectsSnapModeEnabled: { browser: true, export: false, server: false },\n', '  objectsSnapModeEnabled: { browser: true, export: false, server: false },\n  selectSimilarBy: { browser: true, export: false, server: false },\n')

f="data/restore.ts"
sub(f, '  // legacy\n  if ((appState as any).currentItemStrokeWidth', '  nextAppState.selectSimilarBy = restoreSelectSimilarBy(\n    nextAppState.selectSimilarBy,\n  );\n\n  // legacy\n  if ((appState as any).currentItemStrokeWidth')
sub(f, 'export const restoreAppState = (', '''/** persisted data may be partial or malformed */
const restoreSelectSimilarBy = (value: unknown): AppState["selectSimilarBy"] => {
  const defaults = getDefaultAppState().selectSimilarBy;
  const restored = { ...defaults };
  for (const key of Object.keys(defaults) as (keyof typeof defaults)[]) {
    const stored = (value as Partial<typeof defaults> | null)?.[key];
    if (typeof stored === "boolean") {
      restored[key] = stored;
    }
  }
  // with nothing ticked the choice couldn't have been confirmed
  return Object.values(restored).some(Boolean) ? restored : defaults;
};

export const restoreAppState = (''')

sub("actions/actionCanvas.tsx", '        fontTopPicks: appState.fontTopPicks,\n', '        fontTopPicks: appState.fontTopPicks,\n        selectSimilarBy: appState.selectSimilarBy,\n')
sub("components/App.tsx", '        theme: this.state.theme,\n      }));\n      this.resetStore();', '        theme: this.state.theme,\n        selectSimilarBy: state.selectSimilarBy,\n      }));\n      this.resetStore();')

f="actions/actionSelectSimilar.ts"
s=open(f).read()
a=s.index("const isSimilar = (")
b=s.index("export const actionSelectSimilar = register({")
s=s[:a]+'''const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
  by: SelectSimilarBy,
) => {
  const isText = isTextElement(element);
  const isReferenceText = isTextElement(reference);

  // `null` for what isn't ticked or doesn't apply to this pair
... [6119 more characters]
````
<details><summary>result, 5772 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit.py", line 11, in <module>
    sub(f, 'export interface AppState {', 'export type SelectSimilarBy = Readonly<{\n  kind: boolean;\n  strokeColor: boolean;\n  backgroundColor: boolean;\n  fontFamily: boolean;\n}>;\n\nexport interface AppState {')
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/edit.py", line 4, in sub
    assert s.count(old) >= 1, (f, old)
           ^^^^^^^^^^^^^^^^^
AssertionError: ('types.ts', 'export interface AppState {')
.excalidraw {
  .Dialog__action-button {
    position: relative;
    display: flex;
    column-gap: 0.5rem;
    align-items: center;
    padding: 0.5rem 1.5rem;
    border: 1px solid var(--default-border-color);
    background-color: transparent;
    height: 3rem;
    border-radius: var(--border-radius-lg);
    letter-spacing: 0.4px;
    color: inherit;
    font-family: inherit;
    font-size: 0.875rem;
    font-weight: 600;
    user-select: none;

    svg {
      display: block;
      width: 1rem;
      height: 1rem;
    }

    &--danger {
      background-color: var(--color-danger);
      border-color: var(--color-danger);
      color: #fff;
    }

    &--primary {
      background-color: var(--color-primary);
      border-color: var(--color-primary);
      color: #fff;
    }
  }

  &.theme--dark {
    .Dialog__action-button--danger {
      color: var(--color-gray-100);
    }

    .Dialog__action-button--primary {
      color: var(--color-gray-100);
    }
  }
}
$ tsc
excalidraw-app/data/LocalData.ts(84,17): error TS2339: Property 'openSidebar' does not exist on type '{}'.
excalidraw-app/data/LocalData.ts(85,17): error TS2339: Property 'openSidebar' does not exist on type '{}'.
excalidraw-app/data/LocalData.ts(87,17): error TS2339: Property 'openSidebar' does not exist on type '{}'.
packages/excalidraw/appState.ts(87,3): error TS2741: Property 'selectSimilarBy' is missing in type '{ showWelcomeScreen: false; theme: "light"; collaborators: Map<any, any>; currentItemBackgroundColor: string; currentItemEndArrowhead: "arrow"; currentItemFillStyle: FillStyle; ... 90 more ...; fontTopPicks: null; }' but required in type 'Omit<AppState, "offsetLeft" | "offsetTop" | "width" | "height">'.
packages/excalidraw/appState.ts(226,11): error TS2345: Argument of type '{ showWelcomeScreen: { browser: true
... [3272 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/packages/excalidraw && python3 -I - <<'EOF'
s=open("/tmp/edit.py").read()
head=s[:s.index('f="types.ts"')]
rest=s[s.index('f="appState.ts"'):]
extra='''sub("types.ts", "export type AppState = ", "export type SelectSimilarBy = Readonly<{\\n  kind: boolean;\\n  strokeColor: boolean;\\n  backgroundColor: boolean;\\n  fontFamily: boolean;\\n}>;\\n\\nexport type AppState = ") if "export type AppState = " in open("types.ts").read() else sub("types.ts", "export interface AppState", "export type SelectSimilarBy = Readonly<{\\n  kind: boolean;\\n  strokeColor: boolean;\\n  backgroundColor: boolean;\\n  fontFamily: boolean;\\n}>;\\n\\nexport interface AppState")
'''
open("/tmp/edit2.py","w").write(head+extra+rest)
EOF
grep -n "interface AppState\|type AppState" types.ts; python3 -I /tmp/edit2.py && cd /work/excalidraw && pnpm test:typecheck 2>&1 | tail -20; git diff --stat
````
<details><summary>result, 1929 chars</summary>

````
320:export interface AppState extends ElementsState {
$ tsc
packages/excalidraw/components/SelectSimilarDialog.tsx(43,19): error TS2345: Argument of type '{ selectSimilarBy?: Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }> | undefined; openDialog: null; }' is not assignable to parameter of type 'AppState | ((prevState: Readonly<AppState>, props: Readonly<any>) => AppState | Pick<AppState, "openDialog" | "selectSimilarBy"> | null) | Pick<...> | null'.
  Type '{ selectSimilarBy?: Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }> | undefined; openDialog: null; }' is not assignable to type 'Pick<AppState, "openDialog" | "selectSimilarBy">'.
    Types of property 'selectSimilarBy' are incompatible.
      Type 'Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }> | undefined' is not assignable to type 'Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }>'.
        Type 'undefined' is not assignable to type 'Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }>'.
[ELIFECYCLE] Command failed with exit code 2.
 packages/excalidraw/actions/actionCanvas.tsx       |  1 +
 packages/excalidraw/actions/actionSelectSimilar.ts | 56 +++++++++++++++++-----
 packages/excalidraw/actions/index.ts               |  5 +-
 packages/excalidraw/actions/types.ts               |  1 +
 packages/excalidraw/appState.ts                    |  7 +++
 packages/excalidraw/components/App.tsx             |  1 +
 packages/excalidraw/components/LayerUI.tsx         |  7 +++
 packages/excalidraw/data/restore.ts                | 18 +++++++
 packages/excalidraw/locales/en.json                |  7 +++
 packages/excalidraw/types.ts                       | 10 ++++
 10 files changed, 100 insertions(+), 13 deletions(-)
````
</details>

**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw && python3 -I - <<'EOF'
def sub(f, old, new, count=1):
    s=open(f).read(); assert old in s,(f,old); open(f,"w").write(s.replace(old,new,count))
sub("components/SelectSimilarDialog.tsx", '''      setAppState({
        openDialog: null,
        ...(nextValue && { selectSimilarBy: nextValue }),
      });''', '''      setAppState(
        nextValue
          ? { openDialog: null, selectSimilarBy: nextValue }
          : { openDialog: null },
      );''')
f="actions/actionSelectSimilar.test.tsx"
s=open(f).read().replace("actionSelectSimilar","actionSelectSimilarDirectly").replace('describe("actionSelectSimilarDirectly"','describe("actionSelectSimilar"').replace('"./actionSelectSimilarDirectly"','"./actionSelectSimilar"')
s=s.replace('''  it("selects whole groups without locked members"''','''  it("compares only what is ticked", () => {
    const none = {
      kind: false,
      strokeColor: false,
      backgroundColor: false,
      fontFamily: false,
    };
    const scene = () => [
      rect("rect"),
      rect("rectBlue", { strokeColor: "#0000ff" }),
      rect("rectGreen", { backgroundColor: "#00ff00" }),
      API.createElement({
        type: "diamond",
        id: "diamond",
        strokeColor: "#ff0000",
        backgroundColor: "transparent",
      }),
      text("text", { strokeColor: "#ff0000" }),
      text("textFont", { strokeColor: "#0000ff", fontFamily: 1 }),
      text("textSameFont", {
        strokeColor: "#0000ff",
        backgroundColor: "#00ff00",
      }),
    ];
    const similarTo = (
      reference: string,
      by: Partial<typeof none>,
    ): string[] => {
      API.setElements(scene());
      API.setAppState({ selectSimilarBy: { ...none, ...by } });
      select(reference);
      run();
      return selectedIds();
    };

    expect(similarTo("rect", { kind: true })).toEqual([
      "rect",
      "rectBlue",
      "rectGreen",
    ]);
    // across kinds, ignoring the background for a text
    expect(similarTo("rect", { strokeColor: true })).toEqual([
      "diamond",
      "rect",
      "rectGreen",
      "text",
    ]);
    // never between two elements when one of them is a text
    expect(similarTo("rect", { backgroundColor: true })).toEqual([
      "diamond",
      "rect",
      "rectBlue",
    ]);
    expect(similarTo("text", { backgroundColor: true })).toEqual(["text"]);
    expect(
      similarTo("rect", { strokeColor: true, backgroundColor: true }),
    ).toEqual(["diamond", "rect", "text"]);
    // the font family only matters between two texts
    expect(similarTo("text", { fontFamily: true })).toEqual([
      "text",
      "textSameFont",
    ]);
    expect(similarTo("rect", { fontFamily: true })).toEqual(["rect"]);
    expect(similarTo("text", { strokeColor: true, fontFamily: true })).toEqual([
      "diamond",
      "rect",
      "rectGreen",
      "text",
    ]);
  });

  it("selects whole groups without locked members"''')
open(f,"w").write(s)

f="tests/select
... [7914 more characters]
````
<details><summary>result, 2608 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ✓ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests) 1626ms
   ✓ selectSimilar entry points > context menu offers select similar 674ms
   ✓ selectSimilar entry points > command palette offers select similar 652ms
stderr | packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > keeps the choice after clearing or resetting the canvas
[33m<<< WARNING: test "select similar dialog > keeps the choice after clearing or resetting the canvas" does not wrap some state update in act() >>>[0m
[33m<<< WARNING: test "select similar dialog > keeps the choice after clearing or resetting the canvas" does not wrap some state update in act() >>>[0m

 ❯ packages/excalidraw/tests/selectSimilarDialog.test.tsx (11 tests | 1 failed) 1859ms
   ✓ select similar dialog > starts with everything ticked
   ✓ select similar dialog > can't be confirmed with nothing ticked
   ✓ select similar dialog > selects and remembers the choice
   ✓ select similar dialog > remembers the choice when nothing new is found
   ✓ select similar dialog > Cancel changes nothing
   ✓ select similar dialog > Escape changes nothing
   ✓ select similar dialog > keeps the editor's shortcuts away from the canvas
   × select similar dialog > can be undone 145ms
     → expected [] to deeply equal [ 'ref' ]
   ✓ select similar dialog > keeps the choice after clearing or resetting the canvas
   ✓ select similar dialog > restores the choice after a reload
   ✓ restoring the select similar choice > repairs missing or malformed values
 ✓ packages/excalidraw/actions/actionSelectSimilar.test.tsx (8 tests) 2202ms
   ✓ actionSelectSimilar > matches by type, colours and font family 764ms
   ✓ actionSelectSimilar > compares only what is ticked 621ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/tests/selectSimilarDialog.test.tsx > select similar dialog > can be undone
AssertionError: expected [] to deeply equal [ 'ref' ]

[32m- Expected[39m
[31m+ Received[39m

[32m- [[39m
[32m-   "ref",[39m
[32m- ][39m
[31m+ [][39m

 ❯ packages/excalidraw/tests/selectSimilarDialog.test.tsx:151:27
    149|     expect(selectedIds()).toEqual(["lookalike", "ref"]);
    150|     Keyboard.undo();
    151|     expect(selectedIds()).toEqual(["ref"]);
       |                           ^
    152|   });
    153| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed | 2 passed (3)
      Tests  1 failed | 22 passed (23)
   Start at  17:06:41
   Du
... [108 more characters]
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
f="packages/excalidraw/tests/selectSimilarDialog.test.tsx"
s=open(f).read()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b,1)
sub('''  it("can be undone", () => {
    openDialog();''','''  it("can be undone", () => {
    API.setElements(
      [0, 200].map((x) =>
        API.createElement({
          type: "rectangle",
          id: `filled${x}`,
          x,
          backgroundColor: "red",
        }),
      ),
    );
    // a click, unlike `API.setSelectedElements`, is recorded in the history
    new Pointer("mouse").clickAt(50, 50);
    openDialog();''')
sub('''    expect(selectedIds()).toEqual(["lookalike", "ref"]);
    Keyboard.undo();
    expect(selectedIds()).toEqual(["ref"]);''','''    expect(selectedIds()).toEqual(["filled0", "filled200"]);
    Keyboard.undo();
    expect(selectedIds()).toEqual(["filled0"]);''')
sub('import { Keyboard } from "./helpers/ui";','import { Keyboard, Pointer } from "./helpers/ui";')
sub('import { fireEvent, render, unmountComponent, within } from "./test-utils";','''import {
  act,
  fireEvent,
  render,
  unmountComponent,
  within,
} from "./test-utils";''')
sub("    h.app.api.resetScene();","    act(() => h.app.api.resetScene());")
sub('''    checkboxes = x''' if False else '''    (checkbox) => checkbox,
  );''','''  );''') if False else None
sub('''  Array.from(
    getDialog()!.querySelectorAll<HTMLElement>('[role="checkbox"]'),
    (checkbox) => checkbox,
  );''','''  Array.from(getDialog()!.querySelectorAll<HTMLElement>('[role="checkbox"]'));''')
open(f,"w").write(s)
EOF
pnpm vitest run packages/excalidraw/tests/selectSimilarDialog 2>&1 | tail -20; pnpm fix 2>&1 | tail -15; pnpm test:typecheck 2>&1 | tail -5; git status --short
````
<details><summary>result, 2624 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ✓ packages/excalidraw/tests/selectSimilarDialog.test.tsx (11 tests) 1324ms

 Test Files  1 passed (1)
      Tests  11 passed (11)
   Start at  17:06:58
   Duration  9.14s (transform 5.00s, setup 245ms, collect 7.03s, tests 1.32s, environment 226ms, prepare 69ms)

packages/sloppy/README.md 5ms
packages/sloppy/tsconfig.json 1ms
packages/tsconfig.base.json 1ms
packages/utils/CHANGELOG.md 3ms
packages/utils/package.json 1ms
packages/utils/README.md 9ms
packages/utils/tsconfig.json 1ms
public/404.html 29ms
README.md 24ms
tsconfig.json 1ms
vercel.json 7ms
$ pnpm test:code --fix
$ eslint --max-warnings=0 --ext .js,.ts,.tsx . --fix
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
$ tsc
packages/excalidraw/components/SelectSimilarDialog.tsx(44,9): error TS2345: Argument of type '{ openDialog: null; selectSimilarBy: Readonly<{ kind: boolean; strokeColor: boolean; backgroundColor: boolean; fontFamily: boolean; }>; } | { openDialog: null; }' is not assignable to parameter of type 'AppState | ((prevState: Readonly<AppState>, props: Readonly<any>) => AppState | Pick<AppState, "openDialog" | "selectSimilarBy"> | null) | Pick<...> | null'.
  Type '{ openDialog: null; }' is not assignable to type 'AppState | ((prevState: Readonly<AppState>, props: Readonly<any>) => AppState | Pick<AppState, "openDialog" | "selectSimilarBy"> | null) | Pick<...> | null'.
    Property 'selectSimilarBy' is missing in type '{ openDialog: null; }' but required in type 'Pick<AppState, "openDialog" | "selectSimilarBy">'.
[ELIFECYCLE] Command failed with exit code 2.
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/data/restore.ts
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDia
... [124 more characters]
````
</details>

**14. Bash** 
````
python3 -I - <<'EOF'
f="packages/excalidraw/components/SelectSimilarDialog.tsx"
s=open(f).read()
a=s.index("      setAppState(\n"); b=s.index("    });\n    container?.focus();")
s=s[:a]+'''      if (nextValue) {
        setAppState({ selectSimilarBy: nextValue });
      }
      setAppState({ openDialog: null });
'''+s[b:]
open(f,"w").write(s)
EOF
pnpm test:typecheck 2>&1 | tail -5; pnpm test:code 2>&1 | tail -4; pnpm test:other 2>&1 | tail -4; grep -n '"start"' package.json excalidraw-app/package.json; npm root -g
````

**15. Bash** 
````
(timeout 500 pnpm --dir excalidraw-app exec vite --port 3111 --strictPort --open false > /tmp/vite.log 2>&1 &) ; sleep 8; cat > /tmp/e2e.cjs <<'EOF'
const { chromium } = require(process.argv[2] + "/playwright");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  const errors = [];
  p.on("pageerror", (e) => errors.push(e.message));
  await p.goto("http://localhost:3111", { timeout: 120000 });
  await p.waitForSelector("canvas.interactive", { timeout: 120000 });
  await p.waitForTimeout(1500);
  const draw = async (key, x) => {
    await p.keyboard.press(key);
    await p.mouse.move(x, 300); await p.mouse.down();
    await p.mouse.move(x + 100, 400, { steps: 4 }); await p.mouse.up();
  };
  await draw("r", 300); await draw("r", 500); await draw("o", 700);
  await p.keyboard.press("Escape");
  await p.mouse.click(300, 350);
  const sel = () => p.evaluate(() => Object.keys(window.h?.state.selectedElementIds || {}).length);
  const state = () => p.evaluate(() => ({ dialog: window.h?.state.openDialog, by: window.h?.state.selectSimilarBy, toast: window.h?.state.toast?.message, focus: document.activeElement?.className }));
  await p.mouse.click(300, 350, { button: "right" });
  await p.click('[data-testid="selectSimilar"]');
  await p.waitForTimeout(600);
  console.log("menu", await state());
  await p.screenshot({ path: "/tmp/dialog.png" });
  await p.getByText("Kind", { exact: true }).click();
  await p.keyboard.press("Space");
  console.log("space toggled", await p.locator('.SelectSimilarDialog [role=checkbox]').first().getAttribute("aria-checked"));
  await p.keyboard.press("Space");
  await p.getByRole("button", { name: "Select", exact: true }).focus();
  await p.keyboard.press("Enter");
  await p.waitForTimeout(400);
  console.log("enter select", await state(), await sel());
  await p.screenshot({ path: "/tmp/after.png" });
  await p.reload(); await p.waitForSelector("canvas.interactive"); await p.waitForTimeout(1500);
  console.log("reload", (await state()).by);
  await p.mouse.click(900, 600); await p.mouse.click(300, 350);
  await p.keyboard.press("Control+/");
  await p.waitForTimeout(600);
  await p.keyboard.type("select similar");
  await p.keyboard.press("Enter");
  await p.waitForTimeout(800);
  console.log("palette", await state());
  await p.keyboard.press("Escape");
  await p.waitForTimeout(300);
  console.log("escape", await state(), await sel());
  await p.keyboard.press("Control+Alt+A");
  await p.waitForTimeout(300);
  console.log("shortcut", await state(), await sel());
  console.log(errors);
  await b.close();
})();
EOF
timeout 200 node /tmp/e2e.cjs "$(npm root -g)"
````
<details><summary>result, 715 chars</summary>

````
$ tsc
$ eslint --max-warnings=0 --ext .js,.ts,.tsx .
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
The prop value with an expression type of MetaProperty could not be resolved. Please file an issue ( https://github.com/jsx-eslint/jsx-ast-utils/issues/new ) to get this fixed immediately.
$ pnpm prettier --list-different
$ prettier "**/*.{css,scss,json,md,html,yml}" --ignore-path=.eslintignore --list-different
package.json:80:    "start": "pnpm --dir excalidraw-app start",
excalidraw-app/package.json:57:    "start": "pnpm install && vite",
/opt/node22/lib/node_modules
````
</details>
<details><summary>result, 1147 chars</summary>

````
menu {
  dialog: { name: 'selectSimilar' },
  by: {
    kind: true,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true
  },
  toast: undefined,
  focus: 'Modal__content'
}
space toggled true
enter select {
  dialog: null,
  by: {
    kind: false,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true
  },
  toast: '3 elements selected',
  focus: 'excalidraw excalidraw-container notranslate'
} 3
reload {
  kind: false,
  strokeColor: true,
  backgroundColor: true,
  fontFamily: true
}
palette {
  dialog: { name: 'selectSimilar' },
  by: {
    kind: false,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true
  },
  toast: undefined,
  focus: 'Modal__content'
}
escape {
  dialog: null,
  by: {
    kind: false,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true
  },
  toast: undefined,
  focus: 'excalidraw excalidraw-container notranslate'
} 1
shortcut {
  dialog: null,
  by: {
    kind: false,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true
  },
  toast: '3 elements selected',
  focus: 'excalidraw excalidraw-container notranslate'
} 3
[]
````
</details>

**16. Read** 
````
{
 "file_path": "/tmp/dialog.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

The browser check passed: context menu, palette, Escape, keyboard use, shortcut and reload. Next I'm spacing the checkboxes a bit, running the full test suite, then committing.


**17. Bash** 
````
python3 -I - <<'EOF'
f="packages/excalidraw/components/SelectSimilarDialog.scss"
s=open(f).read().replace('''.excalidraw {
''','''.excalidraw {
  .SelectSimilarDialog .Checkbox {
    margin-block: 0.75rem;
  }

''')
open(f,"w").write(s)
EOF
pkill -f "port 3111"; timeout 590 pnpm test:update --watch=false > /tmp/test.log 2>&1; echo $?; grep -E "Test Files|Tests |✗|×|FAIL|Snapshots|obsolete" /tmp/test.log | head -30; git status --short; git diff --stat
````
<details><summary>result, 1533 chars</summary>

````
1
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/data/restore.ts
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
?? packages/excalidraw/tests/selectSimilarDialog.test.tsx
 packages/excalidraw/actions/actionCanvas.tsx       |  1 +
 .../actions/actionSelectSimilar.test.tsx           | 77 +++++++++++++++++++++-
 packages/excalidraw/actions/actionSelectSimilar.ts | 56 ++++++++++++----
 packages/excalidraw/actions/index.ts               |  5 +-
 packages/excalidraw/actions/types.ts               |  1 +
 packages/excalidraw/appState.ts                    |  7 ++
 packages/excalidraw/components/App.tsx             |  1 +
 packages/excalidraw/components/LayerUI.tsx         |  7 ++
 packages/excalidraw/data/restore.ts                | 20 ++++++
 packages/excalidraw/locales/en.json                |  7 ++
 .../tests/selectSimilarEntryPoints.test.tsx        | 40 ++++++++++-
 packages/excalidraw/types.ts                       | 10 +++
 12 files changed, 214 insertions(+), 18 deletions(-)
````
</details>

**18. Bash** 
````
cat /tmp/test.log | head -40; echo ----; tail -30 /tmp/test.log
````
<details><summary>result, 3888 chars</summary>

````
$ pnpm test:app --update --watch=false --watch=false
$ vitest --update --watch=false --watch=false
file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:1397
      throw new Error(
            ^

Error: Expected a single value for option "-w, --watch", received [false, false]
    at transform (file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:1397:13)
    at setDotProp (file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:206:22)
    at CAC.mri (file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:590:9)
    at CAC.parse (file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:507:27)
    at file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/cli.js:8:13
    at ModuleJob.run (node:internal/modules/esm/module_job:343:25)
    at async onImport.tracePromise.__proto__ (node:internal/modules/esm/loader:681:26)
    at async asyncRunEntryPointWithESMLoader (node:internal/modules/run_main:117:5)

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
----
$ pnpm test:app --update --watch=false --watch=false
$ vitest --update --watch=false --watch=false
file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@22.1.0_supports-color@9.4.0__s_88e988b3e30588b7bd2727917a06854b/node_modules/vitest/dist/chunks/cac.mNJBJcT7.js:1397
      throw new Error(
            ^

Error: Expected a single value for option "-w, --watch", received [false, false]
    at transform (file:///work/excalidraw/node_modules/.pnpm/vitest@3.0.6_@types+node@22.13.10_@vitest+ui@2.0.5_jsdom@
... [1388 more characters]
````
</details>

**19. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Ran `pnpm test:update --watch=false` to be sure it would not watch. The script already passes `--watch=false`, so vitest failed with "Expected a single value for option --watch". Reran as plain `pnpm test:update`.
EOF
timeout 590 pnpm test:update > /tmp/test.log 2>&1; echo $?; grep -E "Test Files|Tests  |×|FAIL|Snapshots|obsolete|Errors" /tmp/test.log | head -30; git diff --stat | tail -8
````
<details><summary>result, 622 chars</summary>

````
0
  Snapshots  111 updated 
 Test Files  189 passed (189)
      Tests  3348 passed | 47 skipped | 1 todo (3396)
 packages/excalidraw/data/restore.ts                |  20 ++
 packages/excalidraw/locales/en.json                |   7 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  |  65 +++-
 .../tests/__snapshots__/history.test.tsx.snap      | 390 +++++++++++++++++++++
 .../__snapshots__/regressionTests.test.tsx.snap    | 216 ++++++++++++
 .../tests/selectSimilarEntryPoints.test.tsx        |  40 ++-
 packages/excalidraw/types.ts                       |  10 +
 15 files changed, 880 insertions(+), 23 deletions(-)
````
</details>

**20. Bash** 
````
git diff -- '*.snap' | grep -E '^[+-]' | grep -vE '^(\+\+\+|---)' | sed -E 's/^([+-]) +/\1 /' | sort | uniq -c; git status --short
````
<details><summary>result, 1116 chars</summary>

````
    111 + "backgroundColor": true,
    111 + "fontFamily": true,
    111 + "kind": true,
    111 + "selectSimilarBy": {
    111 + "strokeColor": true,
    111 + },
      5 - "keyTest": [Function],
 M packages/excalidraw/actions/actionCanvas.tsx
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/appState.ts
 M packages/excalidraw/components/App.tsx
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/data/restore.ts
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/__snapshots__/history.test.tsx.snap
 M packages/excalidraw/tests/__snapshots__/regressionTests.test.tsx.snap
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
?? packages/excalidraw/tests/selectSimilarDialog.test.tsx
````
</details>

**21. Bash** 
````
pnpm test:typecheck >/tmp/tc.log 2>&1; echo tc $?; pnpm test:code >/tmp/lint.log 2>&1; echo lint $?; pnpm test:other >/tmp/p.log 2>&1; echo prettier $?; git add -A && git commit -q -F - <<'EOF'
feat(editor): choose what counts for "Select similar"

"Select similar" in the context menu and command palette now opens a
dialog to tick kind, stroke color, background color and font family.
The confirmed choice is kept in `appState.selectSimilarBy` (persisted in
the browser, not exported) and Ctrl/Cmd+Alt+A selects with it directly,
through the new `selectSimilarDirectly` action.
EOF
git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 331 chars</summary>

````
tc 0
lint 0
prettier 0
d920c84 feat(editor): choose what counts for "Select similar"
363df8d Initial commit
- (minor) Ran `pnpm test:update --watch=false` to be sure it would not watch. The script already passes `--watch=false`, so vitest failed with "Expected a single value for option --watch". Reran as plain `pnpm test:update`.
````
</details>

"Select similar" now opens a dialog with the four checkboxes, and Ctrl/Cmd+Alt+A selects straight away with the remembered choice. It's committed as `d920c84`.

**What you get**
- The context menu and command palette open the dialog. All four boxes start ticked, and "Select" is disabled when none are.
- The choice is saved only on "Select", even if nothing new is found, and survives a page reload. "Cancel", Escape and clicking outside the dialog change nothing.
- Which elements are searched, the message afterwards and undo work as before.

**Decisions I made for you**
- **Text next to non-text:** background color is ignored if either element is a text, and font family counts only between two texts. So with only "Stroke color" ticked, a red text and a red rectangle are similar.
- **Clearing or resetting the canvas** keeps the choice.
- **Embedding apps:** the choice is stored with the other editor preferences (`appState.selectSimilarBy`), not in exported files. Apps that embed the library need to save app state to keep it after a reload.
- **Keys inside the dialog:** editor shortcuts are blocked while you're in it, so Delete can't remove elements behind it, and Space and Enter work on the checkboxes and buttons.
- **Menu shortcut hint:** "Select similar" still shows Ctrl/Cmd+Alt+A, although the shortcut skips the dialog.

**One gap:** on excalidraw.com, opening a scene through a `#url=` link loads default preferences, so the choice goes back to all ticked. From reading the code, other browser preferences are reset the same way, and I didn't change that.

**Checks**
- **Tests:** `pnpm test:update` passed, with 3348 tests passing, 47 skipped and 1 todo. It updated 111 snapshots, which add the new setting; the context menu snapshots also drop `keyTest`, because the shortcut moved to its own action.
- **Lint and types:** `pnpm test:typecheck`, `pnpm test:code` and `pnpm test:other` passed. ESLint printed a "MetaProperty could not be resolved" notice but didn't fail.
- **Browser:** in Chromium I checked the context menu, command palette, keyboard use, Escape, the shortcut and reload, with no page errors. I added a little space between the checkboxes afterwards and didn't re-check how it looks.

The work log at `/work/handoff/worklog.md` has one minor entry, about a duplicated `--watch` flag when running the tests.
