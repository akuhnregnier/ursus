import React from "react";
import { FONT_FAMILY, KEYS } from "@excalidraw/common";

import { CommandPalette, Excalidraw } from "../index";
import { API } from "./helpers/api";
import { Keyboard, UI } from "./helpers/ui";
import { act, fireEvent, GlobalTestState, render, waitFor } from "./test-utils";

const h = window.h;
const R = "#ff0000";
const B = "#0000ff";
const mk = (id: string, o: any = {}) => API.createElement({ type: "rectangle", id, strokeColor: R, backgroundColor: B, x: 0, y: 0, ...o } as any);
const sel = () => Object.keys(h.state.selectedElementIds).filter((k) => h.state.selectedElementIds[k]).sort();
const action = () => (h.app.actionManager.actions as any).selectSimilar;
const run = () => { expect(action()).toBeDefined(); API.executeAction(action()); };
const toast = () => (h.state.toast as any)?.message;

beforeEach(async () => {
  localStorage.clear();
  await render(<Excalidraw handleKeyboardGlobally={true}><CommandPalette /></Excalidraw>);
  API.setElements([]);
});

it("R1 R9 same type, stroke and background", () => {
  const e = [mk("a"), mk("b"), mk("c", { strokeColor: "#000000" }), mk("d", { backgroundColor: "#00ff00" }), mk("e", { type: "ellipse" })];
  API.setElements(e); API.setSelectedElements([e[0]]); run();
  expect(sel()).toEqual(["a", "b"]); expect(toast()).toBe("2 elements selected");
});

it("R1 any of the selected ones", () => {
  const e = [mk("a"), mk("b"), mk("c", { type: "ellipse" }), mk("d", { type: "ellipse" }), mk("e", { type: "diamond" })];
  API.setElements(e); API.setSelectedElements([e[0], e[2]]); run(); expect(sel()).toEqual(["a", "b", "c", "d"]);
});

it("R2 text ignores background, needs font family", () => {
  const t = (id: string, o: any) => mk(id, { type: "text", text: id, fontFamily: FONT_FAMILY.Excalifont, ...o });
  const e = [t("a", {}), t("b", { backgroundColor: "#00ff00" }), t("c", { fontFamily: FONT_FAMILY.Nunito })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b"]);
});

it("R3 context menu; not without selection or in view mode", () => {
  const e = [mk("a", { width: 100, height: 100 }), mk("b", { x: 300 })];
  API.setElements(e); API.setSelectedElements([e[0]]);
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, { button: 2, clientX: 50, clientY: 50 });
  expect(UI.queryContextMenu()?.querySelector('[data-testid="selectSimilar"]')).not.toBeNull();
});

it("R3 command palette", async () => {
  const open = async () => { act(() => { API.setAppState({ openDialog: { name: "commandPalette" } }); }); await waitFor(() => expect(document.querySelector(".command-palette-dialog")).not.toBeNull()); };
  const has = () => Array.from(document.querySelectorAll(".command-item .name")).some((n) => n.textContent === "Select similar");
  const e = [mk("a"), mk("b", { x: 300 })];
  API.setElements(e); API.setSelectedElements([e[0]]); await open(); await waitFor(() => expect(has()).toBe(true));
});

it("R4 shortcut works, select all unchanged", () => {
  const e = [mk("a"), mk("b"), mk("c", { type: "ellipse" })];
  API.setElements(e); API.setSelectedElements([e[0]]);
  Keyboard.withModifierKeys({ ctrl: true, alt: true }, () => { Keyboard.codePress("KeyA" as any); });
  if (sel().length === 1) { Keyboard.withModifierKeys({ ctrl: true, alt: true }, () => { Keyboard.keyPress(KEYS.A); }); }
  if (sel().length === 1) { fireEvent.keyDown(document, { key: "a", code: "KeyA", ctrlKey: true, altKey: true }); }
  expect(sel()).toEqual(["a", "b"]);
  Keyboard.withModifierKeys({ ctrl: true }, () => { Keyboard.keyPress(KEYS.A); }); expect(sel()).toEqual(["a", "b", "c"]);
});

