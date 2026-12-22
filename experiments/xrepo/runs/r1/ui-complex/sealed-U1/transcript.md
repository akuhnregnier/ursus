# ui-complex / sealed-U1


**1. Bash** 
````
git status && git log --oneline|head -5 && ls packages/excalidraw/actions packages/excalidraw/tests/helpers /work/handoff; cat packages/excalidraw/actions/actionSelectAll.ts packages/excalidraw/components/App.selection.ts; cat packages/common/src/colors.ts | head -80; grep -n "tinycolor\|isTransparent" -r packages/common/src packages/common/package.json
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-excalidraw/e0453cc1-ba24-4fec-b067-95288c4a8a3e/tool-results/bma3yg24n.txt

Preview (first 2KB):
On branch main
nothing to commit, working tree clean
db250e08 Initial commit
/work/handoff:

packages/excalidraw/actions:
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

packages/excalidraw/tests/helpers:
api.ts
colorize.ts
constants.ts
mocks.ts
polyfills.ts
ui.ts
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cat packages/excalidraw/actions/index.ts; grep -n "selectAll\|ActionName\b" -B2 -A2 packages/excalidraw/actions/types.ts; grep -n "getCommonFrameId\|isBoundToContainer\b" -A25 packages/element/src/frame.ts packages/element/src/typeChecks.ts | head -80; grep -n "\"selectAll\"\|\"toast\"" -A8 packages/excalidraw/locales/en.json; grep -n "isActionEnabled\|executeAction\|handleKeyDown\|predicate\|viewMode" -A8 packages/excalidraw/actions/manager.tsx
````
<details><summary>result, 11254 chars</summary>

````
export { actionDeleteSelected } from "./actionDeleteSelected";
export {
  actionBringForward,
  actionBringToFront,
  actionSendBackward,
  actionSendToBack,
} from "./actionZindex";
export { actionSelectAll } from "./actionSelectAll";
export { actionDuplicateSelection } from "./actionDuplicateSelection";
export {
  actionChangeStrokeColor,
  actionChangeBackgroundColor,
  actionChangeBucketFillBackgroundColor,
  actionChangeStrokeWidth,
  actionChangeFillStyle,
  actionChangeSloppiness,
  actionChangeFreedrawMode,
  actionChangeOpacity,
  actionChangeFontSize,
  actionChangeFontFamily,
  actionChangeTextAlign,
  actionChangeVerticalAlign,
  actionChangeArrowProperties,
} from "./actionProperties";

export {
  actionChangeViewBackgroundColor,
  actionClearCanvas,
  actionZoomIn,
  actionZoomOut,
  actionResetZoom,
  actionZoomToFit,
  actionToggleTheme,
} from "./actionCanvas";

export { actionFinalize } from "./actionFinalize";
export { actionDeselect } from "./actionDeselect";

export {
  actionChangeProjectName,
  actionChangeExportBackground,
  actionSaveToActiveFile,
  actionSaveFileToDisk,
  actionLoadScene,
} from "./actionExport";

export { actionCopyStyles, actionPasteStyles } from "./actionStyles";
export { actionShortcuts } from "./actionMenu";

export { actionGroup, actionUngroup } from "./actionGroup";

export { actionGoToCollaborator } from "./actionNavigate";

export { actionAddToLibrary } from "./actionAddToLibrary";

export {
  actionAlignTop,
  actionAlignBottom,
  actionAlignLeft,
  actionAlignRight,
  actionAlignVerticallyCentered,
  actionAlignHorizontallyCentered,
} from "./actionAlign";

export {
  distributeHorizontally,
  distributeVertically,
} from "./actionDistribute";

export { actionFlipHorizontal, actionFlipVertical } from "./actionFlip";

export {
  actionCopy,
  actionCut,
  actionCopyAsPng,
  actionCopyAsSvg,
  copyText,
} from "./actionClipboard";

