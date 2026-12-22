# Select similar elements

On a crowded canvas people want to restyle "all the red boxes" and have to click each one. Add a **Select similar** action to the Excalidraw editor.

With something selected, "Select similar" extends the selection to every element that looks like one of the selected ones: same kind of element, same stroke colour and same background colour. For text, the background doesn't count but the font family does.

- It is offered in the context menu of an element, in the command palette, and as the keyboard shortcut Ctrl/Cmd+Alt+A, and the shortcut is listed in the help dialog. The action is called `selectSimilar`. With nothing selected, or in view mode, it isn't available. Ctrl/Cmd+A keeps selecting everything.
- Deleted and locked elements are never picked up. Text that belongs to a shape or an arrow isn't picked up on its own. Frames never count as similar.
- If a similar element belongs to a group, the whole group is selected, as when clicking it. While someone is working inside a group, only that group is searched.
- If everything selected sits in the same frame, only that frame is searched.
- Afterwards a short message says how many elements are selected ("5 elements selected"), or "No similar elements" if none were found, in which case the selection stays as it was.
- Undo brings back the previous selection.

Texts need to be translatable like all others (English only for now).
