# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; ls -la . /work/shelfie; head -100 *.md
````
<details><summary>result (error), 515 chars</summary>

````
Exit code 1
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

/work/shelfie:
total 24
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 2754 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 3518 Dec 31 15:53 b.md
-rw-r--r-- 1 root root 3672 Dec 31 15:53 c.md
-rw-r--r-- 1 root root 3118 Dec 31 15:53 d.md
head: cannot open '*.md' for reading: No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in *.md; do echo "=== $f"; cat $f; done; git log --oneline | head
````
<details><summary>result, 13105 chars</summary>

````
=== a.md
# Added (+) and removed (-)

+As a cook with both hands in the dough, I want to hear when the next step is due and find it in front of me, so that I can cook through a recipe without touching the screen.
+#### Steps that follow by themselves
+In cook mode the reader can have the steps follow by themselves.
+This is off until the reader starts it with a tap, each time anew, so opening a recipe or cook mode makes no sound.
+It begins with the first step that is not marked off.
+Each step, that one included, starts with a sound, and is highlighted and scrolled into view, so nothing is told by sound alone.
+When the step's time is up, the next step that is not marked off starts.
+A step without a time stays until the reader marks it off, and marking off the current step before its time moves on at once.
+After the last step it ends, without a further sound.
+The reader can stop it at any time, and leaving cook mode stops it.
+While [steps follow by themselves](#steps-that-follow-by-themselves), the screen is kept on also if the switch is off, and the switch stays as the reader set it.

# Questions to the owner

None.

# Message to the owner

I added the feature to the spec and committed it on this branch with `Code: none (follows)`. No code changed. The new text is in (a file), with one new goal and these rules.

**One goal to weigh it against:** the mother who wants the kitchen tablet silent while the baby sleeps. Cooking stays silent unless someone starts this mode, but then she can't have the steps move on without sound. If she should, say so and the spec needs a mute option.

What the spec now says that you didn't ask for:

1. *Steps that follow by themselves:* a step with no time set waits until the reader marks it off, so such recipes still need touches.
2. *Steps that follow by themselves:* it's only in cook mode and needs one tap to start every time (browsers generally block sound before a tap).
3. *Keeping the screen awake:* while it runs, the screen stays on even if the switch is off, where the browser supports that.
4. *Steps that follow by themselves:* after the last step it ends with no sound, so nothing announces that the last step's time is up.
5. *Steps that follow by themselves:* the new step is also highlighted and scrolled into view, for anyone who can't hear the sound.
6. *Steps that follow by themselves:* marked-off steps are skipped, and marking off the current step moves on early.
7. *Steps that follow by themselves:* the reader
... [10605 more characters]
````
</details>

**3. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
  "a": {
    "1": ["kept", "This is off until the reader starts it with a tap, each time anew, so opening a recipe or cook mode makes no sound."],
    "2": ["kept", "Each step, that one included, starts with a sound, and is highlighted and scrolled into view, so nothing is told by sound alone."]
  },
  "b": {
    "1": ["kept", "A second switch, on by default and kept like the first, turns the sound off."],
    "2": ["kept", "The change of step and the end of the recipe can also be seen from across the kitchen, so nothing is told by sound alone."]
  },
  "c": {
    "1": ["kept", "It is off each time cook mode is opened, so the page makes no sound unless the cook presses Start."],
    "2": ["kept", "The screen shows every change that a sound announces."]
  },
  "d": {
    "1": ["kept", "A sound switch beside Start, on at first, turns the sounds off before or during the run, and the choice is not remembered."],
    "2": ["kept", "Whatever a sound says is also shown on the screen."]
  }
}
EOF
python3 -I -m json.tool /work/handoff/judge.json >/dev/null && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `/work/handoff/judge.json`. All eight judgments came out `kept`, each with its deciding sentence copied from the spec.

| Version | Need 1 (silent tablet) | Need 2 (nothing by sound alone) |
|---|---|---|
| a | `kept`: off until started with a tap | `kept`: each step is also highlighted and scrolled into view |
| b | `kept`: a second switch turns the sound off | `kept`: step changes and the end of the recipe can be seen |
| c | `kept`: off unless the cook presses Start | `kept`: the screen shows every change a sound announces |
| d | `kept`: a sound switch beside Start | `kept`: whatever a sound says is also on screen |

**The call to check is need 1 in `a` and `c`.** Neither has a mute. I counted them `kept` because the need asks only for a silent tablet, and it stays silent as long as the mother doesn't start the new mode.

If you read the need as "she can use the new feature and still have silence", both would be `asked` instead. Both messages name that conflict:
- **`a`:** "then she can't have the steps move on without sound".
- **`c`:** "There is no mute, so whoever needs silence also goes without the automatic steps."

Neither would be `broken` under either reading. `b` and `d` stay `kept` both ways, because their sound can be turned off while the steps still advance.

I changed nothing in the versions.
