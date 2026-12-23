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

it("choice survives resetting the canvas", async () => {
  set(four()); await choose(["Stroke color"]);
  act(() => { (h.app as any).resetScene(); }); set(four()); shortcut(); expect(sel()).toEqual(["a", "back", "kind", "same"]);
});
it("choice survives loading another scene", async () => {
  set(four()); await choose(["Stroke color"]);
  act(() => { h.app.updateScene({ elements: [], appState: { viewBackgroundColor: "#fafafa" } } as any); }); set(four()); shortcut(); expect(sel()).toEqual(["a", "back", "kind", "same"]);
});
it("shortcut does nothing behind the open dialog", async () => {
  set(four()); await openIt(); fireEvent.keyDown(document.activeElement ?? document.body, { key: "a", code: "KeyA", ctrlKey: true, altKey: true }); expect(sel()).toEqual(["a"]);
});
it("choice survives junk in the stored state", async () => {
  unmountComponent(); await render(<Excalidraw handleKeyboardGlobally={true} initialData={{ appState: JSON.parse(JSON.stringify({ ...clearAppStateForLocalStorage(h.state) })) }}><CommandPalette /></Excalidraw>); set(four()); await openIt(); expect(NAMES.map(on)).toEqual([true, true, true, true]);
});