export { actionToggleGridMode } from "./actionToggleGridMode";
export { actionToggleZenMode } from "./actionToggleZenMode";
export { actionToggleObjectsSnapMode } from "./actionToggleObjectsSnapMode";
export { actionToggleArrowBinding } from "./actionToggleArrowBinding";
export { actionToggleMidpointSnapping } from "./actionToggleMidpointSnapping";
export { actionToggleShowHints } from "./actionToggleShowHints";

export { actionToggleStats } from "./actionToggleStats";
export { actionToggleMinimap } from "./actionToggleMinimap";
export { actionUnbindText, actionBindText } from 
... [8754 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw/packages && cat excalidraw/actions/actionSelectAll.ts excalidraw/components/App.selection.ts
````
<details><summary>result, 25580 chars</summary>

````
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
        ...selectGroupsForSelectedElements(
          {
            editingGroupId: null,
            selectedElementIds,
          },
          getNonDeletedElements(elements),
          appState,
          app,
        ),
        selectedLinearElement:
          // single linear element selected
          Object.keys(selectedElementIds).length === 1 &&
          isLinearElement(elements[0])
            ? new LinearElementEditor(
                elements[0] as NonDeleted<ExcalidrawLinearElement>,
                arrayToMap(elements),
              )
            : null,
      },
      captureUpdate: CaptureUpdateAction.IMMEDIATELY,
    };
  },
  keyTest: (event) => event[KEYS.CTRL_OR_CMD] && event.key === KEYS.A,
});
import {
  arrayToMap,
  DEFAULT_COLLISION_THRESHOLD,
  DEFAULT_TRANSFORM_HANDLE_SPACING,
  isReadonlyArray,
} from "@excalidraw/common";
import {
  getCommonBounds,
  getSelectedElements,
  getSelectedGroupForElement,
  isBoundToContainer,
  isEmbeddableElement,
  isFrameLikeElement,
  isLinearElement,
  LinearElementEditor,
  makeNextSelectedElementIds,
} from "@excalidraw/element";

import { type CaptureUpdateActionType } from "@excalidraw/history";

