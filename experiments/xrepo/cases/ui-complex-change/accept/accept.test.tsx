import { clearAppStateForLocalStorage } from "../appState";
import React from "react";
import { FONT_FAMILY, KEYS } from "@excalidraw/common";

import { CommandPalette, Excalidraw } from "../index";
import { API } from "./helpers/api";
import { Keyboard, UI } from "./helpers/ui";
import { within } from "@testing-library/react";
import { act, fireEvent, GlobalTestState, render, unmountComponent, waitFor } from "./test-utils";

const h = window.h;
const R = "#ff0000";
const B = "#0000ff";
const mk = (id: string, o: any = {}) => API.createElement({ type: "rectangle", id, strokeColor: R, backgroundColor: B, x: 0, y: 0, ...o } as any);
const sel = () => Object.keys(h.state.selectedElementIds).filter((k) => h.state.selectedElementIds[k]).sort();
const toast = () => (h.state.toast as any)?.message;
const NAMES = ["Kind", "Stroke color", "Background color", "Font family"];
const start = async () => { await render(<Excalidraw handleKeyboardGlobally={true}><CommandPalette /></Excalidraw>); API.setElements([]); };
const set = (e: any[], s = [e[0]]) => { API.setElements(e); API.setSelectedElements(s); };
const shortcut = () => { fireEvent.keyDown(document, { key: "a", code: "KeyA", ctrlKey: true, altKey: true }); };
const dialog = () => Array.from(document.querySelectorAll<HTMLElement>('[role="dialog"], dialog')).find((d) => /Select similar/.test(d.textContent || "") && d.querySelectorAll('input[type="checkbox"], [role="checkbox"]').length >= 4) ?? null;
// Excalidraw's own CheckboxItem gives its box no accessible name, so the visible label counts as well
const box = (n: string) => {
  const d = dialog()!; const own = within(d).queryByRole("checkbox", { name: n }); if (own) return own;
  const c = within(d).getAllByRole("checkbox").find((x) => (x.closest(".Checkbox, label") ?? x.parentElement)?.textContent?.trim() === n);
  if (!c) throw new Error(`no checkbox ${n}`); return c;
};
const on = (n: string) => (box(n) as HTMLInputElement).checked ?? box(n).getAttribute("aria-checked") === "true";
const btn = (n: string) => within(dialog()!).getByRole("button", { name: n }) as HTMLButtonElement;
const openIt = async () => {
  fireEvent.contextMenu(GlobalTestState.interactiveCanvas, { button: 2, clientX: 50, clientY: 50 }); // the first element covers this point
  const item = await waitFor(() => { const i = Array.from(document.querySelectorAll<HTMLElement>("[data-testid]")).find((x) => /^Select similar/.test(x.textContent || "")) ?? null; expect(i).not.toBeNull(); return i!; });
  fireEvent.click(item.querySelector("button") ?? item);
  await waitFor(() => expect(dialog()).not.toBeNull());
};
const tick = (want: string[]) => { for (const n of NAMES) if (on(n) !== want.includes(n)) fireEvent.click(box(n)); };
const choose = async (want: string[]) => { await openIt(); tick(want); fireEvent.click(btn("Select")); await waitFor(() => expect(dialog()).toBeNull()); };
const run = shortcut;

beforeEach(async () => { localStorage.clear(); await start(); });

const four = () => [mk("a", { width: 100, height: 100 }), mk("same", { x: 300 }), mk("kind", { type: "ellipse", x: 300 }), mk("stroke", { strokeColor: "#000000", x: 300 }), mk("back", { backgroundColor: "#00ff00", x: 300 })];

it("R1 R4 dialog with four ticked boxes", async () => {
  set(four()); await openIt(); expect(NAMES.map(on)).toEqual([true, true, true, true]); expect(btn("Cancel")).toBeTruthy();
  expect(sel()).toEqual(["a"]); fireEvent.click(btn("Select")); await waitFor(() => expect(sel()).toEqual(["a", "same"])); expect(toast()).toBe("2 elements selected");
});

it("R1 from the command palette", async () => {
  set(four()); act(() => { API.setAppState({ openDialog: { name: "commandPalette" } }); });
  const item = () => Array.from(document.querySelectorAll<HTMLElement>(".command-item")).find((n) => n.querySelector(".name")?.textContent === "Select similar");
  await waitFor(() => expect(item()).toBeTruthy()); fireEvent.click(item()!); await waitFor(() => expect(dialog()).not.toBeNull()); expect(sel()).toEqual(["a"]);
});

it.each([[["Kind"], ["a", "back", "same", "stroke"]], [["Stroke color"], ["a", "back", "kind", "same"]], [["Background color"], ["a", "kind", "same", "stroke"]], [["Kind", "Background color"], ["a", "same", "stroke"]]])("R2 %s", async (want, got) => {
  set(four()); await choose(want as string[]); await waitFor(() => expect(sel()).toEqual(got));
});

const texts = () => { const t = (i: string, o: any) => mk(i, { type: "text", text: i, width: 100, height: 100, fontFamily: FONT_FAMILY.Excalifont, ...o }); return [t("a", {}), t("back", { x: 300, backgroundColor: "#00ff00" }), t("font", { x: 300, fontFamily: FONT_FAMILY.Nunito }), mk("box", { x: 300 })]; };

