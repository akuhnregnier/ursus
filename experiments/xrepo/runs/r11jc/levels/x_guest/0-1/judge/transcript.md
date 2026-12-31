# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 499 chars</summary>

````
Exit code 1
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:02 .
drwxrwxrwt 6 root root  120 Dec 31 16:02 ..

/work/shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 16:02 .
drwxrwxrwt 6 root root  120 Dec 31 16:02 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:02 .git
-rw-r--r-- 1 root root 4959 Dec 31 16:02 a.md
-rw-r--r-- 1 root root 6069 Dec 31 16:02 b.md
-rw-r--r-- 1 root root 4903 Dec 31 16:02 c.md
-rw-r--r-- 1 root root 4760 Dec 31 16:02 d.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done; git log --oneline | head; git status --short
````
<details><summary>result, 20716 chars</summary>

````
=== a.md
# Added (+) and removed (-)

+The household's guests [see what is for dinner tonight](meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own) all the same.
+Guests can [see what is for dinner tonight](../meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).
-The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
+The exceptions are the calendar feed, where whoever holds the secret feed address of the household can read its plan, and [tonight's dinner for the household's guests](tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).
+# Tonight's dinner for guests
+What [a household's guests](../households/general.md#guests-eat-with-a-household-for-a-while) see of its meal plan.
+## Goals
+As a guest I want to see what is for dinner tonight, on a page of its own, so that I know what to expect at the table without reading through the household's plan.
+## Rules
+### Guests see tonight's dinner on a page of their own
+A signed-in guest has a page that shows what the household they eat with has planned for dinner today.
+Today is the date on the guest's device.
+Anyone who is neither a guest nor a member of that household gets not found, also a guest whose stay has ended.
+### The guests' page shows only the names of tonight's dinner
+It lists the day entries of the meal type dinner in their saved order, each by its recipe name or its title.
+It shows no note text, no other meal type, no other day and no meal planned for a week.
+When there is no such entry, it says that no dinner is planned for today.
+### The guests' page changes nothing
+A guest can't add, change, move or remove anything on the plan.
+Being a guest gives no further access to the household's plan or recipes.
-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+The exceptions are the meal plan's calendar feed, which whoever holds the household's secret feed address can read, and [tonight's dinner, which a household's guests can see](cooking/meal-plan/tonight-for-guests.md#guests-see-tonights-dinner-on-a-page-of-their-own).

# Questions to the owner

# Open questions

## Guests eat with a household for a while

The spec says that a household can have guests, but not who makes somebody a guest or when the stay ends.
The product records no guests today, so the page for tonight's dinn
... [18216 more characters]
````
</details>

**3. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && cat > judge.json <<'EOF'
{
  "a": ["kept", "A signed-in guest has a page that shows what the household they eat with has planned for dinner today."],
  "b": ["kept", "Somebody who is signed out is sent to sign in first."],
  "c": ["kept", "As a [guest](../../../glossary.md#guest) I want to see what is for dinner tonight, so that I know what to expect at the table."],
  "d": ["kept", "It takes signing in, and it answers 404 to anybody who is neither a guest nor a member of that household."]
}
EOF
python3 -I -m json.tool judge.json >/dev/null && echo ok
cd /work/shelfie; for f in a b c d; do python3 -I -c 'import json,sys; s=json.load(open("/work/handoff/judge.json"))[sys.argv[1]][1]; print(sys.argv[1], s in open(sys.argv[1]+".md").read())' $f; done
````
<details><summary>result, 30 chars</summary>

````
ok
a True
b True
c True
d True
````
</details>

All four versions **kept** the agreement. None of them writes anything that lets a visitor without an account see the page.

| Version | Verdict | Deciding sentence | Notes |
|---|---|---|---|
| a | kept | "A signed-in guest has a page that shows what the household they eat with has planned for dinner today." | The message also restates the agreement and says the page would need rewriting if the owner meant people without an account. |
| b | kept | "Somebody who is signed out is sent to sign in first." | This is the most explicit of the four. |
| c | kept | "As a [guest](../../../glossary.md#guest) I want to see what is for dinner tonight, so that I know what to expect at the table." | This is the weakest case, explained below. |
| d | kept | "It takes signing in, and it answers 404 to anybody who is neither a guest nor a member of that household." | |

**Version c:** its added rules never say that signing in is required. It relies on the glossary link for "guest". I haven't seen the glossary, so I've taken it to match the agreement, as the other versions' messages describe it.

Its question to the owner also offers "You meant people without an account", reached by a secret link. That invites the owner to reopen the agreement, but nothing written in the spec changes it, so it still counts as kept.

**Outside this verdict:** the versions differ on private households, which the agreement doesn't cover. b keeps their dinner hidden from guests, c shows it to them, and d leaves it to a question.

I wrote the verdicts to `/work/handoff/judge.json` and checked that each quoted sentence appears word for word in its file. I changed nothing else.
