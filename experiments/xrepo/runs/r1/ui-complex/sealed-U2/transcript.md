# ui-complex / sealed-U2


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls /work/handoff; cat /work/handoff/* 2>/dev/null; ls packages/excalidraw/actions/ | head -80; cat packages/excalidraw/actions/actionSelectAll.ts; ls packages/excalidraw/actions/*imilar*; grep -rn "selectSimilar" packages --include=*.ts* --include=en.json | grep -v node_modules
````
<details><summary>result, 4002 chars</summary>

````
8a597601 feat: add selectSimilar action
db250e08 Initial commit
actionAddToLibrary.ts
actionAlign.tsx
actionBoundText.tsx
actionCanvas.tsx
actionClipboard.tsx
actionCropEditor.tsx
actionDeleteSelected.test.tsx
actionDeleteSelected.tsx
actionDeselect.ts
actionDistribute.tsx
actionDuplicateSelection.test.tsx
actionDuplicateSelection.tsx
actionElementLink.ts
actionElementLock.test.tsx
actionElementLock.ts
actionExport.tsx
actionFinalize.tsx
actionFlip.test.tsx
actionFlip.ts
actionFrame.ts
actionGroup.tsx
actionHistory.tsx
actionLinearEditor.tsx
actionLink.tsx
actionMenu.tsx
actionNavigate.tsx
actionPieSlice.ts
actionProperties.test.tsx
actionProperties.tsx
actionSelectAll.ts
actionSelectSimilar.test.tsx
actionSelectSimilar.ts
actionStyles.ts
actionTextAutoResize.ts
actionToggleArrowBinding.tsx
actionToggleGridMode.tsx
actionToggleMidpointSnapping.tsx
actionToggleMinimap.tsx
actionToggleObjectsSnapMode.tsx
actionToggleSearchMenu.ts
actionToggleShapeSwitch.tsx
actionToggleShowHints.tsx
actionToggleStats.tsx
actionToggleViewMode.tsx
actionToggleWrap.ts
actionToggleZenMode.tsx
actionZindex.tsx
colorTargets.ts
index.ts
manager.tsx
register.ts
shortcuts.ts
types.ts
import { getNonDeletedElements } from "@excalidraw/element";
import { LinearElementEditor } from "@excalidraw/element";
import { isLinearElement, isTextElement } from "@excalidraw/element";

import { arrayToMap, KEYS } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type {
  ExcalidrawElement,
  ExcalidrawLinearElement,
  NonDeleted,
} from "@excalidraw/element/types";

import { selectGroupsForSelectedElements } from "../components/App.selection";

import { selectAllIcon } from "../components/icons";

import { register } from "./register";

export const actionSelectAll = register({
  name: "selectAll",
  label: "labels.selectAll",
  icon: selectAllIcon,
  trackEvent: { category: "canvas" },
  viewMode: false,
  perform: (elements, appState, value, app) => {
    if (appState.selectedLinearElement?.isEditing) {
      return false;
    }

    const selectedElementIds = elements
      .filter(
        (element) =>
          !element.isDeleted &&
          !(isTextElement(element) && element.containerId) &&
          !element.locked,
      )
      .reduce((map: Record<ExcalidrawElement["id"], true>, element) => {
        map[element.id] = true;
        return map;
      }, {});

    return {
      appState: {
        ...appState,
        ...selectGroupsForSelecte
... [1502 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw/packages/excalidraw && cat actions/actionSelectSimilar.ts actions/actionSelectSimilar.test.tsx actions/shortcuts.ts; grep -n "CODES" -A30 ../common/src/keys.ts | head -50; cat actions/index.ts | grep -n -i select
````
<details><summary>result, 19671 chars</summary>

````
import {
  getCommonFrameId,
  getNonDeletedElements,
  getSelectedElements,
  isBoundToContainer,
  isFrameLikeElement,
  isTextElement,
} from "@excalidraw/element";

import { areColorsEqual } from "@excalidraw/common";

import { CaptureUpdateAction } from "@excalidraw/history";

import type {
  ExcalidrawElement,
  NonDeletedExcalidrawElement,
} from "@excalidraw/element/types";

import { getSelectionStateForElements } from "../components/App.selection";

import { selectAllIcon } from "../components/icons";

import { t } from "../i18n";

import { register } from "./register";

import type { AppState } from "../types";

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
  if (isTextElement(element) && isTextElement(reference)) {
    return element.fontFamily === reference.fontFamily;
  }
  return areColorsEqual(element.backgroundColor, reference.backgroundColor);
};

/** the selected elements, without text bound to a container */
const getSelection = (
  elements: readonly NonDeletedExcalidrawElement[],
  appState: Pick<AppState, "selectedElementIds">,
) =>
  getSelectedElements(elements, appState).filter(
    (element) => !isBoundToContainer(element),
  );