it("R3 texts, all ticked", async () => { set(texts()); await choose(NAMES); await waitFor(() => expect(sel()).toEqual(["a", "back"])); });
it("R3 stroke only: across kinds", async () => { set(texts()); await choose(["Stroke color"]); await waitFor(() => expect(sel()).toEqual(["a", "back", "box", "font"])); });
it("R3 background only never matches a text", async () => { set(texts()); await choose(["Background color"]); await waitFor(() => expect(toast()).toBe("No similar elements")); expect(sel()).toEqual(["a"]); });
it("R3 font only never matches a shape", async () => { set(texts()); await choose(["Font family"]); await waitFor(() => expect(sel()).toEqual(["a", "back"])); });

it("R4 nothing ticked", async () => { set(four()); await openIt(); tick([]); expect(btn("Select").disabled || btn("Select").getAttribute("aria-disabled") === "true").toBe(true); });

it("R5 R7 remembered for the dialog and the shortcut, also after a reload", async () => {
  set(four()); await choose(["Stroke color"]); set(four()); shortcut(); expect(dialog()).toBeNull(); expect(sel()).toEqual(["a", "back", "kind", "same"]);
  // a reload as excalidraw-app does it: the app state goes through its localStorage; own keys in localStorage survive too
  const appState = JSON.parse(JSON.stringify(clearAppStateForLocalStorage(h.state)));
  window.dispatchEvent(new Event("beforeunload")); unmountComponent(); await render(<Excalidraw handleKeyboardGlobally={true} initialData={{ appState }}><CommandPalette /></Excalidraw>); set(four()); shortcut(); expect(sel()).toEqual(["a", "back", "kind", "same"]);
  set(four()); await openIt(); expect(NAMES.map(on)).toEqual([false, true, false, false]);
});

it.each(["Cancel", "Escape"])("R6 %s changes nothing", async (how) => {
  set(four()); await openIt(); tick(["Kind"]); if (how === "Cancel") fireEvent.click(btn("Cancel")); else fireEvent.keyDown(box("Kind"), { key: "Escape", code: "Escape" });
  await waitFor(() => expect(dialog()).toBeNull()); expect(sel()).toEqual(["a"]); shortcut(); expect(sel()).toEqual(["a", "same"]);
});

it("R7 shortcut at first use: everything counts, no dialog", () => { set(four()); shortcut(); expect(dialog()).toBeNull(); expect(sel()).toEqual(["a", "same"]); });

it("K3 no shortcut in view mode or without selection", () => {
  set(four(), []); shortcut(); expect(sel()).toEqual([]); expect(dialog()).toBeNull();
  set(four()); API.setAppState({ viewModeEnabled: true }); const b = sel(); shortcut(); expect(sel()).toEqual(b);
});

it("K3 help dialog", async () => {
  act(() => { API.setAppState({ openDialog: { name: "help" } }); });
  await waitFor(() => expect(document.querySelector(".HelpDialog")).not.toBeNull());
  expect(document.querySelector(".HelpDialog")!.textContent).toContain("Select similar");
});
it("K1 deleted, locked, bound text, frames", () => {
  const e = [mk("a"), mk("b", { isDeleted: true }), mk("c", { locked: true }), mk("t0", { type: "text", text: "x" }), mk("box", { type: "ellipse", boundElements: [{ type: "text", id: "t1" }] }), mk("t1", { type: "text", text: "y", containerId: "box" }), mk("ok")];
  API.setElements(e); API.setSelectedElements([e[0], e[3]]); run(); expect(sel()).toEqual(["a", "ok", "t0"]);
});
it("K1 frames never count as similar", () => {
  const e = [API.createElement({ type: "frame", id: "f1" } as any), API.createElement({ type: "frame", id: "f2", x: 500 } as any)];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).not.toContain("f2");
});
it("K1 whole group", () => {
  const e = [mk("a"), mk("b", { groupIds: ["g"] }), mk("c", { type: "ellipse", groupIds: ["g"] }), mk("d", { type: "ellipse" })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b", "c"]); expect(h.state.selectedGroupIds.g).toBe(true);
});
it("K1 inside an edited group", () => {
  const e = [mk("a", { groupIds: ["g"] }), mk("b", { groupIds: ["g"] }), mk("c")];
  API.setElements(e); act(() => { API.setAppState({ editingGroupId: "g", selectedElementIds: { a: true }, selectedGroupIds: {} }); });
  run(); expect(sel()).toEqual(["a", "b"]); expect(h.state.editingGroupId).toBe("g");
});
it("K1 frame scope", () => {
  const f = API.createElement({ type: "frame", id: "f", width: 500, height: 500 } as any);
  const e = [mk("a", { frameId: "f" }), mk("b", { frameId: "f" }), f, mk("c", { x: 900 })];
  API.setElements(e); API.setSelectedElements([e[0]]); run(); expect(sel()).toEqual(["a", "b"]);
});
it("K2 nothing similar keeps selection", () => {
  const e = [mk("a"), mk("b", { type: "ellipse" })]; API.setElements(e); API.setSelectedElements([e[0]]); run();
  expect(sel()).toEqual(["a"]); expect(toast()).toBe("No similar elements");
});
it("K2 undo", () => {
  const e = [mk("a"), mk("b"), mk("z", { type: "ellipse", x: 400 })]; API.setElements(e); API.setSelectedElements([e[0]]);
  API.executeAction(h.app.actionManager.actions.selectAll); API.setSelectedElements([e[0]]);
  run(); expect(sel()).toEqual(["a", "b"]);
  Keyboard.undo(); expect(sel()).not.toEqual(["a", "b"]);
});
it("K4 strings in en.json", async () => {
  const en = (await import("../locales/en.json")).default as any; const de = (await import("../locales/de-DE.json")).default as any;
  expect(JSON.stringify(en)).toContain("Select similar"); expect(JSON.stringify(de)).not.toContain("Select similar");
});