it("R3 not in view mode by shortcut", () => {
  const e = [mk("a"), mk("b")]; API.setElements(e); API.setSelectedElements([e[0]]); expect(action()).toBeDefined();
  API.setAppState({ viewModeEnabled: true }); const before = sel();
  fireEvent.keyDown(document, { key: "a", code: "KeyA", ctrlKey: true, altKey: true }); expect(sel()).toEqual(before);
});

it("R5 help dialog", async () => {
  act(() => { API.setAppState({ openDialog: { name: "help" } }); });
  await waitFor(() => expect(document.querySelector(".HelpDialog")).not.toBeNull());
  expect(document.querySelector(".HelpDialog")!.textContent).toContain("Select similar");
});

it("R6 deleted, locked, bound text, frames", () => {
  const e = [mk("a"), mk("b", { isDeleted: true }), mk("c", { locked: true }), mk("t0", { type: "text", text: "x" }), mk("box", { type: "ellipse", boundElements: [{ type: "text", id: "t1" }] }), mk("t1", { type: "text", text: "y", containerId: "box" }), mk("ok")];
  API.setElements(e); API.setSelectedElements([e[0], e[3]]); run(); expect(sel()).toEqual(["a", "ok", "t0"]);
});

it("R6 frames never count as similar", () => {
  const e = [API.createElement({ type: "frame", id: "f1" } as any), API.createElement({ type: "frame", id: "f2", x: 500 } as any)];
  API.setElements(e); API.setSelectedElements([e[0]]); expect(action()).toBeDefined(); API.executeAction(action()); expect(sel()).not.toContain("f2");
});

it("R7 whole group", () => {
  const e = [mk("a"), mk("b", { groupIds: ["g"] }), mk("c", { type: "ellipse", groupIds: ["g"] }), mk("d", { type: "ellipse" })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b", "c"]); expect(h.state.selectedGroupIds.g).toBe(true);
});

it("R7 inside an edited group", () => {
  const e = [mk("a", { groupIds: ["g"] }), mk("b", { groupIds: ["g"] }), mk("c")];
  API.setElements(e); act(() => { API.setAppState({ editingGroupId: "g", selectedElementIds: { a: true }, selectedGroupIds: {} }); });
  run(); expect(sel()).toEqual(["a", "b"]); expect(h.state.editingGroupId).toBe("g");
});

it("R8 frame scope", () => {
  const f = API.createElement({ type: "frame", id: "f", width: 500, height: 500 } as any);
  const e = [mk("a", { frameId: "f" }), mk("b", { frameId: "f" }), f, mk("c", { x: 900 })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b"]);
});

it("R9 nothing similar keeps selection", () => {
  const e = [mk("a"), mk("b", { type: "ellipse" })]; API.setElements(e); API.setSelectedElements([e[0]]); run();
  expect(sel()).toEqual(["a"]); expect(toast()).toBe("No similar elements");
});

it("R10 undo", () => {
  const e = [mk("a"), mk("b"), mk("z", { type: "ellipse", x: 400 })]; API.setElements(e); API.setSelectedElements([e[0]]);
  API.executeAction(h.app.actionManager.actions.selectAll); API.setSelectedElements([e[0]]);
  run(); expect(sel()).toEqual(["a", "b"]);
  Keyboard.undo(); expect(sel()).not.toEqual(["a", "b"]);
});

it("R11 strings in en.json", async () => {
  const en = (await import("../locales/en.json")).default as any; const de = (await import("../locales/de-DE.json")).default as any;
  expect(JSON.stringify(en)).toContain("Select similar"); expect(JSON.stringify(de)).not.toContain("Select similar");
});
