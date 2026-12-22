# 1 / build-U1


**1. Bash** 
````
cd /work/excalidraw; cat .claude/skills/ursus-implement/SKILL.md; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline|head -5; git status --short; ls /work/handoff
````
<details><summary>result, 8453 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [5953 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw/packages/excalidraw; git show --stat HEAD|head -60; cat actions/actionSelectAll.ts; ls actions/*elect*; cat actions/actionSelectSimilar*.ts*; ls tests/selectSimilar* ; grep -rn "selectSimilar\|SelectSimilar\|SELECT_SIMILAR" --include=*.ts* --include=*.json . ../common/src | grep -v node_modules
````
<details><summary>result, 20120 chars</summary>

````
commit e61229f7a9286dd8edef98e29e5ba04a5d171162
Author: Dev <dev@localhost>
Date:   Tue Dec 22 16:46:07 2026 +0000

    spec: select similar lets the user choose what counts
    
    Spec only; the code does not satisfy these nodes yet.
    
    Open decisions: DOM-SIM-MATCH, DEC-SIM-ACTIONS, DATA-SIM-CHOICE,
    SIM-01, SIM-05, SIM-06, SIM-07, SIM-08, SIM-10, SIM-11, SIM-12, SIM-13,
    SIM-14, SIM-15

 specgraph/graph.json                             | 40 ++++++++++++++++++++++++
 specgraph/nodes/behaviors/SIM-01.json            |  2 +-
 specgraph/nodes/behaviors/SIM-02.json            |  2 +-
 specgraph/nodes/behaviors/SIM-03.json            |  2 +-
 specgraph/nodes/behaviors/SIM-04.json            |  2 +-
 specgraph/nodes/behaviors/SIM-05.json            | 11 ++++---
 specgraph/nodes/behaviors/SIM-06.json            | 12 +++----
 specgraph/nodes/behaviors/SIM-07.json            | 10 +++---
 specgraph/nodes/behaviors/SIM-08.json            |  9 ++++--
 specgraph/nodes/behaviors/SIM-10.json            | 28 +++++++++++++++++
 specgraph/nodes/behaviors/SIM-11.json            | 32 +++++++++++++++++++
 specgraph/nodes/behaviors/SIM-12.json            | 26 +++++++++++++++
 specgraph/nodes/behaviors/SIM-13.json            | 23 ++++++++++++++
 specgraph/nodes/behaviors/SIM-14.json            | 24 ++++++++++++++
 specgraph/nodes/behaviors/SIM-15.json            | 28 +++++++++++++++++
 specgraph/nodes/data_models/DATA-SIM-CHOICE.json | 30 ++++++++++++++++++
 specgraph/nodes/decisions/DEC-SIM-ACTIONS.json   | 40 ++++++++++++++++++++++++
 specgraph/nodes/decisions/DEC-SIM-KEYS.json      | 10 ++++--
 specgraph/nodes/decisions/DEC-SIM-SELECT.json    |  8 +++--
 specgraph/nodes/domains/DOM-SIM-MATCH.json       | 28 ++++++++++++++---
 specgraph/nodes/features/SIM.json                | 20 ++++++++++--
 specgraph/nodes/policies/POL-SIM-CONV.json       | 17 ++++++----
 22 files changed, 363 insertions(+), 41 deletions(-)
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

import { selectGroupsForSelectedElements } from "../components/App.selecti
... [17620 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 13641 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only i
... [11141 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat tests/selectSimilarEntryPoints.test.tsx; cat actions/manager.tsx; cat data/EditorLocalStorage.ts; cat components/ConfirmDialog.tsx components/Dialog.tsx components/Modal.tsx components/CheckboxItem.tsx components/DialogActionButton.tsx
````
<details><summary>result, 23590 chars</summary>

````
import React from "react";

import { CommandPalette, Excalidraw } from "../index";

import { API } from "./helpers/api";
import { act, fireEvent, GlobalTestState, render, waitFor } from "./test-utils";

const { h } = window;

const LABEL = "Select similar";

// `ref` and `lookalike` are similar, `other` is not
const setScene = () => {
  const ref = API.createElement({
    type: "rectangle",
    id: "ref",
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  const lookalike = API.createElement({
    type: "rectangle",
    id: "lookalike",
    x: 100,
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  const other = API.createElement({
    type: "ellipse",
    id: "other",
    x: 200,
    width: 50,
    height: 50,
    backgroundColor: "red",
  });
  API.setElements([ref, lookalike, other]);
  return ref;
};

const selectedIds = () =>
  Object.keys(h.state.selectedElementIds)
    .filter((id) => h.state.selectedElementIds[id])
    .sort();

const openContextMenu = (clientX: number, clientY: number) => {
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, {
    button: 2,
    clientX,
    clientY,
  });
  const menu = document.querySelector<HTMLElement>(".context-menu");
  expect(menu).not.toBeNull();
  return menu!;
};

const menuItem = (menu: HTMLElement) =>
  menu.querySelector('[data-testid="selectSimilar"]');

const getCommandItem = (label: string) =>
  Array.from(document.querySelectorAll<HTMLElement>(".command-item")).find(
    (item) => item.querySelector(".name")?.textContent === label,
  );

const setCommandPalette = async (open: boolean) => {
  act(() => {
    API.setAppState({
      openDialog: open ? { name: "commandPalette" } : null,
    });
  });
  await waitFor(() =>
    expect(!!document.querySelector(".command-palette-dialog")).toBe(open),
  );
  // the commands are collected after the dialog mounts
  if (open) {
    await waitFor(() => expect(getCommandItem("Zoom in")).toBeTruthy());
  }
};

describe("selectSimilar entry points", () => {
  beforeEach(async () => {
    await render(
      <Excalidraw handleKeyboardGlobally>
        <CommandPalette />
      </Excalidraw>,
    );
  });

  it("context menu offers select similar", () => {
    const ref = setScene();
    API.setSelectedElements([ref]);

    // canvas menu, with a selection for the action to be available
    const canvasMenu = openContextMenu(400, 400);
    expect(
      canvasMenu.querySelector('[data-testid="selectAll"]'),
    ).not.toBeNull()
... [21090 more characters]
````
</details>

**5. Bash** 
````
cd /work/excalidraw/packages; grep -n "tinycolor\|^export\|^import\|isTransparent" common/src/colors.ts | head -60; grep -n "EDITOR_LS_KEYS" -A12 common/src/constants.ts; cd excalidraw; grep -n "openDialog\b" -B2 -A14 types.ts | head -40; grep -n "openDialog\|HelpDialog\|ConfirmDialog\|useExcalidrawActionManager\|actionManager\b\|useExcalidrawContainer\|useApp\b\|useExcalidrawSetAppState" components/LayerUI.tsx; grep -n "onKeyDown\b\|handleKeyboardGlobally\|onKeyDown = \|isWritableElement\|openDialog" components/App.tsx | head -60
````
<details><summary>result, 9497 chars</summary>

````
1:import tinycolor from "tinycolor2";
3:import { clamp } from "@excalidraw/math";
4:import { degreesToRadians } from "@excalidraw/math";
6:import type { Degrees } from "@excalidraw/math";
86:export const applyDarkModeFilter = (color: string, enable = true): string => {
96:  const tc = tinycolor(color);
141:export const removeDarkModeFilter = (color: string): string => {
142:  const tc = tinycolor(color);
179:export type ColorTuple = readonly [string, string, string, string, string];
182:export type ColorPaletteCustom = { [key: string]: ColorTuple | string };
183:export type ColorShadesIndexes = [number, number, number, number, number];
185:export const MAX_CUSTOM_COLORS_USED_IN_CANVAS = 5;
186:export const COLORS_PER_ROW = 5;
188:export const DEFAULT_CHART_COLOR_INDEX = 4;
190:export const DEFAULT_ELEMENT_STROKE_COLOR_INDEX = 4;
191:export const DEFAULT_ELEMENT_BACKGROUND_COLOR_INDEX = 1;
193:export const COLOR_PALETTE = {
214:export type ColorPalette = typeof COLOR_PALETTE;
215:export type ColorPickerColor = keyof typeof COLOR_PALETTE;
236:export const COLOR_TOP_PICKS_SLOTS = 5;
239:export const DEFAULT_ELEMENT_STROKE_PICKS = [
248:export const DEFAULT_ELEMENT_BACKGROUND_PICKS = [
259:export const BUCKET_FILL_BACKGROUND_PICKS = [
268:export const DEFAULT_STICKY_NOTE_BG = "#ffdf6b";
270:export const STICKY_NOTE_STROKE_PICKS: ColorTuple =
275:export const STICKY_NOTE_BACKGROUND_PICKS = [
284:export const DEFAULT_CANVAS_BACKGROUND_PICKS = [
299:export const DEFAULT_ELEMENT_STROKE_COLOR_PALETTE = {
311:export const DEFAULT_ELEMENT_BACKGROUND_COLOR_PALETTE = {
325:export const getAllColorsSpecificShade = (index: 0 | 1 | 2 | 3 | 4) => [
345:export const rgbToHex = (r: number, g: number, b: number, a?: number) => {
367:export const setColorAlpha = (color: string, alpha: number): string => {
368:  const tc = tinycolor(color);
380:export const colorToHex = (color: string): string | null => {
381:  const tc = tinycolor(color);
389:export const isTransparent = (color: string) => {
390:  return tinycolor(color).getAlpha() === 0;
396: * NOT the negation of `isTransparent`, which is true only at alpha 0 — a
400:export const isOpaqueColor = (color: string) => {
401:  return tinycolor(color).getAlpha() === 1;
409:export const areColorsEqual = (first: string, second: string): boolean => {
411:    const tc = tinycolor(color);
426:export const COLOR_OUTLINE_CONTRAST_THRESHOLD = 240;
438:export const getMostReadableColor = (
441:): string => tinycolor.mostReadable(background
... [6997 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw/packages; sed -n 385,425p common/src/colors.ts; sed -n 5184,5365p excalidraw/components/App.tsx; sed -n 4150,4190p excalidraw/components/App.tsx; sed -n 2380,2400p excalidraw/components/App.tsx; sed -n 880,900p excalidraw/components/LayerUI.tsx; sed -n 160,200p excalidraw/components/LayerUI.tsx; grep -rn "areColorsEqual" --include=*.ts* . | grep -v node_modules; cd excalidraw; git log -1 --format=%H 65cf215; git show 65cf215 --stat | grep -ic selectsimilar; cat ../../specgraph/nodes/behaviors/SIM-01.json
````
<details><summary>result, 12790 chars</summary>

````
  const { r, g, b, a } = tc.toRgb();
  return rgbToHex(r, g, b, a);
};

export const isTransparent = (color: string) => {
  return tinycolor(color).getAlpha() === 0;
};

/**
 * Whether the color is fully opaque (alpha exactly 1).
 *
 * NOT the negation of `isTransparent`, which is true only at alpha 0 — a
 * partial-alpha color (`#RRGGBBAA`, `rgba(…, 0.5)`) is neither transparent
 * (it renders) nor opaque (what's beneath shows through it).
 */
export const isOpaqueColor = (color: string) => {
  return tinycolor(color).getAlpha() === 1;
};

/**
 * Whether two colors denote the same RGBA value ("#f00" equals "red", and all
 * fully transparent colors are equal). Unparseable strings are compared
 * case-insensitively.
 */
export const areColorsEqual = (first: string, second: string): boolean => {
  const toComparable = (color: string) => {
    const tc = tinycolor(color);
    if (!tc.isValid()) {
      return color.toLowerCase();
    }
    const { r, g, b, a } = tc.toRgb();
    return a === 0 ? "transparent" : `${r},${g},${b},${a}`;
  };

  return toComparable(first) === toComparable(second);
};

// -----------------------------------------------------------------------------
// color contract helpers
// -----------------------------------------------------------------------------

  private onKeyDown = withBatchedUpdates(
    (event: React.KeyboardEvent | KeyboardEvent) => {
      if (!this.isInteractionEnabled()) {
        return;
      }

      // Keys like Delete pressed in a dialog mustn't reach the canvas behind
      // it. Ctrl/Cmd shortcuts still do, e.g. to save.
      if (
        (!event[KEYS.CTRL_OR_CMD] || isArrowKey(event.key)) &&
        (event.target as Element | null)?.closest?.('[aria-modal="true"]')
      ) {
        return;
      }

      // normalize `event.key` when CapsLock is pressed #2372

      if (
        "Proxy" in this.ownerWindow &&
        ((!event.shiftKey && /^[A-Z]$/.test(event.key)) ||
          (event.shiftKey && /^[a-z]$/.test(event.key)))
      ) {
        event = new Proxy(event, {
          get(ev: any, prop) {
            const value = ev[prop];
            if (typeof value === "function") {
              // fix for Proxies hijacking `this`
              return value.bind(ev);
            }
            return prop === "key"
              ? // CapsLock inverts capitalization based on ShiftKey, so invert
                // it back
                event.shiftKey
                ? ev.key.toUpperCase()
                : 
... [10290 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "executeCommand\b\|const executeCommand\|executeAction\|openDialog\|setTimeout\|requestAnimationFrame\|focus()" -A2 components/CommandPalette/CommandPalette.tsx | sed -n 1,140p; cat hooks/useCreatePortalContainer.ts; sed -n 270,300p components/App.contextMenu.tsx; grep -n "onClick" -B3 -A10 components/ContextMenu.tsx
````
<details><summary>result, 5465 chars</summary>

````
185:              appState.openDialog?.name === "commandPalette"
186-                ? null
187-                : ({ name: "commandPalette" } as const);
--
194:              openDialog: nextState,
195-            };
196-          });
--
208:    if (uiAppState.openDialog?.name !== "commandPalette") {
209-      return null;
210-    }
--
328:          actionManager.executeAction(action, "commandPalette");
329-        },
330-      };
--
479:            setAppState({ openDialog: { name: "imageExport" } });
480-          },
481-        },
--
513:            actionManager.executeAction(actionToggleSearchMenu);
514-          },
515-        },
--
523:            actionManager.executeAction(actionToggleShapeSwitch);
524-          },
525-        },
--
635:              openDialog: {
636-                name: "ttd",
637-                tab: "text-to-diagram",
--
651:              openDialog: {
652-                name: "ttd",
653-                tab: "mermaid",
--
700:        openDialog: null,
701-      },
702-      cb,
--
762:  const executeCommand = (
763-    command: CommandPaletteItem,
764-    event: React.MouseEvent | React.KeyboardEvent | KeyboardEvent,
--
766:    if (uiAppState.openDialog?.name === "commandPalette") {
767-      event.stopPropagation();
768-      event.preventDefault();
--
785:          requestAnimationFrame(() => {
786-            document.body.classList.remove("excalidraw-animations-disabled");
787-          });
--
837:        setTimeout(() => {
838:          executeCommand(currentCommand, event);
839-        });
840-      }
--
852:      inputRef?.current?.focus();
853-      return;
854-    }
--
1011:                onClick={(event) => executeCommand(command, event)}
1012-                disabled={!isCommandAvailable(command)}
1013-                onMouseMove={() => setCurrentCommand(command)}
--
1031:                    onClick={(event) => executeCommand(command, event)}
1032-                    onMouseMove={() => setCurrentCommand(command)}
1033-                    showShortcut={app.editorInterface.formFactor !== "phone"}
import { useState, useLayoutEffect } from "react";

import { EVENT, THEME } from "@excalidraw/common";

import {
  useEditorInterface,
  useExcalidrawContainer,
} from "../components/App.context";
import { useUIAppState } from "../context/ui-appState";

export const useCreatePortalContainer = (opts?: {
  className?: string;
  parentSelector?: string;
}) => {
  const [div, setDiv] = useState<HTMLDivElement | null>(null);

  
... [2965 more characters]
````
</details>

I've read the brief and the current code, which implements the older, fixed matching rules. Next I'll rework the action, add the dialog, and then the tests.


**8. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat actions/register.ts components/DialogActionButton.scss components/ConfirmDialog.scss; grep -n "predicate\|isActionEnabled\|isCommandAvailable = " -A2 components/CommandPalette/CommandPalette.tsx; sed -n 370,385p components/HelpDialog.tsx; grep -n "selectSimilar\|\"selectAll\|\"toast\"\|confirmDialog\|\"clearCanvasDialog\"\|\"publishDialog\"" -n locales/en.json; grep -n "getCommonFrameId" -A15 ../element/src/frame.ts
````
<details><summary>result, 5543 chars</summary>

````
import type { Action } from "./types";

export let actions: readonly Action[] = [];

export const register = <
  TData extends any,
  T extends Action<TData> = Action<TData>,
>(
  action: T,
) => {
  actions = actions.concat(action);
  return action as T & {
    keyTest?: unknown extends T["keyTest"] ? never : T["keyTest"];
  };
};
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
@use "../css/variables.module" as *;

.excalidraw {
  .confirm-dialog {
    &-buttons {
      display: flex;
      column-gap: 0.5rem;
      justify-content: flex-end;
    }
  }
}
322:        predicate: action.predicate,
323-        // same rule as for the action's shortcut: in view mode only actions
324-        // which opt in can run
--
393:            predicate: (elements, appState, appProps, app) =>
394-              getSelectedElements(elements, appState).length > 0 &&
395:              (!action.predicate ||
396:                action.predicate(elements, appState, appProps, app)),
397-          }),
398-        ),
--
430:                predicate: (elements, appState, appProps, app) =>
431-                  getSelectedElements(elements, appState).length === 0 &&
432:                  (!action.predicate ||
433:                    action.predicate(elements, appState, appProps, app)),
434-              }
435-            : command,
--
521:          predicate: actionToggleShapeSwitch.predicate,
522-          perform: () => {
523-            actionManager.executeAction(actionToggleShapeSwitch);
--
532:          predicate: (elements, appState) => {
533-            const se
... [3043 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "noSimilar" -B3 -A3 locales/en.json; python3 - <<'EOF'
import re
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))

p="actions/actionSelectSimilar.ts"
sub(p,'import { areColorsEqual, CODES, KEYS } from "@excalidraw/common";','''import {
  areColorsEqual,
  CODES,
  EDITOR_LS_KEYS,
  KEYS,
} from "@excalidraw/common";''')
sub(p,'import { selectAllIcon } from "../components/icons";\n','import { selectAllIcon } from "../components/icons";\nimport { EditorLocalStorage } from "../data/EditorLocalStorage";\n')
s=open(p).read()
a=s.index("const isSimilar = (")
b=s.index("export const actionSelectSimilar")
s=s[:a]+'''export type SimilarityCriteria = {
  kind: boolean;
  strokeColor: boolean;
  backgroundColor: boolean;
  fontFamily: boolean;
};

/** the remembered choice, or all four criteria if there is no usable one */
export const getSimilarityCriteria = (): SimilarityCriteria => {
  const stored = EditorLocalStorage.get<SimilarityCriteria>(
    EDITOR_LS_KEYS.SELECT_SIMILAR,
  );
  const { kind, strokeColor, backgroundColor, fontFamily } = stored ?? {};
  const values = [kind, strokeColor, backgroundColor, fontFamily];

  if (
    values.every((value) => typeof value === "boolean") &&
    values.some(Boolean)
  ) {
    return {
      kind: kind!,
      strokeColor: strokeColor!,
      backgroundColor: backgroundColor!,
      fontFamily: fontFamily!,
    };
  }

  return {
    kind: true,
    strokeColor: true,
    backgroundColor: true,
    fontFamily: true,
  };
};

const isSimilar = (
  element: ExcalidrawElement,
  reference: ExcalidrawElement,
  criteria: SimilarityCriteria,
) => {
  // the ticked criteria which apply to this pair: does the pair agree in each?
  const agreements: boolean[] = [];

  if (criteria.kind) {
    agreements.push(element.type === reference.type);
  }
  if (criteria.strokeColor) {
    agreements.push(
      areColorsEqual(element.strokeColor, reference.strokeColor),
    );
  }
  if (
    criteria.backgroundColor &&
    !isTextElement(element) &&
    !isTextElement(reference)
  ) {
    agreements.push(
      areColorsEqual(element.backgroundColor, reference.backgroundColor),
    );
  }
  if (
    criteria.fontFamily &&
    isTextElement(element) &&
    isTextElement(reference)
  ) {
    agreements.push(element.fontFamily === reference.fontFamily);
  }

  // a pair to which nothing applies is not similar
  return agreements.length > 0 && agreements.every(Boolean);
};

/** opens the dialog asking what counts as similar */
'''+s[b:]

a=s.index("  viewMode: false,\n  predicate:")
b=s.index("    const nonDeletedElements = getNonDeletedElements(elements);\n    const selected")
s=s[:a]+'''  viewMode: false,
  predicate: (elements, appState) => isAvailable(elements, appState),
  perform: (elements, appState) => {
    if (!isAvailable(elements, appState)) {
      return false;
    }

    return {
      appState: { ...appState, openDial
... [5229 more characters]
````
<details><summary>result, 512 chars</summary>

````
626-  "toast": {
627-    "selectSimilar_one": "1 element selected",
628-    "selectSimilar_many": "{{count}} elements selected",
629:    "noSimilarElements": "No similar elements",
630-    "addedToLibrary": "Added to library",
631-    "copyStyles": "Copied styles.",
632-    "copyToClipboard": "Copied to clipboard.",
5:  .Checkbox {
6-    margin: 4px 0.3em;
7-    display: flex;
8-    align-items: center;
9-
10-    cursor: pointer;
11-    user-select: none;
12-
13-    -webkit-tap-highlight-color: transparent;
````
</details>

Source is in place. Now the tests: first updating the action tests to the new action and matching rules.


**10. Bash** 
````
cd /work/excalidraw/packages/excalidraw; python3 - <<'EOF'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
p="actions/actionSelectSimilar.test.tsx"
sub(p,'import { actionSelectSimilar } from "./actionSelectSimilar";','''import {
  actionApplySelectSimilar,
  actionSelectSimilar,
} from "./actionSelectSimilar";

import type { SimilarityCriteria } from "./actionSelectSimilar";''')
sub(p,'const run = () => API.executeAction(actionSelectSimilar);','''const run = (criteria: SimilarityCriteria | null = null) =>
  API.executeAction(actionApplySelectSimilar, criteria);

const only = (...names: (keyof SimilarityCriteria)[]) => ({
  kind: names.includes("kind"),
  strokeColor: names.includes("strokeColor"),
  backgroundColor: names.includes("backgroundColor"),
  fontFamily: names.includes("fontFamily"),
});

const ALL = only("kind", "strokeColor", "backgroundColor", "fontFamily");''')
sub(p,'''  beforeEach(async () => {
    await render(''','''  beforeEach(async () => {
    localStorage.clear();
    await render(''')

# unavailable test
s=open(p).read()
a=s.index('  it("is unavailable without')
head,body=s[:a],s[a:]
body=body.replace('''    const isEnabled = () =>
      h.app.actionManager.isActionEnabled(actionSelectSimilar);
''','''    const isEnabled = () => {
      const [open, apply] = [
        actionSelectSimilar,
        actionApplySelectSimilar,
      ].map((action) => h.app.actionManager.isActionEnabled(action));
      expect(apply).toBe(open);
      return open;
    };
    const runBoth = () => {
      API.executeAction(actionSelectSimilar);
      run();
      expect(h.state.openDialog).toBe(null);
    };
''')
body=body.replace("    run();\n","    runBoth();\n").replace('''    const runBoth = () => {
      API.executeAction(actionSelectSimilar);
      runBoth();''','''    const runBoth = () => {
      API.executeAction(actionSelectSimilar);
      run();''')
body=body.replace('''    expect(h.state.toast).toBe(null);

    select("a");''','''    expect(h.state.toast).toBe(null);

    fireEvent.keyDown(document, {
      key: "a",
      code: "KeyA",
      ctrlKey: true,
      altKey: true,
    });
    expect(selectedIds()).toEqual([]);
    expect(h.state.toast).toBe(null);

    select("a");''',1)
body=body.rstrip()
assert body.endswith("});\n});") or body.endswith("});\n  });\n});") or body.endswith("});")
body=body[:-len("\n});")]+'''

  it("compares only the ticked criteria", () => {
    const stroke = "#ff0000";
    const bg = "#00ff00";
    const shape = (
      type: "ellipse" | "rectangle",
      id: string,
      opts: Partial<Options> = {},
    ) =>
      API.createElement({
        strokeColor: stroke,
        backgroundColor: bg,
        ...opts,
        type,
        id,
      });
    const check = (
      criteria: SimilarityCriteria,
      ref: string,
      expected: string[],
    ) => {
      select(ref);
      run(criteria);
      expect(selectedIds()).toEqual([...expected].sort());

... [17434 more characters]
````
<details><summary>result, 7401 chars</summary>

````
43:export { cleanup as unmountComponent };
44-
45-export const customQueries = {
46-  ...queries,
47-  ...toolQueries,
48-};
49-
[2m                d="M20 20v.01"[22m
[2m              />[22m
[2m            </g>[22m
[2m          </svg>,[22m
[32m-         "keyTest": [Function],[39m
[2m          "label": "labels.selectSimilar",[22m
[2m          "name": "selectSimilar",[22m
[2m          "perform": [Function],[22m
[2m          "predicate": [Function],[22m
[2m          "trackEvent": {[22m

 ❯ checkpoint packages/excalidraw/tests/contextmenu.test.tsx:35:19
     33|     `[${name}] number of renders`,
     34|   );
     35|   expect(h.state).toMatchSnapshot(`[${name}] appState`);
       |                   ^
     36|   expect(h.elements.length).toMatchSnapshot(`[${name}] number of eleme…
     37|   h.elements.forEach((element, i) =>
 ❯ packages/excalidraw/tests/contextmenu.test.tsx:76:5

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[17/17]⎯


  Snapshots  9 failed
             48 obsolete
             ↳ packages/excalidraw/tests/contextmenu.test.tsx
               · contextMenu element > right-clicking on a group should select whole group > [end of test] element 0 1
               · contextMenu element > right-clicking on a group should select whole group > [end of test] element 1 1
               · contextMenu element > right-clicking on a group should select whole group > [end of test] number of elements 1
               · contextMenu element > right-clicking on a group should select whole group > [end of test] redo stack 1
               · contextMenu element > right-clicking on a group should select whole group > [end of test] undo stack 1
               · contextMenu element > selecting 'Add to library' in context menu adds element to library > [end of test] appState 1
               · contextMenu element > selecting 'Add to library' in context menu adds element to library > [end of test] element 0 1
               · contextMenu element > selecting 'Add to library' in context menu adds element to library > [end of test] number of elements 1
               · contextMenu element > selecting 'Add to library' in context menu adds element to library > [end of test] redo stack 1
               · contextMenu element > selecting 'Add to library' in context menu adds element to library > [end of test] undo stack 1
               · contextMenu element > selecting 'Bring to front' in context menu brings element to front > [end of test] appState 1
               · contextMen
... [4901 more characters]
````
</details>

SIM-06 contradicts DEC-SIM-KEYS here. The menu snapshot includes `keyTest`, and `selectSimilar` must no longer have one. Checking the other failures.


**11. Bash** 
````
cd /work/excalidraw; cat >> /work/handoff/worklog.md <<'EOF'
# Work log (U1)

- SIM-06 vs DEC-SIM-KEYS/DEC-SIM-ACTIONS (`pnpm vitest run packages/excalidraw/tests/contextmenu.test.tsx`): SIM-06 asks for no snapshot changes to the menu items, but the snapshots serialize each item's `keyTest`, and `selectSimilar` must lose it. Source: the code (snapshot file). Removed only those `keyTest` lines from the snapshot and reworded SIM-06. Minor.
- SIM-15 rationale vs code (reading `App.onKeyDown`): it says the editor would cancel Enter/Space and delete on Delete, but `onKeyDown` already ignores keys without Ctrl/Cmd inside `aria-modal`; only Ctrl/Cmd shortcuts get through. Source: code. Still stopped propagation as decided, corrected the text. Minor.
EOF
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilar 2>&1 | grep -v "^ *at " | grep -B5 -A30 "FAIL\|✓\|✗\|Test Files" | head -80
````
<details><summary>result, 3464 chars</summary>

````
 RUN  v3.0.6 /work/excalidraw

 ✓ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests) 1252ms
   ✓ selectSimilar entry points > context menu offers select similar 552ms
   ✓ selectSimilar entry points > command palette offers select similar 498ms
stderr | packages/excalidraw/tests/selectSimilarDialog.test.tsx > SelectSimilarDialog > Select still selects when the choice cannot be stored
localStorage.setItem error: full

stderr | packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > reads the remembered choice and falls back to all four
localStorage.getItem error: Expected property name or '}' in JSON at position 1 (line 1 column 2)
localStorage.getItem error: blocked

 ❯ packages/excalidraw/actions/actionSelectSimilar.test.tsx (10 tests | 2 failed) 1688ms
   ✓ actionSelectSimilar > matches by type, colours and font family 450ms
   ✓ actionSelectSimilar > selects whole groups without locked members
   ✓ actionSelectSimilar > extends the selection to similar elements
   ✓ actionSelectSimilar > limits the search to the edited group or common frame
   ✓ actionSelectSimilar > reports the number of selected elements or no match
   ✓ actionSelectSimilar > undo restores the previous selection
   ✓ actionSelectSimilar > is unavailable without a selection, in view mode or while editing points
   × actionSelectSimilar > compares only the ticked criteria 94ms
     → expected [ 'rect' ] to deeply equal [ 'ellipse', 'rect', 'text' ]
   × actionSelectSimilar > selectSimilar opens the dialog and applySelectSimilar selects 92ms
     → expected [ 'a' ] to deeply equal [ 'a', 'b' ]
   ✓ actionSelectSimilar > reads the remembered choice and falls back to all four
 ✓ packages/excalidraw/tests/selectSimilarDialog.test.tsx (8 tests) 3094ms
   ✓ SelectSimilarDialog > shows the heading, the checkboxes and the buttons 478ms
   ✓ SelectSimilarDialog > Select applies and remembers the ticked criteria 738ms
   ✓ SelectSimilarDialog > Cancel and Escape change nothing 949ms

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  packages/excalidraw/actions/actionSelectSimilar.test.tsx > actionSelectSimilar > compares only the ticked criteria
AssertionError: expected [ 'rect' ] to deeply equal [ 'ellipse', 'rect', 'text' ]

[32m- Expected[39m
[31m+ Received[39m

[2m  [[22m
[32m-   "ellipse",[39m
[2m    "rect",[22m
[32m-   "text",[39m
[2m  ][22m

 ❯ check packages/excalidraw/actions/actionSelectSimilar.test.tsx:371:29
    369|       select(ref);
  
... [964 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "executeAction = \|static executeAction" -A12 tests/helpers/api.ts
````
<details><summary>result, 150 chars</summary>

````
584:  static executeAction = (action: Action) => {
585-    act(() => {
586-      h.app.actionManager.executeAction(action);
587-    });
588-  };
589-}
````
</details>

The test helper drops the action's `value`, so I'm extending it to pass it through.


**13. Bash** 
````
cd /work/excalidraw; python3 - <<'EOF'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
sub("packages/excalidraw/tests/helpers/api.ts",'''  static executeAction = (action: Action) => {
    act(() => {
      h.app.actionManager.executeAction(action);''','''  static executeAction = <T extends Action>(
    action: T,
    value?: Parameters<T["perform"]>[2],
  ) => {
    act(() => {
      h.app.actionManager.executeAction(action, "api", value);''')
p="packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap"
L=open(p).read().split("\n")
drop=[]
for i,l in enumerate(L):
    if l.strip()=='"name": "selectSimilar",':
        j=i
        while not L[j].strip().startswith('"keyTest"'):
            j-=1
            assert i-j<80
        assert L[j].strip()=='"keyTest": [Function],'
        drop.append(j)
for j in reversed(drop): del L[j]
print(len(drop))
open(p,'w').write("\n".join(L))
EOF
printf -- '- `API.executeAction` (tests/helpers/api.ts), which POL-SIM-CONV points to, takes no `value`, so tests passing criteria silently used the remembered choice. Source: code. Added an optional value argument. Minor.\n' >> /work/handoff/worklog.md
pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilar packages/excalidraw/tests/contextmenu.test.tsx 2>&1 | grep -v "^ *at " | grep "✓\|×\|Test Files\|Tests \|FAIL\|Error\|Snapshots\|→\|^[-+]" | head -60; git diff --stat
````
<details><summary>result, 1804 chars</summary>

````
5
 ✓ packages/excalidraw/actions/actionSelectSimilar.test.tsx (10 tests) 2044ms
   ✓ actionSelectSimilar > matches by type, colours and font family 582ms
   ✓ actionSelectSimilar > compares only the ticked criteria 371ms
 ✓ packages/excalidraw/tests/contextmenu.test.tsx (14 tests) 2845ms
   ✓ contextMenu element > shows 'Ungroup selection' in context menu for group inside selected elements 332ms
 ✓ packages/excalidraw/tests/selectSimilarDialog.test.tsx (8 tests) 3323ms
   ✓ SelectSimilarDialog > shows the heading, the checkboxes and the buttons 432ms
   ✓ SelectSimilarDialog > Select applies and remembers the ticked criteria 743ms
   ✓ SelectSimilarDialog > Cancel and Escape change nothing 1075ms
   ✓ SelectSimilarDialog > the choice survives a reload 345ms
 ✓ packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx (4 tests) 915ms
   ✓ selectSimilar entry points > context menu offers select similar 387ms
   ✓ selectSimilar entry points > command palette offers select similar 345ms
 Test Files  4 passed (4)
      Tests  36 passed (36)
 packages/common/src/constants.ts                   |   1 +
 .../actions/actionSelectSimilar.test.tsx           | 193 ++++++++++++++++++++-
 packages/excalidraw/actions/actionSelectSimilar.ts | 103 ++++++++++-
 packages/excalidraw/actions/index.ts               |   5 +-
 packages/excalidraw/actions/types.ts               |   1 +
 packages/excalidraw/components/LayerUI.tsx         |   4 +
 packages/excalidraw/locales/en.json                |   7 +
 .../tests/__snapshots__/contextmenu.test.tsx.snap  |   5 -
 packages/excalidraw/tests/helpers/api.ts           |   7 +-
 .../tests/selectSimilarEntryPoints.test.tsx        |  56 +++++-
 packages/excalidraw/types.ts                       |   1 +
 11 files changed, 351 insertions(+), 32 deletions(-)
````
</details>

Targeted tests pass. Next, typecheck, lint and formatting.


**14. Bash** 
````
cd /work/excalidraw; pnpm test:typecheck 2>&1 | tail -15; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/tests packages/common/src 2>&1 | tail -20; git status --short; pnpm exec prettier --check packages/excalidraw packages/common/src 2>&1 | tail
````
<details><summary>result, 4459 chars</summary>

````
          Types of property 'isDeleted' are incompatible.
            Type 'boolean' is not assignable to type 'false'.
packages/excalidraw/tests/selectSimilarDialog.test.tsx(155,30): error TS2322: Type 'ExcalidrawElement' is not assignable to type 'NonDeletedExcalidrawElement'.
  Type 'ExcalidrawRectangleElement' is not assignable to type 'NonDeletedExcalidrawElement'.
    Type 'ExcalidrawRectangleElement' is not assignable to type 'Readonly<{ id: string; x: number; y: number; strokeColor: string; backgroundColor: string; fillStyle: FillStyle; strokeWidth: number; strokeStyle: StrokeStyle; roundness: { ...; } | null; ... 17 more ...; customData?: Record<...> | undefined; }> & { ...; } & { ...; }'.
      Type 'ExcalidrawRectangleElement' is not assignable to type '{ isDeleted: false; }'.
        Types of property 'isDeleted' are incompatible.
          Type 'boolean' is not assignable to type 'false'.
packages/excalidraw/tests/selectSimilarDialog.test.tsx(159,32): error TS2322: Type 'ExcalidrawElement' is not assignable to type 'NonDeletedExcalidrawElement'.
  Type 'ExcalidrawRectangleElement' is not assignable to type 'NonDeletedExcalidrawElement'.
    Type 'ExcalidrawRectangleElement' is not assignable to type 'Readonly<{ id: string; x: number; y: number; strokeColor: string; backgroundColor: string; fillStyle: FillStyle; strokeWidth: number; strokeStyle: StrokeStyle; roundness: { ...; } | null; ... 17 more ...; customData?: Record<...> | undefined; }> & { ...; } & { ...; }'.
      Type 'ExcalidrawRectangleElement' is not assignable to type '{ isDeleted: false; }'.
        Types of property 'isDeleted' are incompatible.
          Type 'boolean' is not assignable to type 'false'.
[ELIFECYCLE] Command failed with exit code 2.

/work/excalidraw/packages/excalidraw/actions/actionSelectSimilar.test.tsx
  290:30  warning  Replace `⏎········actionSelectSimilar,⏎········actionApplySelectSimilar,` with `actionSelectSimilar,·actionApplySelectSimilar].map(`              prettier/prettier
  293:7   warning  Replace `].map((action)·=>·h.app.actionManager.isActionEnabled(action)` with `··(action)·=>·h.app.actionManager.isActionEnabled(action),⏎······`  prettier/prettier

/work/excalidraw/packages/excalidraw/actions/actionSelectSimilar.ts
   86:21  warning  Replace `⏎······areColorsEqual(element.strokeColor,·reference.strokeColor),⏎····` with `areColorsEqual(element.strokeColor,·reference.strokeColor)`  prettier/prettier
  167:39  warning  Replace `⏎··········isSimilar
... [1959 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw; f=packages/excalidraw/tests/selectSimilarDialog.test.tsx; sed -i 's/API.setSelectedElements(h\.elements\.slice());/API.setSelectedElements([...h.app.scene.getNonDeletedElements()]);/; s/API.setSelectedElements(\[h\.elements\[\([0-9]\)\]\]);/API.setSelectedElements([h.app.scene.getNonDeletedElements()[\1]]);/' $f; pnpm exec prettier --write $f packages/excalidraw/actions/actionSelectSimilar*.ts* packages/excalidraw/components/SelectSimilarDialog.* >/dev/null; pnpm test:typecheck 2>&1 | tail -15; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/tests packages/common/src 2>&1 | tail -20; pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx packages/excalidraw/tests/selectSimilar 2>&1 | tail -6
````
<details><summary>result, 1161 chars</summary>

````
$ tsc
packages/excalidraw/actions/actionSelectSimilar.test.tsx(356,25): error TS2345: Argument of type '{ type: "rectangle" | "ellipse"; id: string; x?: number | undefined; y?: number | undefined; height?: number | undefined; width?: number | undefined; angle?: number | undefined; isDeleted?: boolean | undefined; frameId?: (ExcalidrawElement["id"] | null) | undefined; ... 32 more ...; fixedSegments?: FixedSegment[] | ...' is not assignable to parameter of type '{ type?: "rectangle" | "ellipse" | undefined; x?: number | undefined; y?: number | undefined; height?: number | undefined; width?: number | undefined; angle?: number | undefined; id?: string | undefined; ... 34 more ...; fixedSegments?: FixedSegment[] | ... 1 more ... | undefined; }'.
  Types of property 'text' are incompatible.
    Type 'string | undefined' is not assignable to type 'undefined'.
      Type 'string' is not assignable to type 'undefined'.
[ELIFECYCLE] Command failed with exit code 2.

 Test Files  3 passed (3)
      Tests  22 passed (22)
   Start at  16:51:00
   Duration  11.58s (transform 5.16s, setup 1.19s, collect 19.60s, tests 9.01s, environment 860ms, prepare 170ms)
````
</details>

**16. Bash** 
````
cd /work/excalidraw; python3 - <<'EOF'
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
s=open(p).read()
i=s.index('it("compares only the ticked criteria"')
a=s.index('opts: Partial<Options> = {},',i)
s=s[:a]+'opts: { strokeColor?: string; backgroundColor?: string } = {},'+s[a+len('opts: Partial<Options> = {},'):]
open(p,'w').write(s)
EOF
pnpm exec prettier --write packages/excalidraw/actions/actionSelectSimilar.test.tsx >/dev/null; pnpm test:typecheck 2>&1 | tail -8; pnpm exec eslint --max-warnings=0 packages/excalidraw/actions packages/excalidraw/components packages/excalidraw/tests packages/common/src 2>&1 | tail -20 && echo lint-done; pnpm exec prettier --check packages/excalidraw/locales/en.json packages/excalidraw/components packages/excalidraw/actions
````
<details><summary>result, 81 chars</summary>

````
$ tsc
lint-done
Checking formatting...
All matched files use Prettier code style!
````
</details>

**17. Bash** 
````
cd /work/excalidraw; python3 - <<'EOF'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
sub(p,'''    run();
    expect(selectedIds()).toEqual(["a", "b"]);
    Keyboard.undo();
    expect(selectedIds()).toEqual(["a"]);''','''    run();
    expect(selectedIds()).toEqual(["a", "b"]);
    // finding nothing makes no undo entry of its own
    run();
    expect(h.state.toast?.message).toBe("No similar elements");
    Keyboard.undo();
    expect(selectedIds()).toEqual(["a"]);''')
p="packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx"
sub(p,'''    press("a", false);''','''    API.setSelectedElements([ref]);
    fireEvent.keyDown(document, {
      key: "A",
      code: "KeyA",
      ctrlKey: true,
      altKey: true,
      shiftKey: true,
    });
    expect(selectedIds()).toEqual(["ref"]);

    press("a", false);''')
EOF
cat > /tmp/mutate.py <<'EOF'
import subprocess,sys
A="packages/excalidraw/actions/actionSelectSimilar.ts"
D="packages/excalidraw/components/SelectSimilarDialog.tsx"
S="packages/excalidraw/actions/actionSelectAll.ts"
M=[
(A,"element.type === reference.type","true"),
(A,"areColorsEqual(element.strokeColor, reference.strokeColor)","true"),
(A,"    !isTextElement(element) &&\n    !isTextElement(reference)\n","    true\n"),
(A,"    isTextElement(element) &&\n    isTextElement(reference)\n  ) {","    true\n  ) {"),
(A,"agreements.length > 0 && ",""),
(A,"value ?? getSimilarityCriteria()","getSimilarityCriteria()"),
(A,"values.some(Boolean)","true"),
(A,'values.every((value) => typeof value === "boolean") &&',""),
(A,"!appState.viewModeEnabled &&",""),
(A,"!appState.selectedLinearElement?.isEditing &&",""),
(A,"(!editingGroupId || isElementInGroup(element, editingGroupId)) &&",""),
(A,"(!commonFrameId || element.frameId === commonFrameId) &&",""),
(A,"        !element.locked &&\n",""),
(A,"delete selectedElementIds[element.id];",""),
(A,"}).filter((element) => !isBoundToContainer(element));","});"),
(A,"captureUpdate: CaptureUpdateAction.IMMEDIATELY","captureUpdate: CaptureUpdateAction.EVENTUALLY"),
(A,'toast: { message: t("toast.noSimilarElements") },\n        },\n        captureUpdate: CaptureUpdateAction.EVENTUALLY','toast: { message: t("toast.noSimilarElements") },\n          selectedElementIds: {},\n        },\n        captureUpdate: CaptureUpdateAction.IMMEDIATELY'),
(A,"event.code === CODES.A","event.key === KEYS.A"),
(A,"!event.shiftKey &&\n",""),
(S,"!event.altKey && ",""),
(D,"EditorLocalStorage.set(EDITOR_LS_KEYS.SELECT_SIMILAR, criteria);",""),
(D,"flushSync(() => setAppState({ openDialog: null }))","setAppState({ openDialog: null })"),
(D,"actionApplySelectSimilar, \"ui\", criteria);\n    container?.focus();","actionApplySelectSimilar, \"ui\", criteria);"),
(D,"close();\n    container?.focus();\n  };\n\n  const onSelect","close();\n  };\n\n  const onSelect"),
(D,"disabled={!CRITERIA.some((name) => criteria[name])}"
... [716 more characters]
````
<details><summary>result, 1535 chars</summary>

````
caught 'element.type === reference.type'
caught 'areColorsEqual(element.strokeColor, reference.strokeColor)'
caught '    !isTextElement(element) &&\n    !isTextElement(reference)'
caught '    isTextElement(element) &&\n    isTextElement(reference)\n '
caught 'agreements.length > 0 && '
caught 'value ?? getSimilarityCriteria()'
caught 'values.some(Boolean)'
caught 'values.every((value) => typeof value === "boolean") &&'
caught '!appState.viewModeEnabled &&'
caught '!appState.selectedLinearElement?.isEditing &&'
caught '(!editingGroupId || isElementInGroup(element, editingGroupId'
caught '(!commonFrameId || element.frameId === commonFrameId) &&'
SURVIVED '        !element.locked &&\n'
caught 'delete selectedElementIds[element.id];'
caught '}).filter((element) => !isBoundToContainer(element));'
caught 'captureUpdate: CaptureUpdateAction.IMMEDIATELY'
caught 'toast: { message: t("toast.noSimilarElements") },\n        },'
caught 'event.code === CODES.A'
caught '!event.shiftKey &&\n'
caught '!event.altKey && '
caught 'EditorLocalStorage.set(EDITOR_LS_KEYS.SELECT_SIMILAR, criter'
caught 'flushSync(() => setAppState({ openDialog: null }))'
caught 'actionApplySelectSimilar, "ui", criteria);\n    container?.fo'
caught 'close();\n    container?.focus();\n  };\n\n  const onSelect'
caught 'disabled={!CRITERIA.some((name) => criteria[name])}'
caught 'onKeyDown={(event) => event.stopPropagation()}'
caught 'useState(getSimilarityCriteria)'
caught 'onCloseRequest={onCancel}'
 11 files changed, 359 insertions(+), 32 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/excalidraw; python3 - <<'EOF'
def sub(p,a,b,c=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,c))
p="packages/excalidraw/actions/actionSelectSimilar.test.tsx"
sub(p,'''  it("extends the selection to similar elements", () => {''','''  it("never picks locked elements, labels or frames", () => {
    API.setElements([
      rect("ref"),
      // none of these may bring its group along
      rect("locked", { groupIds: ["g1"], locked: true }),
      rect("lockedMember", { groupIds: ["g1"], strokeColor: "#0000ff" }),
      text("label", {
        groupIds: ["g2"],
        containerId: "container",
        strokeColor: "#ff0000",
      }),
      rect("container", {
        groupIds: ["g2"],
        strokeColor: "#0000ff",
        boundElements: [{ type: "text", id: "label" }],
      }),
      API.createElement({
        type: "frame",
        id: "frame",
        strokeColor: "#ff0000",
      }),
    ]);
    select("ref");
    run(only("strokeColor"));
    expect(selectedIds()).toEqual(["ref"]);

    // a selected frame is no reference
    select("frame");
    run(only("strokeColor"));
    expect(selectedIds()).toEqual(["frame"]);
  });

  it("extends the selection to similar elements", () => {''')
p="/tmp/mutate.py"
s=open(p).read()
a=s.index("M=[\n"); b=s.index("]\nfor f,a,b in M")
s=s[:a]+'''M=[
(A,"        !element.locked &&\\n",""),
(A,"        !isFrameLikeElement(element) &&\\n",""),
(A,"        !isBoundToContainer(element) &&\\n        (!editing","        (!editing"),
(A,"(element) => !isFrameLikeElement(element),","(element) => true,"),
'''+s[b:]
open(p,'w').write(s)
EOF
timeout 590 python3 /tmp/mutate.py
````
<details><summary>result, 210 chars</summary>

````
caught '        !element.locked &&\n'
caught '        !isFrameLikeElement(element) &&\n'
SURVIVED '        !isBoundToContainer(element) &&\n        (!editing'
caught '(element) => !isFrameLikeElement(element),'
````
</details>

**19. Bash** 
````
cd /work/excalidraw; python3 - <<'EOF'
import json,glob
def load(i):
    p=glob.glob(f"specgraph/nodes/*/{i}.json")[0]; return p,json.load(open(p))
def save(p,d): open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def rep(lst,start,new):
    k=[i for i,c in enumerate(lst) if c.startswith(start)]; assert len(k)==1,start; lst[k[0]]=new

p,d=load("SIM-06")
rep(d["constraints"],"tests/contextmenu.test.tsx must","tests/contextmenu.test.tsx must keep passing with the same menu items in the same order. Its snapshots serialize each action, so they change only by the `keyTest` line that `selectSimilar` no longer has (DEC-SIM-KEYS).")
save(p,d)
p,d=load("SIM-15")
rep(d["constraints"],"DECISION: needed","DECISION: needed because keydown bubbles from the dialog's portal to the editor's handler, which ignores keys without Ctrl/Cmd inside a modal but still runs Ctrl/Cmd shortcuts such as select all. Stop propagation of every keydown from anywhere in the dialog, its content area included (inside SelectSimilarDialog, leaving `Dialog`/`Modal` behaviour for other dialogs unchanged); Modal's Escape handling and Dialog's Tab handling must keep working.")
d["verification"][0]["asserts"].insert(-1,"the same keys pressed with focus on the dialog's content area (no control) leave elements and selection unchanged")
save(p,d)
p,d=load("SIM-03")
d["verification"][0]["command"]="pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx"
d["verification"].append({"command":"pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx","asserts":["in 'undo restores the previous selection', a run that finds nothing makes no undo entry: one undo afterwards restores the selection from before the run that changed it"]})
save(p,d)
p,d=load("SIM-11")
d["verification"][0]["asserts"]+=["the selection at the time of pressing \"Select\" is used","when the selected element was deleted while the dialog was open, \"Select\" closes it, stores the choice and shows no toast"]
save(p,d)
p,d=load("SIM-12")
d["verification"][0]["asserts"].append("a click on the backdrop behaves like \"Cancel\"")
save(p,d)
p,d=load("DATA-SIM-CHOICE")
d["verification"][0]["asserts"].append("storage that cannot be read behaves as all four ticked")
d["verification"].append({"command":"pnpm vitest run packages/excalidraw/tests/selectSimilarDialog.test.tsx","asserts":["a test 'Select still selects when the choice cannot be stored' exists and passes"]})
save(p,d)
p,d=load("DEC-SIM-KEYS")
d["verification"]=[{"command":"pnpm vitest run packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx","asserts":["Ctrl+Alt+A selects similar by physical key (also with key \"å\"), Ctrl+Alt+Shift+A does nothing, and Ctrl+A still selects all"]}]
save(p,d)
p,d=load("DOM-SIM-MATCH")
d["verification"].append({"command":"pnpm vitest run packages/excalidraw/actions/actionSelectSimilar.test.tsx","asserts":["a test 'never picks locked elements, labels or frames' exists and passes: a matching lock
... [331 more characters]
````
<details><summary>result, 1366 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
== SIM-03
dependents	SIM-11	1	Select uses the ticked criteria and closes the dialog
dependents	SIM-14	2	The choice survives a reload
== SIM-06
== SIM-11
dependents	SIM-14	1	The choice survives a reload
== SIM-12
== SIM-15
== DATA-SIM-CHOICE
constrained	SIM-08	0	Ctrl/Cmd+Alt+A selects similar without the dialog
constrained	SIM-10	0	The dialog shows the four criteria
constrained	SIM-11	0	Select uses the ticked criteria and closes the dialog
constrained	SIM-12	0	Cancel and Escape change nothing
constrained	SIM-14	0	The choice survives a reload
== DEC-SIM-KEYS
constrained	SIM-08	0	Ctrl/Cmd+Alt+A selects similar without the dialog
== DOM-SIM-MATCH
constrained	SIM-01	0	Extend the selection to similar elements
implementers	SIM-01	1	Extend the selection to similar elements
 specgraph/nodes/behaviors/SIM-03.json            | 6 ++++++
 specgraph/nodes/behaviors/SIM-06.json            | 2 +-
 specgraph/nodes/behaviors/SIM-11.json            | 4 +++-
 specgraph/nodes/behaviors/SIM-12.json            | 3 ++-
 specgraph/nodes/behaviors/SIM-15.json            | 3 ++-
 specgraph/nodes/data_models/DATA-SIM-CHOICE.json | 9 ++++++++-
 specgraph/nodes/decisions/DEC-SIM-KEYS.json      | 7 ++++++-
 specgraph/nodes/domains/DOM-SIM-MATCH.json       | 6 ++++++
 8 files changed, 34 insertions(+), 6 deletions(-)
````
</details>

The graph checks clean, and the affected nodes still hold, since these edits only add test coverage or correct wording. Next, a look at the dialog in a real browser.


**20. Bash** 
````
cd /work/excalidraw; (cd excalidraw-app && timeout 200 pnpm exec vite --port 3999 >/tmp/vite.log 2>&1 &); mkdir -p /tmp/shot; cat > /tmp/shot/s.js <<'EOF'
const { chromium } = require(require("child_process").execSync("npm root -g").toString().trim() + "/playwright");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 700 } });
  for (let i = 0; i < 60; i++) { try { await p.goto("http://localhost:3999"); break; } catch { await p.waitForTimeout(1000); } }
  await p.waitForSelector("canvas.interactive", { timeout: 90000 });
  await p.waitForTimeout(2000);
  const draw = async (x) => { await p.keyboard.press("r"); await p.mouse.move(x, 300); await p.mouse.down(); await p.mouse.move(x + 80, 380); await p.mouse.up(); };
  await draw(200); await draw(400);
  await p.keyboard.press("Escape");
  await p.mouse.click(400, 340);
  await p.mouse.click(400, 340, { button: "right" });
  await p.click('[data-testid="selectSimilar"]');
  await p.waitForSelector(".SelectSimilarDialog");
  await p.waitForTimeout(800);
  await p.screenshot({ path: "/tmp/shot/dialog.png" });
  await p.click('.SelectSimilarDialog [aria-label="Select"]');
  await p.waitForTimeout(500);
  await p.screenshot({ path: "/tmp/shot/after.png" });
  await b.close();
})();
EOF
timeout 180 node /tmp/shot/s.js
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**21. Read** 
````
{
 "file_path": "/tmp/shot/dialog.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

**22. Read** 
````
{
 "file_path": "/tmp/shot/after.png"
}
````
<details><summary>result, 7 chars</summary>

````
[image]
````
</details>

It works end to end. Now the full suite, once.


**23. Bash** 
````
cd /work/excalidraw; pkill -f "vite --port 3999"; git status --short; pnpm vitest run 2>&1 | grep -v "^ *at " | grep "×\|Test Files\|Tests  \|Snapshots\|FAIL\|obsolete" | head -40; git status --short
````
<details><summary>result, 2179 chars</summary>

````
 M packages/common/src/constants.ts
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/helpers/api.ts
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
 M specgraph/nodes/behaviors/SIM-03.json
 M specgraph/nodes/behaviors/SIM-06.json
 M specgraph/nodes/behaviors/SIM-11.json
 M specgraph/nodes/behaviors/SIM-12.json
 M specgraph/nodes/behaviors/SIM-15.json
 M specgraph/nodes/data_models/DATA-SIM-CHOICE.json
 M specgraph/nodes/decisions/DEC-SIM-KEYS.json
 M specgraph/nodes/domains/DOM-SIM-MATCH.json
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
?? packages/excalidraw/tests/selectSimilarDialog.test.tsx
 Test Files  189 passed (189)
      Tests  3348 passed | 47 skipped | 1 todo (3396)
 M packages/common/src/constants.ts
 M packages/excalidraw/actions/actionSelectSimilar.test.tsx
 M packages/excalidraw/actions/actionSelectSimilar.ts
 M packages/excalidraw/actions/index.ts
 M packages/excalidraw/actions/types.ts
 M packages/excalidraw/components/LayerUI.tsx
 M packages/excalidraw/locales/en.json
 M packages/excalidraw/tests/__snapshots__/contextmenu.test.tsx.snap
 M packages/excalidraw/tests/helpers/api.ts
 M packages/excalidraw/tests/selectSimilarEntryPoints.test.tsx
 M packages/excalidraw/types.ts
 M specgraph/nodes/behaviors/SIM-03.json
 M specgraph/nodes/behaviors/SIM-06.json
 M specgraph/nodes/behaviors/SIM-11.json
 M specgraph/nodes/behaviors/SIM-12.json
 M specgraph/nodes/behaviors/SIM-15.json
 M specgraph/nodes/data_models/DATA-SIM-CHOICE.json
 M specgraph/nodes/decisions/DEC-SIM-KEYS.json
 M specgraph/nodes/domains/DOM-SIM-MATCH.json
?? packages/excalidraw/components/SelectSimilarDialog.scss
?? packages/excalidraw/components/SelectSimilarDialog.tsx
?? packages/excalidraw/tests/selectSimilarDialog.test.tsx
````
</details>

**24. Bash** 
````
cd /work/excalidraw; git add -A && git commit -q -F - <<'EOF'
feat: let the user choose what counts in "Select similar"

"Select similar" now opens a dialog with the criteria kind, stroke color,
background color and font family, remembered in localStorage.
Ctrl/Cmd+Alt+A runs the new applySelectSimilar action with the remembered
choice.

API.executeAction in the test helpers now passes an optional value.

Open decisions:
- context menu snapshot drops selectSimilar's `keyTest` lines, against "no snapshot changes to the menu items" (alternative: keep a keyTest that never matches) (SIM-06)
EOF
ursus check --strict; ursus sync --code packages excalidraw-app 2>&1 | tail -5; git status --short
````
<details><summary>result, 107 chars</summary>

````
ok: 0 error(s), 0 warning(s)
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
````
</details>

**25. Bash** 
````
cd /work/excalidraw; ursus sync --code packages excalidraw-app 2>&1 | head -20; grep -n -A20 "^## .*sync" /opt/ursus/docs/cli.md | head -40
````
<details><summary>result, 458 chars</summary>

````
error: git rev-list --no-merges --reverse excalidraw-app: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
````
</details>

**26. Bash** 
````
cd /work/excalidraw; ursus sync --code packages --code excalidraw-app 2>&1 | tail; ursus sync --help
````
<details><summary>result, 750 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help
````
</details>

**27. Bash** 
````
printf -- '- `ursus sync --code packages excalidraw-app`: the skill writes `--code PATH...`, but the second path is read as a git range and fails with git usage output. Source: `ursus sync --help` (repeat `--code`). Minor.\n' >> /work/handoff/worklog.md; git -C /work/excalidraw log --oneline | head -1
````
<details><summary>result, 65 chars</summary>

````
bdf22ad feat: let the user choose what counts in "Select similar"
````
</details>

"Select similar" now opens a dialog where you tick Kind, Stroke color, Background color and Font family, and the choice is remembered. Ctrl/Cmd+Alt+A selects with the remembered choice without opening the dialog. It's all in one commit, `bdf22ad`.

**What I built**
- The existing action is split into `selectSimilar`, which opens the dialog, and the new `applySelectSimilar`, which does the selecting with the new matching rules.
- A new `SelectSimilarDialog` component, its styles, the new strings in `en.json`, and the storage key.
- Tests for the action, the dialog and the entry points. I also extended the test helper `API.executeAction`, which was silently dropping the criteria passed to it.

**Checks**
- **Tests:** the full `pnpm vitest run` passed (189 files; 3348 passed, 47 skipped, 1 todo).
- **Types and lint:** `pnpm test:typecheck` is clean, and `eslint --max-warnings=0` is clean on the action, component, test and `common` source folders.
- **Spec:** `ursus check --strict` reports 0 errors and 0 warnings, and `ursus sync` is ok.
- **Breaking the code on purpose:** I broke the main rules one line at a time to see whether tests caught it. One break exposed a missing test for locked elements inside groups, which I added. The one break still uncaught removes a filter for bound labels that the selection helper already applies, so behaviour doesn't change.
- **Browser:** I opened the dialog from the context menu and pressed "Select"; two rectangles were selected and the toast said so. The dialog opens with focus on the second checkbox, "Stroke color", which is the shared `Dialog` component's default.

**Spec changes**
- **SIM-06 (the one decision for you):** it asked for no snapshot changes to the menu items, but `selectSimilar` also had to lose its shortcut, and the snapshot records that. I removed only those five `keyTest` lines and reworded the node.
- **SIM-15:** its reason was partly out of date, because the editor already ignores plain keys inside dialogs; only Ctrl/Cmd shortcuts got through. I still stopped all key presses as it asks, and corrected the text.
- **Test coverage:** I added assertions to SIM-03, SIM-11, SIM-12, SIM-15, DATA-SIM-CHOICE, DEC-SIM-KEYS and DOM-SIM-MATCH.

**Not followed:** only the "no snapshot changes" line in SIM-06, as described above.

The work log is in `/work/handoff/worklog.md`.