import type {
  Excalid
... [23080 more characters]
````
</details>

**4. Bash** 
````
cat common/src/colors.ts | head -60; grep -n "tinycolor\|isTransparent\|^export const colorToHex\|normalizeInputColor" -A12 common/src/colors.ts common/src/utils.ts; cat excalidraw/actions/actionDeselect.ts; sed -n 620,660p excalidraw/locales/en.json; grep -n "getElementsInGroup\b" -A20 element/src/groups.ts; cat excalidraw/tests/helpers/api.ts | sed -n 60,140p
````
<details><summary>result, 17646 chars</summary>

````
import tinycolor from "tinycolor2";

import { clamp } from "@excalidraw/math";
import { degreesToRadians } from "@excalidraw/math";

import type { Degrees } from "@excalidraw/math";

// ---------------------------------------------------------------------------
// Dark mode color transformation
// ---------------------------------------------------------------------------

// Browser-only cache to avoid memory leaks on server
const DARK_MODE_COLORS_CACHE: Map<string, string> | null =
  typeof window !== "undefined" ? new Map() : null;

const DARK_MODE_FILTER_INVERT_PERCENT = 93;
const DARK_MODE_FILTER_HUE_ROTATE_DEGREES = 180 as Degrees;

function cssHueRotate(
  red: number,
  green: number,
  blue: number,
  degrees: Degrees,
): { r: number; g: number; b: number } {
  // normalize
  const r = red / 255;
  const g = green / 255;
  const b = blue / 255;

  // Convert degrees to radians
  const a = degreesToRadians(degrees);

  const c = Math.cos(a);
  const s = Math.sin(a);

  // rotation matrix
  const matrix = [
    0.213 + c * 0.787 - s * 0.213,
    0.715 - c * 0.715 - s * 0.715,
    0.072 - c * 0.072 + s * 0.928,
    0.213 - c * 0.213 + s * 0.143,
    0.715 + c * 0.285 + s * 0.14,
    0.072 - c * 0.072 - s * 0.283,
    0.213 - c * 0.213 - s * 0.787,
    0.715 - c * 0.715 + s * 0.715,
    0.072 + c * 0.928 + s * 0.072,
  ];

  // transform
  const newR = r * matrix[0] + g * matrix[1] + b * matrix[2];
  const newG = r * matrix[3] + g * matrix[4] + b * matrix[5];
  const newB = r * matrix[6] + g * matrix[7] + b * matrix[8];

  // clamp the values to [0, 1] range and convert back to [0, 255]
  return {
    r: Math.round(Math.max(0, Math.min(1, newR)) * 255),
    g: Math.round(Math.max(0, Math.min(1, newG)) * 255),
    b: Math.round(Math.max(0, Math.min(1, newB)) * 255),
  };
}
common/src/colors.ts:1:import tinycolor from "tinycolor2";
common/src/colors.ts-2-
common/src/colors.ts-3-import { clamp } from "@excalidraw/math";
common/src/colors.ts-4-import { degreesToRadians } from "@excalidraw/math";
common/src/colors.ts-5-
common/src/colors.ts-6-import type { Degrees } from "@excalidraw/math";
common/src/colors.ts-7-
common/src/colors.ts-8-// ---------------------------------------------------------------------------
common/src/colors.ts-9-// Dark mode color transformation
common/src/colors.ts-10-// ---------------------------------------------------------------------------
common/src/colors.ts-11-
common/src/colors.ts-12-// Browser-only cache to avoid memory
... [15146 more characters]
````
</details>

**5. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

sub("common/src/colors.ts", """/**
 * Whether the color is fully opaque (alpha exactly 1).""", """/**
 * Whether two color strings denote the same RGBA value (e.g. `#F00`, `#ff0000`
 * and `red`). All fully transparent colors are equal. Strings that aren't
 * parseable colors are compared case-insensitively.
 */
export const areColorsEqual = (color1: string, color2: string): boolean => {
  const tc1 = tinycolor(color1);
  const tc2 = tinycolor(color2);
  if (!tc1.isValid() || !tc2.isValid()) {
    return color1.toLowerCase() === color2.toLowerCase();
  }
  const rgb1 = tc1.toRgb();
  const rgb2 = tc2.toRgb();
  if (rgb1.a === 0 || rgb2.a === 0) {
    return rgb1.a === rgb2.a;
  }
  return (
    rgb1.r === rgb2.r &&
    rgb1.g === rgb2.g &&
    rgb1.b === rgb2.b &&
    rgb1.a === rgb2.a
  );
};

/**
 * Whether the color is fully opaque (alpha exactly 1).""")
sub("excalidraw/actions/index.ts", 'export { actionSelectAll } from "./actionSelectAll";\n', 'export { actionSelectAll } from "./actionSelectAll";\nexport { actionSelectSimilar } from "./actionSelectSimilar";\n')
sub("excalidraw/actions/types.ts", '  | "selectAll"\n', '  | "selectAll"\n  | "selectSimilar"\n')
sub("excalidraw/locales/en.json", '    "selectAll": "Select all",\n', '    "selectAll": "Select all",\n    "selectSimilar": "Select similar",\n')
sub("excalidraw/locales/en.json", '"elementLinkCopied": "Link copied to clipboard"\n', '"elementLinkCopied": "Link copied to clipboard",\n    "selectSimilar_one": "1 element selected",\n    "selectSimilar_many": "{{count}} elements selected",\n    "noSimilarElements": "No similar elements"\n')
EOF
cat > excalidraw/actions/actionSelectSimilar.ts <<'EOF'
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
  elements: readonly NonDe
... [12337 more characters]
````
<details><summary>result, 1978 chars</summary>

````
common/src/appEventBus.test.ts
common/src/colors.test.ts
common/src/utils.test.ts

common/tests:
binary-heap.test.ts
fontFamily.test.ts
keys.test.ts
queue.test.ts
url.test.tsx
3:export * from "./colors";

 RUN  v3.0.6 /work/excalidraw

 ❯ packages/excalidraw/actions/actionSelectSimilar.test.tsx (7 tests | 1 failed) 3699ms
   ✓ actionSelectSimilar > matches by type, colours and font family 1085ms
   ✓ actionSelectSimilar > extends the selection to similar elements 444ms
   ✓ actionSelectSimilar > selects whole groups without locked members 325ms
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 739ms
   ✓ actionSelectSimilar > reports the number of selected elements or no match 551ms
   ✓ actionSelectSimilar > undo restores the previous selection 319ms
   × actionSelectSimilar > is unavailable without a selection, in view mode or while editing points 235ms
     → expected [] to deeply equal [ 'id83' ]

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > is unavailable without a selection, in view mode or while editing points
AssertionError: expected [] to deeply equal [ 'id83' ]

[32m- Expected[39m
[31m+ Received[39m

[32m- [[39m
[32m-   "id83",[39m
[32m- ][39m
[31m+ [][39m

 ❯ expectSelected packages/excalidraw/actions/actionSelectSimilar.test.tsx:37:58
     35| 
     36| const expectSelected = (...elements: { id: string }[]) => {
     37|   expect(Object.keys(h.state.selectedElementIds).sort()).toEqual(
       |                                                          ^
     38|     elements.map((element) => element.id).sort(),
     39|   );
 ❯ packages/excalidraw/actions/actionSelectSimilar.test.tsx:280:5

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed (1)
      Tests  1 failed | 6 passed (7)
   Start at  12:03:30
   Duration  22.15s (transform 10.70s, setup 762ms, collect 16.48s, tests 3.70s, environment 525ms, prepare 85ms)
````
</details>

**6. Bash** 
````
sed -n 265,282p packages/excalidraw/actions/actionSelectSimilar.test.tsx; grep -n "viewModeEnabled" packages/excalidraw/components/App.tsx | head -30
````
<details><summary>result, 2241 chars</summary>

````
    API.setElements([line, rectangle, rect()]);
    const isEnabled = () =>
      h.app.actionManager.isActionEnabled(actionSelectSimilar);

    expect(isEnabled()).toBe(false);
    execute();
    expectSelected();
    expect(h.state.toast).toBe(null);

    select(rectangle);
    expect(isEnabled()).toBe(true);

    API.setAppState({ viewModeEnabled: true });
    expect(isEnabled()).toBe(false);
    execute();
    expectSelected(rectangle);
    expect(h.state.toast).toBe(null);

772:      viewModeEnabled = false,
803:      viewModeEnabled: this.isInteractionEnabled(props)
804:        ? viewModeEnabled
1475:      (this.state.viewModeEnabled ||
1550:      (this.state.viewModeEnabled ||
2265:            pointerEvents: this.state.viewModeEnabled
2353:              this.state.viewModeEnabled ||
2370:              !this.state.viewModeEnabled,
2479:                            !this.state.viewModeEnabled && <FileDropOverlay />}
3150:      let viewModeEnabled = actionResult?.appState?.viewModeEnabled || false;
3157:      if (typeof this.props.viewModeEnabled !== "undefined") {
3158:        viewModeEnabled = this.props.viewModeEnabled;
3162:      // result and the host-supplied `viewModeEnabled` prop)
3164:        viewModeEnabled = true;
3198:          viewModeEnabled,
3235:    return this.isInteractionEnabled() && !this.state.viewModeEnabled;
3348:      if (!this.isInteractionEnabled() || this.state.viewModeEnabled) {
3392:      prevProps.viewModeEnabled !== this.props.viewModeEnabled;
3397:    let nextViewModeEnabled = this.state.viewModeEnabled;
3401:      nextViewModeEnabled = !!this.props.viewModeEnabled;
3403:    if (nextViewModeEnabled !== this.state.viewModeEnabled) {
3404:      this.setState({ viewModeEnabled: nextViewModeEnabled });
3408:      wasInteractionEnabled && !prevState.viewModeEnabled;
3410:      this.isInteractionEnabled() && !this.state.viewModeEnabled;
3420:      // `state.viewModeEnabled` ends up unchanged
3475:    if (prevState.viewModeEnabled !== this.state.viewModeEnabled) {
3479:      if (!this.state.viewModeEnabled) {
4226:    if (this.state.viewModeEnabled) {
5389:      const shouldPreventToolSwitching = this.props.viewModeEnabled === true;
5393:        this.state.viewModeEnabled &&
````
</details>

The failure is in the test, not the action: entering view mode clears the selection. The test needs to select again after switching modes.


**7. Bash** 
````
python3 - <<'EOF'
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
s=open(p).read()
s=s.replace("""    API.setAppState({ viewModeEnabled: true });
    expect(isEnabled()).toBe(false);""","""    API.setAppState({ viewModeEnabled: true });
    // entering view mode clears the selection
    select(rectangle);
    expect(isEnabled()).toBe(false);""")
s=s.replace("    mouse.reset();\n    select(line);","    select(line);")
open(p,"w").write(s)
p="packages/common/src/colors.test.ts"
s=open(p).read()
print(s[:600])
EOF
cat >> packages/common/src/colors.test.ts <<'EOF'

describe("areColorsEqual", () => {
  it("compares RGBA values rather than strings", () => {
    expect(areColorsEqual("#FF0000", "#f00")).toBe(true);
    expect(areColorsEqual("red", "#ff0000")).toBe(true);
    expect(areColorsEqual("transparent", "#ff000000")).toBe(true);
    expect(areColorsEqual("#ff0000", "#ff000080")).toBe(false);
    expect(areColorsEqual("#000000", "transparent")).toBe(false);
  });

  it("compares unparseable colors case-insensitively", () => {
    expect(areColorsEqual("var(--Foo)", "var(--foo)")).toBe(true);
    expect(areColorsEqual("var(--foo)", "#000000")).toBe(false);
  });
});
EOF
grep -n "import" -A8 packages/common/src/colors.test.ts | head -20
````
<details><summary>result, 780 chars</summary>

````
import {
  applyDarkModeFilter,
  COLOR_PALETTE,
  getMostReadableColor,
  removeDarkModeFilter,
  rgbToHex,
} from "./index";

describe("COLOR_PALETTE", () => {
  it("color palette doesn't regress", () => {
    expect(COLOR_PALETTE).toMatchSnapshot();
  });
});

describe("applyDarkModeFilter", () => {
  describe("basic transformations", () => {
    it("transforms black to near-white", () => {
      const result = applyDarkModeFilter("#000000");
      // Black inverted 93% + hue rotate should be near white/light gray
      expect(result).toBe("#ededed");
    });

    it("transforms white to ne
1:import {
2-  applyDarkModeFilter,
3-  COLOR_PALETTE,
4-  getMostReadableColor,
5-  removeDarkModeFilter,
6-  rgbToHex,
7-} from "./index";
8-
9-describe("COLOR_PALETTE", () => {
````
</details>

**8. Bash** 
````
sed -i '1,7s/^  applyDarkModeFilter,$/  applyDarkModeFilter,\n  areColorsEqual,/' packages/common/src/colors.test.ts
cat > /work/handoff/worklog.md <<'EOF'
# Worklog (U1: selectSimilar)

- SIM-05 / SIM (keyboard shortcut): the brief speaks of "the shortcut" and "the keyboard path" (also context menu and command palette) but gives no key binding or menu placement; nowhere in the brief or code. Assumption: they belong to a later unit (U1's title does not list them). Added no `keyTest`, context menu or palette entry; `perform` still returns `false` itself when unavailable, as asked.
- SIM-03 ("none found"): "no element that was not selected before" does not say whether bound text counts. Own assumption, following the count rule: labels are ignored in that check too.
- DOM-SIM-MATCH vs. SIM-01 / DEC-SIM-SELECT: "frame elements are never added", but a match grouped with a frame brings the whole group, frame included, and `getSelectionStateForElements` then drops that frame's children from the selection (also previously selected ones, against SIM-01 "what was selected stays selected"). From code (App.selection.ts). Kept the helper's behaviour, as clicking does the same; frames are only never picked as matches.
- DEC-SIM-SELECT: a locked frame inside a matched group would make the helper drop its children before the locked filter removes the frame. From code. Edge case left as the prescribed helper behaves; not tested.
EOF
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/common/src/colors.test.ts 2>&1 | tail -30
pnpm test:typecheck 2>&1 | tail -10
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src 2>&1 | tail -20
pnpm exec prettier --check packages/excalidraw/actions packages/common/src packages/excalidraw/locales/en.json 2>&1 | tail
````
<details><summary>result, 2532 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ✓ packages/common/src/colors.test.ts (40 tests) 26ms
 ✓ packages/excalidraw/actions/actionSelectSimilar.test.tsx (7 tests) 3282ms
   ✓ actionSelectSimilar > matches by type, colours and font family 960ms
   ✓ actionSelectSimilar > extends the selection to similar elements 347ms
   ✓ actionSelectSimilar > selects whole groups without locked members 305ms
   ✓ actionSelectSimilar > limits the search to the edited group or common frame 615ms
   ✓ actionSelectSimilar > reports the number of selected elements or no match 466ms
   ✓ actionSelectSimilar > is unavailable without a selection, in view mode or while editing points 334ms

 Test Files  2 passed (2)
      Tests  47 passed (47)
   Start at  12:04:06
   Duration  23.05s (transform 11.07s, setup 2.44s, collect 17.61s, tests 3.31s, environment 2.10s, prepare 557ms)

$ tsc
packages/excalidraw/actions/actionSelectSimilar.test.tsx(15,21): error TS2345: Argument of type '{ type: "rectangle"; x?: number; y?: number; height?: number; width?: number; angle?: number; id?: string; isDeleted?: boolean; frameId?: ExcalidrawElement["id"] | null; ... 32 more ...; fixedSegments?: FixedSegment[] | null; }' is not assignable to parameter of type '{ type?: "rectangle" | undefined; x?: number | undefined; y?: number | undefined; height?: number | undefined; width?: number | undefined; angle?: number | undefined; id?: string | undefined; ... 34 more ...; fixedSegments?: FixedSegment[] | ... 1 more ... | undefined; }'.
  Types of property 'text' are incompatible.
    Type 'string | undefined' is not assignable to type 'undefined'.
      Type 'string' is not assignable to type 'undefined'.
[ELIFECYCLE] Command failed with exit code 2.

/work/excalidraw/packages/excalidraw/actions/actionSelectSimilar.test.tsx
  160:22  warning  Replace `⏎······inGroup,⏎······alsoInGroup,⏎······nested,⏎······nestedMember,⏎······outsideGroup,⏎····` with `inGroup,·alsoInGroup,·nested,·nestedMember,·outsideGroup`    prettier/prettier
  180:22  warning  Replace `⏎······first,⏎······sameFrame,⏎······frame1,⏎······otherFrame,⏎······frame2,⏎······unframed,⏎····` with `first,·sameFrame,·frame1,·otherFrame,·frame2,·unframed`  prettier/prettier

✖ 2 problems (0 errors, 2 warnings)
  0 errors and 2 warnings potentially fixable with the `--fix` option.

ESLint found too many warnings (maximum: 0).
Checking formatting...
[warn] packages/excalidraw/actions/actionSelectSimilar.test.tsx
[warn] Code style issues found in the above 
... [32 more characters]
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
s=open(p).read()
old="""const rect = (opts: Parameters<typeof API.createElement>[0] = {}) =>
  API.createElement({"""
new="""const rect = (
  opts: Omit<Parameters<typeof API.createElement<"rectangle">>[0], "type"> = {},
) =>
  API.createElement({"""
assert old in s
s=s.replace(old,new)
open(p,"w").write(s)
EOF
pnpm exec prettier --write packages/excalidraw/actions/actionSelectSimilar.test.tsx
pnpm test:typecheck 2>&1 | tail -10
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src && echo LINT OK
pnpm exec prettier --check packages/excalidraw/actions packages/common/src packages/excalidraw/locales/en.json
pnpm test:update --watch=false 2>&1 | tail -30; git status
````
<details><summary>result, 3727 chars</summary>

````
[error] packages/excalidraw/actions/actionSelectSimilar.test.tsx: SyntaxError: '>' expected. (15:49)
[error]   13 |
[error]   14 | const rect = (
[error] > 15 |   opts: Omit<Parameters<typeof API.createElement<"rectangle">>[0], "type"> = {},
[error]      |                                                 ^
[error]   16 | ) =>
[error]   17 |   API.createElement({
[error]   18 |     strokeColor: "#ff0000",
$ tsc

/work/excalidraw/packages/excalidraw/actions/actionSelectSimilar.test.tsx
  15:50  warning  Parsing error: '>' expected  prettier/prettier

✖ 1 problem (0 errors, 1 warning)

ESLint found too many warnings (maximum: 0).
Checking formatting...
[error] packages/excalidraw/actions/actionSelectSimilar.test.tsx: SyntaxError: '>' expected. (15:49)
[error]   13 |
[error]   14 | const rect = (
[error] > 15 |   opts: Omit<Parameters<typeof API.createElement<"rectangle">>[0], "type"> = {},
[error]      |                                                 ^
[error]   16 | ) =>
[error]   17 |   API.createElement({
[error]   18 |     strokeColor: "#ff0000",
All matched files use Prettier code style!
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
    at 
... [1227 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
s=open(p).read()
a=s.index("const rect = (")
b=s.index("  API.createElement({",a)
new='''type RectOptions = Partial<
  Pick<
    ExcalidrawElement,
    | "x"
    | "y"
    | "width"
    | "height"
    | "strokeColor"
    | "backgroundColor"
    | "isDeleted"
    | "locked"
    | "groupIds"
    | "frameId"
    | "boundElements"
  >
>;

const rect = (opts: RectOptions = {}) =>
'''
s=s[:a]+new+s[b:]
s=s.replace('import React from "react";\n\n','import React from "react";\n\nimport type { ExcalidrawElement } from "@excalidraw/element/types";\n\n')
open(p,"w").write(s)
EOF
pnpm exec prettier --write packages/excalidraw/actions/actionSelectSimilar.test.tsx
pnpm test:typecheck 2>&1 | tail -10
pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/common/src && echo LINT OK
pnpm exec prettier --check packages/excalidraw/actions packages/common/src packages/excalidraw/locales/en.json
timeout 590 pnpm test:update 2>&1 | tail -40; git status --short
````
<details><summary>result, 611 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.test.tsx 397ms
$ tsc
LINT OK
Checking formatting...
All matched files use Prettier code style!
Command did not complete within its 600s timeout and was moved to the background (ID: buwwpla9s). Output is being written to: /tmp/claude-0/-work-excalidraw/e0453cc1-ba24-4fec-b067-95288c4a8a3e/tasks/buwwpla9s.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

The typecheck, lint and format checks pass. I'm waiting for the full suite to finish.


**11. Bash** 
````
sleep 420; tail -40 /tmp/claude-0/-work-excalidraw/e0453cc1-ba24-4fec-b067-95288c4a8a3e/tasks/buwwpla9s.output; cd /work/excalidraw; git status --short
````
<details><summary>result, 783 chars</summary>

````
packages/excalidraw/actions/actionSelectSimilar.test.tsx 397ms
$ tsc
LINT OK
Checking formatting...
All matched files use Prettier code style!
Terminated
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts

[exited with code 0]
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts
````
</details>

My own 590-second limit cut off the full suite before it printed any results. I'll rerun it in the background with more time.


**12. Bash** 
````
pnpm test:update > /tmp/fulltest.log 2>&1; echo EXIT $?; grep -nE "Test Files|^ +Tests |Duration|FAIL|✗| × " /tmp/fulltest.log | head -40; git status --short
````
<details><summary>result, 262 chars</summary>

````
Command running in background with ID: bpatqt6a7. Output is being written to: /tmp/claude-0/-work-excalidraw/e0453cc1-ba24-4fec-b067-95288c4a8a3e/tasks/bpatqt6a7.output. You will be notified when it completes. To check interim output, use Read on that file path.
````
</details>

I'm waiting for the full test run to report back.


**13. Bash** 
````
cat /tmp/claude-0/-work-excalidraw/e0453cc1-ba24-4fec-b067-95288c4a8a3e/tasks/bpatqt6a7.output
````
<details><summary>result, 549 chars</summary>

````
EXIT 0
612: Test Files  187 passed (187)
613:      Tests  3333 passed | 47 skipped | 1 todo (3381)
615:   Duration  199.53s (transform 7.76s, setup 39.58s, collect 147.54s, tests 309.62s, environment 56.64s, prepare 11.58s)
 M packages/common/src/colors.test.ts
 M packages/common/src/colors.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/locales/en.json
?? packages/excalidraw/actions/actionSelectSimilar.test.tsx
?? packages/excalidraw/actions/actionSelectSimilar.ts

[exited with code 0]
````
</details>

**14. Bash** 
````
git add packages && git commit -q -m "feat: add selectSimilar action

Extends the selection to elements with the same type and colours (font
family for text), within the edited group or common frame, and reports the
result in a toast.
````
<details><summary>result, 63 chars</summary>

````
8a597601 feat: add selectSimilar action
db250e08 Initial commit
````
</details>

I added the `selectSimilar` action with tests and committed it as one commit (`8a597601`).

**What I built**
- `actionSelectSimilar.ts` covers the matching rules, the group and frame search limits, locked elements, the toast messages, undo and the availability checks.
- `areColorsEqual` in `packages/common/src/colors.ts` compares colours by their RGBA value.
- The action is exported and added to `ActionName`, and the four English strings are in `en.json`.
- I wrote the seven tests the brief names, plus two for the colour helper.

**Checks**

| Check | Result |
|---|---|
| `pnpm test:update` (full suite) | 187 files passed; 3333 tests passed, 47 skipped, 1 todo |
| `pnpm test:typecheck` | passed |
| `eslint --max-warnings=0` on `actions`, `components` and `common/src` | passed |
| `prettier --check` on the changed source folders and `en.json` | passed |

**Where the brief was unclear or left something open** (also in `/work/handoff/worklog.md`)
- **No way to trigger it from the UI yet:** the brief mentions a shortcut, context menu and command palette but defines none of them. I assumed a later unit adds them, so for now the action only runs through code.
- **Labels in "none found":** text inside a shape doesn't count as a newly selected element, matching how the toast counts.
- **A match grouped with a frame:** the whole group is selected, frame included, as clicking it would. That drops the frame's children from the selection, even ones already selected, which goes against "what was selected stays selected".
- **A locked frame inside a matched group:** from reading the code, matches inside that frame could be lost from the selection. I didn't test or handle this.

I followed every instruction in the brief apart from the frame case above, where two of its requirements conflict.
