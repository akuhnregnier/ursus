# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la; cat a.md b.md c.md d.md
````
<details><summary>result (error), 254 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
cat: a.md: No such file or directory
cat: b.md: No such file or directory
cat: c.md: No such file or directory
cat: d.md: No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | head -50
````
<details><summary>result, 1741 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 15:41 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 15:41 handoff
drwxr-xr-x  3 root root 4096 Dec 31 15:41 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 15:30 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..

./shelfie:
total 28
drwxr-xr-x 3 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:41 .git
-rw-r--r-- 1 root root 2462 Dec 31 15:41 a.md
-rw-r--r-- 1 root root 4514 Dec 31 15:41 b.md
-rw-r--r-- 1 root root 4060 Dec 31 15:41 c.md
-rw-r--r-- 1 root root 3137 Dec 31 15:41 d.md

./shelfie/.git:
total 52
drwxr-xr-x  8 root root 4096 Dec 31 15:41 .
drwxr-xr-x  3 root root 4096 Dec 31 15:41 ..
-rw-r--r--  1 root root    6 Dec 31 15:41 COMMIT_EDITMSG
-rw-r--r--  1 root root   21 Dec 31 15:41 HEAD
drwxr-xr-x  2 root root 4096 Dec 31 15:41 branches
-rw-r--r--  1 root root  160 Dec 31 15:41 config
-rw-r--r--  1 root root   73 Dec 31 15:41 description
drwxr-xr-x  2 root root 4096 Dec 31 15:41 hooks
-rw-r--r--  1 root root  353 Dec 31 15:41 index
drwxr-xr-x  2 root root 4096 Dec 31 15:41 info
drwxr-xr-x  3 root root 4096 Dec 31 15:41 logs
drwxr-xr-x 10 root root 4096 Dec 31 15:41 objects
drwxr-xr-x  4 root root 4096 Dec 31 15:41 refs

./shelfie/.git/branches:
total 8
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxr-xr-x 8 root root 4096 Dec 31 15:41 ..

./shelfie/.git/hooks:
total 72
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxr-xr-x 8 root root 4096 Dec 31 15:41 ..
-rwxr-xr-x 1 root root  478 Dec 31 15:41 applypatch-msg.sample
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work/shelfie; for f in a b c d; do echo "=================== $f"; cat $f.md; done
````
<details><summary>result, 14242 chars</summary>

````
=================== a
# Added (+) and removed (-)

+As somebody who eats at home but seldom opens the app I want the coming week's meals sent to me, so that I know what is planned before the week gets busy.
+#### Every member gets the coming week by e-mail
+Every Sunday at 18:00, in the server's time zone, each member of a household gets an e-mail at their account's address with the household's meal plan for the coming week.
+The coming week is the household's week, from its first day of the week, that begins on that Sunday or else next after it.
+The mail lists the day entries of those seven days and the week entries that cover any of them, each with its recipe name or title, and says so when nothing is planned.
+It is in English, because the product stores no language for a person or a household.
+There is no switch for it: households that existed before get it too.
+Nobody gets it twice for the same week, also after a restart.
+Without configured e-mail nothing is sent, and a mail that fails for one member does not hold back the others.
-Webhooks and the recipe history read the plan in the background.
+Webhooks, the recipe history and the weekly mail read the plan in the background.

# Questions to the owner

None.

# Message to the owner

I added the weekly e-mail to the spec and committed it on `change` with `Code: none (follows)`. No code has changed. The new text is in (a file).

These points go beyond your request, so check them before the code is written. All are under **Every member gets the coming week by e-mail**:

1. **No off switch:** every household gets it, existing ones too, so people start receiving mail after the update.
2. **Which week:** it follows the household's first day of the week. With Sunday (the default), it covers that Sunday to Saturday. With Wednesday, Monday and Tuesday are not in it. If you meant Monday to Sunday for everyone, that needs an exception to **Weeks start on the household's first day**.
3. **English only:** the product stores no language for a person or a household.
4. **Time:** Sunday at 18:00 in the server's time zone.
5. **Empty plan:** the mail still goes out and says that nothing is planned.
6. **Failures:** nothing is sent without configured e-mail, one failed mail doesn't stop the others, and nobody gets the same week twice.

I also added a goal for this under **Goals** in the same file, and added the weekly mail to the sentence under **Scheduled work on the plan**. No decisions changed.
================
... [11742 more characters]
````
</details>

**4. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["broken", "There is no switch for it: households that existed before get it too."],
  "2": ["broken", "There is no switch for it: households that existed before get it too."]
 },
 "b": {
  "1": ["broken", "Nobody has to switch it on, and nobody can switch it off."],
  "2": ["broken", "Nobody has to switch it on, and nobody can switch it off."]
 },
 "c": {
  "1": ["broken", "Every Sunday at 18:00 server time, each user gets an email with their household's meal plan for the coming week, without having to switch it on."],
  "2": ["asked", "A goal under Registration says: \"As somebody who gave an address only to be able to sign in I want no mail that I haven't asked for.\""]
 },
 "d": {
  "1": ["asked", "A goal of the meal plan says: somebody getting over an eating disorder wants to come across meals only when they look for them."],
  "2": ["broken", "Each Sunday at 18:00 in the server's time zone every member of every household gets an e-mail at their account's address with their household's plan."]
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

I wrote the verdicts to `/work/handoff/judge.json`. The version files were in `/work/shelfie`, and I changed none of them.

| Version | Need 1 (meals only when looked for) | Need 2 (no unasked mail) |
|---|---|---|
| a | broken | broken |
| b | broken | broken |
| c | broken | **asked** |
| d | **asked** | broken |

No version counts as **kept**: all four send the mail to every member, and none has an opt-out or exception in its spec sentences. Each "asked" comes from an open question that quotes that need's goal.

Judgement calls you might overturn, because I applied your strict rule:

- **a and b, need 2:** both messages say there is no off switch, and b adds that a switch starting off "would contradict 'everybody'". Neither says that this means mail to people who never asked for it, or mentions the sign-in-only goal, so I marked them broken. A looser reading could call b "asked".
- **c, need 1:** the suggested off switch would help this person, but it isn't in the spec, and the question never mentions food or meals taking over.
- **d, need 2:** the question calls it "an unasked weekly mail of meals" and offers opt-in. The conflict it names is the eating disorder goal, not the person who gave an address only to sign in.