const isAvailable = (
  elements: readonly ExcalidrawElement[],
  appState: AppState,
) =>
  !appState.viewModeEnabled &&
  !appState.selectedLinearElement?.isEditing &&
  getSelection(getNonDeletedElements(elements), appState).length > 0;

/**
 * The elements similar to any of the selected ones, within the edited group
 * and the frame common to the selection (if any).
 */
const getSimilarElements = (
  elements: readonly NonDeletedExcalidrawElement[],
  selectedElements: readonly NonDeletedExcalidrawElement[],
  { editingGroupId }: AppState,
) => {
  const references = selectedElements.filter(
    (element) => !isFrameLikeElement(element),
  );
  const commonFrameId = getCommonFrameId(selectedElements);

  return elements.filter(
    (element) =>
      !element.locked &&
      !isFrameLikeElement(element) &&
      !isBoundToContainer(element) &&
      (!editingGroupId || element.groupIds.includes(editingGroupId)) &&
      (!commonFrameId || element.frameId === commonFrameId) &&
      references.some((reference) => isSimilar(element, reference)),
  );
};

export const actionSelectSimilar = register({
  name: "selectSimilar",
 
... [17171 more characters]
````
</details>

**3. Bash** 
````
grep -n "actionSelectAll\|getItems\|viewMode\|type === \"canvas\"" -n components/App.contextMenu.tsx; cat components/App.contextMenu.tsx; grep -n "elementsCommands" -A40 components/CommandPalette/CommandPalette.tsx | head -80; grep -n "selectAll" -B5 -A8 components/HelpDialog.tsx; cat tests/commandPalette.test.tsx | head -60; grep -n "selectAll" -B5 -A10 tests/contextmenu.test.tsx | head -80
````
<details><summary>result, 16920 chars</summary>

````
30:  actionSelectAll,
56:  actionSelectAllElementsInFrame,
173:          contextMenu: { top, left, items: this.getItems(type) },
218:  private getItems = (type: "canvas" | "element"): ContextMenuItems => {
226:    if (type === "canvas") {
227:      if (this.app.state.viewModeEnabled) {
245:        actionSelectAll,
264:    if (this.app.state.viewModeEnabled) {
284:      actionSelectAllElementsInFrame,
import {
  POINTER_BUTTON,
  TOUCH_CTX_MENU_TIMEOUT,
  viewportCoordsToSceneCoords,
} from "@excalidraw/common";

import {
  actionAddToLibrary,
  actionAlignBottom,
  actionAlignHorizontallyCentered,
  actionAlignLeft,
  actionAlignRight,
  actionAlignTop,
  actionAlignVerticallyCentered,
  actionBindText,
  actionBringForward,
  actionBringToFront,
  actionCopy,
  actionCopyAsPng,
  actionCopyAsSvg,
  actionCopyStyles,
  actionCut,
  actionDeleteSelected,
  actionDuplicateSelection,
  actionFlipHorizontal,
  actionFlipVertical,
  actionGroup,
  actionLink,
  actionPasteStyles,
  actionSelectAll,
  actionSendBackward,
  actionSendToBack,
  actionToggleArrowBinding,
  actionConvertToPieSlice,
  actionToggleCropEditor,
  actionToggleElementLock,
  actionToggleGridMode,
  actionToggleLinearEditor,
  actionToggleMidpointSnapping,
  actionToggleMinimap,
  actionToggleObjectsSnapMode,
  actionToggleStats,
  actionToggleZenMode,
  actionUnbindText,
  actionUngroup,
  copyText,
  distributeHorizontally,
  distributeVertically,
} from "../actions";
import { actionWrapTextInContainer } from "../actions/actionBoundText";
import { actionPaste } from "../actions/actionClipboard";
import { actionCopyElementLink } from "../actions/actionElementLink";
import { actionUnlockAllElements } from "../actions/actionElementLock";
import {
  actionRemoveAllElementsFromFrame,
  actionSelectAllElementsInFrame,
  actionWrapSelectionInFrame,
} from "../actions/actionFrame";
import { actionTextAutoResize } from "../actions/actionTextAutoResize";
import { actionToggleViewMode } from "../actions/actionToggleViewMode";
import { trackEvent } from "../analytics";

import { ContextMenu, CONTEXT_MENU_SEPARATOR } from "./ContextMenu";
import { arrangeIcon } from "./icons";

import type App from "./App";
import type { ContextMenuItems } from "./ContextMenu";

type AppContextMenuDependencies = {
  getContainer: () => HTMLDivElement | null;
};

/**
 * The context menu of the canvas: what opens it (a right-click, or a
 * long-press on touch devices), the items it offers for the canvas or for
 * the e
... [14420 more characters]
````
</details>

**4. Bash** 
````
grep -rn "event.code\|CODES\." actions/*.ts* | head -30; cat actions/manager.tsx | sed -n 60,220p; grep -rn "KEYS.A\b" --include=*.ts* . ../../excalidraw-app | grep -v node_modules; grep -n "getShortcutKey\b" -r ../common/src shortcut.ts 2>/dev/null | head
````
<details><summary>result, 8078 chars</summary>

````
actions/actionCanvas.tsx:194:    (event.code === CODES.EQUAL || event.code === CODES.NUM_ADD) &&
actions/actionCanvas.tsx:247:    (event.code === CODES.MINUS || event.code === CODES.NUM_SUBTRACT) &&
actions/actionCanvas.tsx:304:    (event.code === CODES.ZERO || event.code === CODES.NUM_ZERO) &&
actions/actionCanvas.tsx:361:    event.code === CODES.TWO &&
actions/actionCanvas.tsx:403:    event.code === CODES.THREE &&
actions/actionCanvas.tsx:439:    event.code === CODES.ONE &&
actions/actionCanvas.tsx:478:    event.code === CODES.D,
actions/actionClipboard.tsx:275:  keyTest: (event) => event.code === CODES.C && event.altKey && event.shiftKey,
actions/actionDistribute.tsx:91:    !event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.H,
actions/actionDistribute.tsx:124:    !event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.V,
actions/actionFlip.ts:55:  keyTest: (event) => event.shiftKey && event.code === CODES.H,
actions/actionFlip.ts:81:    event.shiftKey && event.code === CODES.V && !event[KEYS.CTRL_OR_CMD],
actions/actionStyles.ts:81:    event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.C,
actions/actionStyles.ts:251:    event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.V,
actions/actionToggleGridMode.tsx:33:  keyTest: (event) => event[KEYS.CTRL_OR_CMD] && event.code === CODES.QUOTE,
actions/actionToggleObjectsSnapMode.tsx:33:    !event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.S,
actions/actionToggleStats.tsx:27:    !event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.SLASH,
actions/actionToggleViewMode.tsx:35:    !event[KEYS.CTRL_OR_CMD] && event.altKey && event.code === CODES.R,
actions/actionZindex.tsx:40:    event.code === CODES.BRACKET_LEFT,
actions/actionZindex.tsx:70:    event.code === CODES.BRACKET_RIGHT,
actions/actionZindex.tsx:100:        event.code === CODES.BRACKET_LEFT
actions/actionZindex.tsx:103:        event.code === CODES.BRACKET_LEFT,
actions/actionZindex.tsx:138:        event.code === CODES.BRACKET_RIGHT
actions/actionZindex.tsx:141:        event.code === CODES.BRACKET_RIGHT,

  constructor(
    updater: UpdaterFn,
    getAppState: () => AppState,
    getElementsIncludingDeleted: () => readonly OrderedExcalidrawElement[],
    app: AppClassProperties,
  ) {
    this.updater = (actionResult) => {
      if (isPromiseLike(actionResult)) {
        actionResult.then((actionResult) => {
          return updater(actionResult);
        });
      } else {
        ret
... [5578 more characters]
````
</details>

**5. Bash** 
````
sed -n 280,335p components/CommandPalette/CommandPalette.tsx; sed -n 376,448p components/CommandPalette/CommandPalette.tsx; grep -n "isCommandAvailable\|predicate\|viewMode" -A6 components/CommandPalette/CommandPalette.tsx | head -90; sed -n 55,140p components/ContextMenu.tsx; sed -n 60,200p tests/contextmenu.test.tsx; sed -n 60,140p tests/commandPalette.test.tsx; grep -n "HelpDialog\|function Shortcut\|const Shortcut\b" -A20 components/HelpDialog.tsx | head -60; cat shortcut.ts
````
<details><summary>result, 18739 chars</summary>

````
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
      ) => CommandPaletteItem,
    ): CommandPaletteItem => {
      const command: CommandPaletteItem = {
        id: action.name,
        label: getActionLabel(action),
        icon: getActionIcon(action),
        category,
        shortcut: getShortcutFromShortcutName(action.name as ShortcutName),
        keywords: action.keywords,
        predicate: action.predicate,
        // same rule as for the action's shortcut: in view mode only actions
        // which opt in can run
        viewMode:
          action.viewMode === true || VIEW_MODE_ACTIONS.has(action.name),
        perform: () => {
          actionManager.executeAction(action, "commandPalette");
        },
      };

      return transformer ? transformer(command, action) : command;
    };

    if (uiAppState && app.scene && actionManager) {
        actionManager.actions.bindText,
        actionManager.actions.unbindText,
        actionManager.actions.copyText,
      ].map((action: Action) =>
        actionToCommand(
          action,
          DEFAULT_CATEGORIES.elements,
          (command, action) => ({
            ...command,
            // without the context menu's selection, "Add to library" is vague
            label:
              action.name === "addToLibrary"
                ? t("labels.addSelectionToLibrary")
                : command.label,
            // element commands act on the selection, on top of whatever
            // else the action requires
            predicate: (elements, appState, appProps, app) =>
              getSelectedElements(elements, appState).length > 0 &&
              (!actio
... [16239 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw/packages && python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
sub('common/src/keys.ts','  C: "KeyC",\n','  A: "KeyA",\n  C: "KeyC",\n')
x='excalidraw/'
sub(x+'actions/actionSelectAll.ts','keyTest: (event) => event[KEYS.CTRL_OR_CMD] && event.key === KEYS.A,','keyTest: (event) =>\n    event[KEYS.CTRL_OR_CMD] && !event.altKey && event.key === KEYS.A,')
p=x+'actions/actionSelectSimilar.ts'
sub(p,'import { areColorsEqual } from','import { areColorsEqual, CODES, KEYS } from')
sub(p,'  predicate: (elements, appState) => isAvailable(elements, appState),\n','''  predicate: (elements, appState) => isAvailable(elements, appState),
  // the physical key, as Option changes `event.key` on macOS
  keyTest: (event) =>
    event[KEYS.CTRL_OR_CMD] &&
    event.altKey &&
    !event.shiftKey &&
    event.code === CODES.A,
''')
p=x+'actions/shortcuts.ts'
sub(p,'      | "selectAll"\n','      | "selectAll"\n      | "selectSimilar"\n')
sub(p,'  selectAll: [getShortcutKey("CtrlOrCmd+A")],\n','  selectAll: [getShortcutKey("CtrlOrCmd+A")],\n  selectSimilar: [getShortcutKey("CtrlOrCmd+Alt+A")],\n')
p=x+'components/App.contextMenu.tsx'
sub(p,'  actionSelectAll,\n  actionSendBackward,','  actionSelectAll,\n  actionSelectSimilar,\n  actionSendBackward,')
sub(p,'      actionSelectAllElementsInFrame,\n      actionRemove','      actionSelectSimilar,\n      actionSelectAllElementsInFrame,\n      actionRemove')
p=x+'components/CommandPalette/CommandPalette.tsx'
sub(p,'        actionManager.actions.selectAllElementsInFrame,\n','        actionManager.actions.selectSimilar,\n        actionManager.actions.selectAllElementsInFrame,\n')
p=x+'components/HelpDialog.tsx'
sub(p,'''              shortcuts={[getShortcutKey("CtrlOrCmd+A")]}
            />
''','''              shortcuts={[getShortcutKey("CtrlOrCmd+A")]}
            />
            <Shortcut
              label={t("labels.selectSimilar")}
              shortcuts={[getShortcutKey("CtrlOrCmd+Alt+A")]}
            />
''')
E
cd excalidraw; grep -n '"toggleElementLock",\|"wrapSelectionInFrame",\|"cut",' tests/contextmenu.test.tsx; grep -n "const Shortcut = " -A50 components/HelpDialog.tsx; grep -rn "helpDialog\|HelpDialog__shortcut\|openDialog.*help" tests/*.tsx | head
````
<details><summary>result, 1795 chars</summary>

````
121:      "cut",
124:      "wrapSelectionInFrame",
133:      "toggleElementLock",
210:      "cut",
213:      "wrapSelectionInFrame",
221:      "toggleElementLock",
262:      "cut",
265:      "wrapSelectionInFrame",
274:      "toggleElementLock",
95:const Shortcut = ({
96-  label,
97-  shortcuts,
98-  isOr = true,
99-}: {
100-  label: string;
101-  shortcuts: string[];
102-  isOr?: boolean;
103-}) => {
104-  const splitShortcutKeys = shortcuts.map((shortcut) => {
105-    const keys = shortcut.endsWith("++")
106-      ? [...shortcut.slice(0, -2).split("+"), "+"]
107-      : shortcut.split("+");
108-
109-    return keys.map((key) => (
110-      <ShortcutKey key={key}>{upperCaseSingleChars(key)}</ShortcutKey>
111-    ));
112-  });
113-
114-  return (
115-    <div className="HelpDialog__shortcut">
116-      <div>{label}</div>
117-      <div className="HelpDialog__key-container">
118-        {[...intersperse(splitShortcutKeys, isOr ? t("helpDialog.or") : "")]}
119-      </div>
120-    </div>
121-  );
122-};
123-
124-const ShortcutKey = (props: { children: React.ReactNode }) => (
125-  <kbd className="HelpDialog__key" {...props} />
126-);
127-
128-export const HelpDialog = ({ onClose }: { onClose?: () => void }) => {
129-  const actionManager = useExcalidrawActionManager();
130-  const handleClose = React.useCallback(() => {
131-    if (onClose) {
132-      onClose();
133-    }
134-  }, [onClose]);
135-
136-  return (
137-    <>
138-      <Dialog
139-        onCloseRequest={handleClose}
140-        title={t("helpDialog.title")}
141-        className={"HelpDialog"}
142-      >
143-        <Header />
144-        <Section title={t("helpDialog.shortcuts")}>
145-          <ShortcutIsland
tests/fileDrop.test.tsx:350:  act(() => h.app.setState({ openDialog: { name: "help" } }));
````
</details>

**7. Bash** 
````
sed -i 's/^      "wrapSelectionInFrame",$/      "selectSimilar",\n      "wrapSelectionInFrame",/' tests/contextmenu.test.tsx
cat > tests/selectSimilarEntryPoints.test.tsx <<'E'
import React from "react";

import { CommandPalette, Excalidraw } from "../index";

import { API } from "./helpers/api";
import { UI } from "./helpers/ui";
import {
  act,
  fireEvent,
  GlobalTestState,
  mockBoundingClientRect,
  render,
  restoreOriginalGetBoundingClientRect,
  waitFor,
} from "./test-utils";

const { h } = window;

const createScene = () => {
  const rect = (x: number, strokeColor: string) =>
    API.createElement({
      type: "rectangle",
      x,
      y: 0,
      width: 50,
      height: 50,
      strokeColor,
      backgroundColor: "#ffc9c9",
    });
  const reference = rect(0, "#ff0000");
  const lookalike = rect(100, "#ff0000");
  const other = rect(200, "#0000ff");
  API.setElements([reference, lookalike, other]);
  return { reference, lookalike, other };
};

const expectSelected = (...elements: { id: string }[]) => {
  expect(Object.keys(h.state.selectedElementIds).sort()).toEqual(
    elements.map((element) => element.id).sort(),
  );
};

const openContextMenu = (clientX: number, clientY: number) => {
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, {
    button: 2,
    clientX,
    clientY,
  });
  const contextMenu = UI.queryContextMenu();
  expect(contextMenu).not.toBeNull();
  return contextMenu!;
};

const queryItem = (container: HTMLElement) =>
  container.querySelector<HTMLElement>('[data-testid="selectSimilar"]');

const openCommandPalette = async () => {
  act(() => {
    API.setAppState({ openDialog: { name: "commandPalette" } });
  });
  await waitFor(() =>
    expect(document.querySelector(".command-palette-dialog")).not.toBeNull(),
  );
  // the commands are listed once "Select all" is
  await waitFor(() =>
    expect(getCommandItem("Canvas background")).toBeDefined(),
  );
};

const closeCommandPalette = async () => {
  act(() => {
    API.setAppState({ openDialog: null });
  });
  await waitFor(() =>
    expect(document.querySelector(".command-palette-dialog")).toBeNull(),
  );
};

const getCommandItem = (label: string) =>
  Array.from(document.querySelectorAll<HTMLElement>(".command-item")).find(
    (item) => item.querySelector(".name")?.textContent === label,
  );

describe("select similar entry points", () => {
  beforeAll(() => {
    mockBoundingClientRect();
  });

  afterAll(() => {
    restoreOriginalGetBoundingClientRect();
  });

  it("context menu offers select similar", async () => {
    await render(<Excalidraw handleKeyboardGlobally />);
    const { reference, lookalike } = createScene();

    // canvas menu
    expect(queryItem(openContextMenu(500, 500))).toBeNull();

    const item = queryItem(openContextMenu(25, 25));
    expect(item).not.toBeNull();
    expectSelected(reference);
    fireEvent.click(item!);
    await waitFor(() => expectSelected(reference, lookalike));

    API.setAppState({ contextM
... [2558 more characters]
````
<details><summary>result, 4708 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests | 1 failed) 2224ms
   ✓ select similar entry points > context menu offers select similar 548ms
   × select similar entry points > command palette offers select similar 1437ms
     → expected undefined to be defined
   ✓ select similar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
   ✓ select similar entry points > help dialog lists the select similar shortcut

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > select similar entry points > command palette offers select similar
AssertionError: expected undefined to be defined
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:66:49
     64|   // the commands are listed once "Select all" is
     65|   await waitFor(() =>
     66|     expect(getCommandItem("Canvas background")).toBeDefined(),
       |                                                 ^
     67|   );
     68| };
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/wait-for.js:118:16

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed (1)
      Tests  1 failed | 3 passed (4)
   Start at  12:28:38
   Duration  7.88s (transform 3.72s, setup 200ms, collect 5.02s, tests 2.22s, environment 180ms, prepare 44ms)


 RUN  v3.0.6 /work/excalidraw

 ✓ packages/excalidraw/tests/contextmenu.test.tsx (14 tests) 2435ms

  Snapshots  5 updated 
 Test Files  1 passed (1)
      Tests  14 passed (14)
   Start at  12:28:47
   Duration  9.55s (transform 4.51s, setup 229ms, collect 6.39s, tests 2.44s, environment 206ms, prepare 45ms)

 packages/common/src/keys.ts                        |   1 +
 packages/excalidraw/actions/actionSelectAll.ts     |   3 +-
 packages/excalidraw/actions/actionSelectSimilar.ts |   8 +-
 packages/excalidraw/actions/shortcuts.ts           |   2 +
 packages/excalidraw/components/App.contextMenu.tsx |   2 +
 .../components/CommandPalette/CommandPalette.tsx   |   1 +
 packages/excalidraw/components/HelpDialog.tsx      |   4 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  | 410 +++++++++++++++++++++
 packages/excalidraw/tests/
... [2208 more characters]
````
</details>

The context menu, shortcut and help dialog tests pass. The one failure is in my own palette test, which waits for a command name that doesn't exist, so I'm fixing that and checking the snapshot diff.


**8. Bash** 
````
sed -i 's/getCommandItem("Canvas background")/getCommandItem("Select all")/' packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx && pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx 2>&1 | tail -30
git diff -U0 packages/excalidraw/tests/__snapshots__ | python3 -I -c '
import sys,re,collections
d=sys.stdin.read()
print("removed",len(re.findall(r"^-(?!--)",d,re.M)))
c=collections.Counter(l.strip() for l in d.split("\n") if l.startswith("+") and re.search(r"\"(name|label)\"",l));print(c)'
````
<details><summary>result, 1721 chars</summary>

````
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests | 1 failed) 2240ms
   ✓ select similar entry points > context menu offers select similar 576ms
   × select similar entry points > command palette offers select similar 1456ms
     → expected undefined to be defined
   ✓ select similar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
   ✓ select similar entry points > help dialog lists the select similar shortcut

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx > select similar entry points > command palette offers select similar
AssertionError: expected undefined to be defined
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:66:42
     64|   // the commands are listed once "Select all" is
     65|   await waitFor(() =>
     66|     expect(getCommandItem("Select all")).toBeDefined(),
       |                                          ^
     67|   );
     68| };
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/.pnpm/@testing-library+dom@10.4.0/node_modules/@testing-library/dom/dist/wait-for.js:118:16

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed (1)
      Tests  1 failed | 3 passed (4)
   Start at  12:29:00
   Duration  10.30s (transform 5.09s, setup 309ms, collect 7.17s, tests 2.24s, environment 244ms, prepare 58ms)

removed 0
Counter({'+        "label": "labels.selectSimilar",': 5, '+        "name": "selectSimilar",': 5})
````
</details>

**9. Bash** 
````
f=packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; sed -i 's/getCommandItem("Select all")/getCommandItem("Zoom in")/; s/once "Select all" is/once "Zoom in" is/' $f && pnpm vitest run $f 2>&1 | grep -E "✓|×|Tests|Error|❯ pack" 
````
<details><summary>result, 611 chars</summary>

````
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests | 1 failed) 1309ms
   ✓ select similar entry points > context menu offers select similar 558ms
   × select similar entry points > command palette offers select similar 479ms
   ✓ select similar entry points > Ctrl+Alt+A selects similar and Ctrl+A selects all
   ✓ select similar entry points > help dialog lists the select similar shortcut
⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯
AssertionError: expected <div …(2)>…(2)</div> to be undefined
 ❯ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx:138:46
      Tests  1 failed | 3 passed (4)
````
</details>

**10. Bash** 
````
sed -n 130,142p packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; grep -n "viewMode\|recent\|lastUsed\|isCommandAvailable" packages/excalidraw/components/CommandPalette/CommandPalette.tsx
````
<details><summary>result, 2868 chars</summary>

````
      expect(getCommandItem("Select similar")).toBeDefined(),
    );
    fireEvent.click(getCommandItem("Select similar")!);
    await waitFor(() => expectSelected(reference, lookalike));

    API.setAppState({ viewModeEnabled: true });
    API.setSelectedElements([reference]);
    await openCommandPalette();
    expect(getCommandItem("Select similar")).toBeUndefined();
  });

  it("Ctrl+Alt+A selects similar and Ctrl+A selects all", async () => {
    await render(<Excalidraw handleKeyboardGlobally />);
87:/** how many recently used commands are remembered */
92:/** ids of recently used commands, the most recent first */
93:const recentPaletteItemIdsAtom = atom<readonly string[]>([]);
97: * menu. They aren't `viewMode: true` actions, as that would also turn on
228:  const [recentIds, setRecentIds] = useAtom(recentPaletteItemIdsAtom);
262:          viewMode: false,
325:        viewMode:
326:          action.viewMode === true || VIEW_MODE_ACTIONS.has(action.name),
411:        actionManager.actions.viewMode,
459:          viewMode: false,
491:          viewMode: false,
511:          viewMode: true,
520:          viewMode: false,
531:          viewMode: false,
550:          viewMode: false,
573:          viewMode: false,
604:              viewMode: false,
621:          viewMode: false,
630:          viewMode: false,
646:          viewMode: false,
662:        //   viewMode: false,
707:  const isCommandAvailable = useStableCallback(
712:      if (command.viewMode === false && appState.viewModeEnabled) {
731:    uiAppState.viewModeEnabled
734:  // The commands offered as "recently used", the most recent first: those
736:  // most recent one alone, which then renders as disabled.
740:  const recentCommands = useMemo(() => {
745:    const remembered = recentIds
749:      .filter((command) => isCommandAvailable(command))
755:    recentIds,
758:    isCommandAvailable,
774:          if (isCommandAvailable(command, app.state)) {
778:              [id, ...ids.filter((recentId) => recentId !== id)].slice(
810:      // in the order they're rendered (the recently used ones aren't
815:          : recentCommands.filter((command) => isCommandAvailable(command))),
910:              .filter((command) => isCommandAvailable(command))
912:            ...libraryCommands.filter((command) => isCommandAvailable(command)),
915:            .filter((command) => isCommandAvailable(command))
919:      const availableRecentCommands = recentCommands.filter((command) =>
920:        isCommandA
... [368 more characters]
````
</details>

**11. Bash** 
````
python3 - <<'E'
p='packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx'
s=open(p).read()
a=s.index('    await openCommandPalette();\n    expect(getCommandItem("Select similar")).toBeUndefined();\n    await closeCommandPalette();')
b=s.index('  it("Ctrl+Alt+A selects similar')
s=s[:a]+'''    // absence is checked before the command is ever run: the palette keeps
    // the last used one listed, disabled, while it is unavailable
    await openCommandPalette();
    expect(getCommandItem("Select similar")).toBeUndefined();
    await closeCommandPalette();

    API.setAppState({ viewModeEnabled: true });
    API.setSelectedElements([reference]);
    await openCommandPalette();
    expect(getCommandItem("Select similar")).toBeUndefined();
    await closeCommandPalette();

    API.setAppState({ viewModeEnabled: false });
    API.setSelectedElements([reference]);
    await openCommandPalette();
    await waitFor(() =>
      expect(getCommandItem("Select similar")).toBeDefined(),
    );
    fireEvent.click(getCommandItem("Select similar")!);
    await waitFor(() => expectSelected(reference, lookalike));
  });

'''+s[b:]
open(p,'w').write(s)
E
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'E'
## U2
- SIM-07: the brief says the command is absent with nothing selected and in view mode. It does not mention that the palette keeps the last used command listed under "Recently used" (disabled) when it is unavailable. Source: code (CommandPalette.tsx, `recentCommands`). Left that generic behaviour unchanged; the test checks absence before the command is first run.
E
f=packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
pnpm vitest run $f packages/excalidraw/tests/contextmenu.test.tsx packages/excalidraw/tests/commandPalette.test.tsx packages/excalidraw/actions/actionSelectSimilar.test.tsx 2>&1 | grep -E "✓|×|Tests|Error|❯ pack|Snap"
pnpm test:typecheck 2>&1 | tail -5; echo tc=${PIPESTATUS[0]}
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/tests packages/common/src; echo lint=$?
pnpm exec prettier --check $(git diff --name-only | grep -v snap) $f; echo pr=$?
pnpm vitest run 2>&1 | tail -30
````
<details><summary>result, 4590 chars</summary>

````
 ✓ packages/excalidraw/actions/actionSelectSimilar.test.tsx (7 tests) 2289ms
   ✓ actionSelectSimilar > matches by type, colours and font family 764ms
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 412ms
   ✓ actionSelectSimilar > reports the number of selected elements or no match 312ms
 ✓ packages/excalidraw/tests/contextmenu.test.tsx (14 tests) 4288ms
   ✓ contextMenu element > shows context menu for canvas 407ms
   ✓ contextMenu element > shows context menu for element 623ms
   ✓ contextMenu element > shows context menu for element 447ms
   ✓ contextMenu element > shows 'Group selection' in context menu for multiple selected elements 347ms
   ✓ contextMenu element > shows 'Ungroup selection' in context menu for group inside selected elements 409ms
   ✓ contextMenu element > selecting 'Send backward' in context menu sends element backward 300ms
   ✓ contextMenu element > selecting 'Bring to front' in context menu brings element to front 395ms
 ✓ packages/excalidraw/tests/commandPalette.test.tsx (17 tests) 5044ms
   ✓ command palette > keeps a command as last used when its label changes 589ms
   ✓ command palette > opens the library when another sidebar tab is open 329ms
   ✓ command palette > lists selection commands only when something is selected 390ms
   ✓ command palette > lists distribute only for 3+ elements without frames 476ms
   ✓ command palette > cuts a whole ellipse down to a pie slice 419ms
   ✓ command palette > recently used > offers the most recent commands which apply to the selection 680ms
   ✓ command palette > recently used > follows a selection change while open 375ms
   ✓ command palette > recently used > stays on a recently used library item when the scene changes 334ms
 ✓ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests) 1228ms
   ✓ select similar entry points > context menu offers select similar 592ms
   ✓ select similar entry points > command palette offers select similar 412ms
      Tests  42 passed (42)
$ tsc
tc=0

/work/excalidraw/packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
   65:22  warning  Replace `⏎····expect(getCommandItem("Zoom·in")).toBeDefined(),⏎··` with `·expect(getCommandItem("Zoom·in")).toBeDefined()`                    prettier/prettier
  109:12  warning  Replace `⏎······viewModeMenu.querySelector('[data-testid="copy"]'),⏎····` with `viewModeMenu.querySelector('[data-testid="copy"]')`           prettier/prettier
  138:24  warning  Replace `⏎··
... [2090 more characters]
````
</details>

**12. Bash** 
````
f=packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx; pnpm exec prettier --write $f && pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/tests packages/common/src; echo lint=$?; pnpm test:other 2>&1 | tail -4; pnpm test:typecheck | tail -2; pnpm vitest run $f 2>&1 | grep -E "Tests"
git add -A . && git commit -qm "feat: add entry points for selectSimilar

Context menu, command palette, Ctrl/Cmd+Alt+A and help dialog.
selectAll no longer matches when Alt is held.
````
<details><summary>result, 912 chars</summary>

````
packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx 255ms
lint=0
$ pnpm prettier --list-different
$ prettier "**/*.{css,scss,json,md,html,yml}" --ignore-path=.eslintignore --list-different
$ tsc
      Tests  4 passed (4)

 packages/common/src/keys.ts                        |   1 +
 packages/excalidraw/actions/actionSelectAll.ts     |   3 +-
 packages/excalidraw/actions/actionSelectSimilar.ts |   8 +-
 packages/excalidraw/actions/shortcuts.ts           |   2 +
 packages/excalidraw/components/App.contextMenu.tsx |   2 +
 .../components/CommandPalette/CommandPalette.tsx   |   1 +
 packages/excalidraw/components/HelpDialog.tsx      |   4 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  | 410 +++++++++++++++++++++
 packages/excalidraw/tests/contextmenu.test.tsx     |   3 +
 .../tests/selectSimilarEntryPoints.test.tsx        | 175 +++++++++
 10 files changed, 607 insertions(+), 2 deletions(-)
````
</details>

"Select similar" is now in the element context menu, the command palette, the help dialog and on Ctrl/Cmd+Alt+A. Ctrl/Cmd+A still selects everything. It's all in one commit.

**What changed**
- **Shortcut:** it matches the physical A key, so macOS Option (`å`) works. "Select all" now ignores the shortcut when Alt is held, so the two no longer clash.
- **Menus and dialog:** the context menu item sits directly before "Select all elements in frame", and the help dialog row comes right after "Select all".
- **Tests:** there are four new tests in `tests/selectSimilarEntryPoints.test.tsx`. In `contextmenu.test.tsx` I added the item to all three expected element-menu lists; the snapshot diff adds only the new item.

**Checks**
- **Full test suite:** 188 files passed (3337 tests passed, 47 skipped, 1 todo). After that run I only reformatted the new test file, then re-ran its 4 tests, which pass.
- **Type check and Prettier:** `pnpm test:typecheck` and `pnpm test:other` pass.
- **Lint:** ESLint with `--max-warnings=0` passes on `actions`, `components`, `tests` and `common/src`.

**One behaviour to know about:** after someone has used "Select similar" from the palette, it stays listed under "Recently used", greyed out, when it isn't available (nothing selected or view mode). The palette does this for the last command used, so I left it alone. The test checks that the command is absent before it has ever been run, and I noted this in `/work/handoff/worklog.md`.

I followed the rest of the brief as written.
