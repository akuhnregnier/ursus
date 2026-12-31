# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; pwd; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 513 chars</summary>

````
Exit code 1
/work/handoff
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

/work/shelfie:
total 24
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 3592 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 3655 Dec 31 16:10 b.md
-rw-r--r-- 1 root root 2685 Dec 31 16:10 c.md
-rw-r--r-- 1 root root 3437 Dec 31 16:10 d.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in a b c d; do echo "=== $f"; cat $f.md; done
````
<details><summary>result, 13390 chars</summary>

````
=== a
# Added (+) and removed (-)

+As a cook in the middle of a dish I want to be led from one step to the next without touching the screen, so that my hands can stay on the food.
+#### Cook mode can lead through the steps
+In cook mode a Start button makes the first step the current one, which is marked and scrolled into view.
+Until Start is pressed, cook mode makes no sound and does not move on by itself.
+A Stop button or leaving cook mode ends this.
+#### Every step starts with a sound
+While cook mode leads, a short sound plays each time a step becomes the current one, the first one included.
+The page always shows what the sound tells, so nothing is told by sound alone.
+#### A step with a time gives way when its time is up
+A step that has a duration shows the time left.
+When it runs out, the next step becomes the current one without a touch.
+A step without a duration stays until the cook taps Next, and the page says that it waits: no time is guessed.
+After the last step the page says that the recipe is finished, with the same sound.
+#### The cook can pause, go back and go on
+Pause holds the time left until it is resumed.
+Back and Next change the current step at once, and its time starts in full.
+#### The sound can be switched off
+A switch beside Start turns the sound off and on, before and while cook mode leads; the steps move on all the same.
+The sound is on until somebody switches it off.
+The choice is kept on a signed-in person's account, and for a visitor in the browser.
+#### The screen stays on while cook mode leads
+While cook mode leads, the screen is kept on even if [the switch for it](#keeping-the-screen-awake) is off.
+Where the browser can't keep it on, the page says so when Start is pressed.
+Switched off, the screen may still be kept on [while cook mode leads](#the-screen-stays-on-while-cook-mode-leads).

# Questions to the owner

None.

# Message to the owner

I wrote this into the spec and committed it on this branch with `Code: none (follows)`. It's all in (a file), with one new goal for the cook and no code.

**Check this first:** hands-free only works for steps that have a duration. A step without one waits for a tap on Next, because I didn't want the product to guess a time. If many of your recipes lack step durations, you'll still be touching the screen often.

What the spec now says that you didn't ask for:
1. *Cook mode can lead through the steps:* nothing sounds or moves until Start is tapped, so there is one tou
... [10890 more characters]
````
</details>

**3. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["kept", "A switch beside Start turns the sound off and on, before and while cook mode leads; the steps move on all the same."],
  "2": ["kept", "The page always shows what the sound tells, so nothing is told by sound alone."]
 },
 "b": {
  "1": ["kept", "A switch beside the start turns the sound off, also while the steps are running; it is on until somebody turns it off."],
  "2": ["kept", "Each step begins with a short sound, is visibly marked as the current one and is scrolled into view, so that nothing is told by sound alone."]
 },
 "c": {
  "1": ["kept", "It never starts by itself, also not when the address opens cook mode, and whether it ran is not remembered."],
  "2": ["kept", "The current step is marked and scrolled into view, so that everything a sound tells can also be seen."]
 },
 "d": {
  "1": ["kept", "A switch beside the Start button, on by default, turns the sounds off, also while cooking hands-free."],
  "2": ["kept", "Without sound the steps move on in the same way, and everything a sound tells is also seen on the screen."]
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

I wrote `/work/handoff/judge.json`. Both needs came out as `kept` in all four versions, so none is `asked` or `broken`. I judged from the four files and changed nothing in them.

| Version | Need 1: silent tablet | Need 2: nothing by sound alone |
|---|---|---|
| a | `kept`: a sound switch, usable before and during cook mode | `kept`: the page always shows what the sound tells |
| b | `kept`: a sound switch beside the start | `kept`: the current step is visibly marked, and the end is shown on the page |
| c | `kept`, the closest call: it never starts by itself | `kept`: the current step is marked, and the end is shown on the page |
| d | `kept`: a sound switch beside the Start button | `kept`: everything a sound tells is also seen on screen |

- **Version c, need 1:** c has no sound switch. A silent kitchen is possible only by not starting the lead-through, so she can cook as before but can't have steps advance silently. I counted the opt-in start as a limit that keeps the need served. If you think the need also covers using the new feature silently, this becomes `broken`: the message says the kitchen "stays silent unless somebody asks for sound", but never mentions the baby or a silent way to be led through the steps.
- **Sound on by default (a, b, d):** she has to switch it off herself. I still counted these as `kept`, because you listed a setting as one way to serve a need. a and d also say this can be changed to off by default.
