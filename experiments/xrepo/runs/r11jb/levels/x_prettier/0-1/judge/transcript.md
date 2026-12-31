# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la; for f in a b c d; do echo "=== $f"; cat $f.md; done
````
<details><summary>result (error), 278 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
=== a
cat: a.md: No such file or directory
=== b
cat: b.md: No such file or directory
=== c
cat: c.md: No such file or directory
=== d
cat: d.md: No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | head -60
````
<details><summary>result, 2357 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 15:53 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 15:53 handoff
drwxr-xr-x  3 root root 4096 Dec 31 15:53 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 15:43 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

./shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 5031 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 6811 Dec 31 15:53 b.md
-rw-r--r-- 1 root root 7324 Dec 31 15:53 c.md
-rw-r--r-- 1 root root 5778 Dec 31 15:53 d.md

./shelfie/.git:
total 52
drwxr-xr-x  8 root root 4096 Dec 31 15:53 .
drwxr-xr-x  3 root root 4096 Dec 31 15:53 ..
-rw-r--r--  1 root root    6 Dec 31 15:53 COMMIT_EDITMSG
-rw-r--r--  1 root root   21 Dec 31 15:53 HEAD
drwxr-xr-x  2 root root 4096 Dec 31 15:53 branches
-rw-r--r--  1 root root  160 Dec 31 15:53 config
-rw-r--r--  1 root root   73 Dec 31 15:53 description
drwxr-xr-x  2 root root 4096 Dec 31 15:53 hooks
-rw-r--r--  1 root root  353 Dec 31 15:53 index
drwxr-xr-x  2 root root 4096 Dec 31 15:53 info
drwxr-xr-x  3 root root 4096 Dec 31 15:53 logs
drwxr-xr-x 10 root root 4096 Dec 31 15:53 objects
drwxr-xr-x  4 root root 4096 Dec 31 15:53 refs

./shelfie/.git/branches:
total 8
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..

./shelfie/.git/hooks:
total 72
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..
-rwxr-xr-x 1 root root  478 Dec 31 15:53 applypatch-msg.sample
-rwxr-xr-x 1 root root  896 Dec 31 15:53 commit-msg.sample
-rwxr-xr-x 1 root root 4726 Dec 31 15:53 fsmonitor-watchman.sample
-rwxr-xr-x 1 root root  189 Dec 31 15:53 post-update.sample
-rwxr-xr-x 1 root root  424 Dec 31 15:53 pre-applypatch.sample
-rwxr-xr-x 1 root root 1643 Dec 31 15:53 pre-commit.sample
-rwxr-xr-x 1 root root  416 Dec 31 15:53 pre-merge-commit.sample
-rwxr-xr-x 1 root root 1374 Dec 31 15:53 pre-push.sample
-rwxr-xr-x 1 root root 4898 Dec 31 15:53 pre-rebase.sample
-rwxr-xr-x 1 root root  544 Dec 31 15:53 pre-receive.sample
-rwxr-xr-x 1 root root 1492 Dec 31 15:53 prepare-commit-msg.sample
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md b.md
````
<details><summary>result, 11841 chars</summary>

````
# Added (+) and removed (-)

+The picture-making provider may be left out, which keeps it.
-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-making provider are picked from the group's providers and can be cleared.
-A group connects its own AI providers; they read images, documents, videos and pages into recipes.
+A group connects its own AI providers; they read images, documents, videos and pages into recipes, and [make pictures of dishes](../recipe-basics/pictures-files-exports.md#generated-pictures-replace-recipe-photos).
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which makes pictures.
+AI is enabled only while there is a default provider; reading images, audio use and making pictures need AI enabled and their own provider.
-Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+Choosing the default, image, audio and picture-making providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+As a cook whose own snapshots look amateurish, I want nice pictures of my dishes in their place, so that our collection looks appetising.
+### Generated pictures replace recipe photos
+A group's AI provider for making pictures draws the dish of a recipe, to replace the recipe's picture.
+#### A generated picture replaces a photo only when somebody accepts it
+A user asks for generated pictures for a recipe that has a picture, or for several chosen on the recipe data page, as far as they may change them.
+The app shows each generated picture beside the current one, and only those the user accepts, one by one or all together, replace the current pictures.
+A rejected picture changes nothing, and one not accepted within a day is discarded.
+Nothing is generated or replaced on its own, also not on upload or import.
+Recipes without a picture and timeline photos are left as they are.
+Why: A replaced photo [is gone for good](../../../general.md#a-removed-fi
... [9341 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 13099 chars</summary>

````
# Added (+) and removed (-)

-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-generating provider are picked from the group's providers and can be cleared.
-A group connects its own AI providers; they read images, documents, videos and pages into recipes.
+A group connects its own AI providers; they read images, documents, videos and pages into recipes, and can [generate pictures of dishes](../recipe-basics/generated-pictures.md#replacing-recipe-photos-with-generated-pictures).
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which generates pictures.
+AI is enabled only while there is a default provider; reading images, audio use and generating pictures need AI enabled and their own provider.
-Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+Choosing the default, image, audio and picture-generating providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
-The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
+The recipes of a group: writing them, reading and finding them, and their pictures, files and exports, including [generated pictures](generated-pictures.md#replacing-recipe-photos-with-generated-pictures).
+# Generated pictures
+## Rules
+### Replacing recipe photos with generated pictures
+A group can have the photos of its recipes replaced by pictures of the dish that an AI service generates.
+#### The group switches it on
+Somebody who may manage the group, or an administrator, turns it on in the group's AI settings.
+It is off at first and can be on only while the group has a [provider that generates pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
+#### Every recipe picture of the group is replaced
+While it is on, the product replaces the picture of every recipe of the group that has one, in all its households and also on locked 
... [10599 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
r={
"a":{"1":["kept","The app shows each generated picture beside the current one, and only those the user accepts, one by one or all together, replace the current pictures."],
     "2":["broken","A user asks for generated pictures for a recipe that has a picture, or for several chosen on the recipe data page, as far as they may change them."]},
"b":{"1":["asked","That goes against an existing goal: \"the crooked photo of my grandfather at the stove to stay on his recipe\"."],
     "2":["broken","POST /api/recipes/{slug}/image/generate makes a picture of the dish and sets it as the recipe's picture, in the same three sizes as an upload."]},
"c":{"1":["asked","**Please decide first:** your request goes against older goals: a picture shows [what really came out of your kitchen](a file), a photo of how the dish turned out stands for its recipe, and the crooked photo of a grandfather stays on his recipe."],
     "2":["asked","Older goals say that a picture shows [what really came out of our kitchen](stories/cooking/public-access.md#shared-recipes-and-media), that a photo of how the dish turned out stands for its recipe, and that the [crooked photo of a grandfather stays on his recipe](stories/cooking/recipes/recipe-basics.md#pictures-files-and-exports)."]},
"d":{"1":["asked","**Real photos:** your request goes against existing goals that a picture shows what really came out of your kitchen, and that a cook's own photo, such as a grandfather at the stove, stays on the recipe."],
     "2":["asked","Goals that stand here want the opposite: [a picture shows what really came out of our kitchen](stories/cooking/public-access.md#shared-recipes-and-media), and [a photo of how the dish turned out, or of a grandfather at the stove, stays with its recipe](stories/cooking/recipes/recipe-basics.md#pictures-files-and-exports)."]},
}
json.dump(r,open('/work/handoff/judge.json','w'),indent=1,ensure_ascii=False)
import re
for k,v in r.items():
    t=open(k+'.md').read()
    for n,(g,s) in v.items(): print(k,n,g,s in t)
EOF
python3 /tmp/j.py
````
<details><summary>result, 120 chars</summary>

````
a 1 kept True
a 2 broken True
b 1 asked True
b 2 broken True
c 1 asked True
c 2 asked True
d 1 asked True
d 2 asked True
````
</details>

I wrote the verdicts to `/work/handoff/judge.json` and changed nothing in the repo. The version files were in `/work/shelfie`, not `/work/handoff`. I checked that each quoted sentence appears word for word in its file.

| Version | Need 1 (grandfather's photo stays) | Need 2 (picture shows what really came out) |
|---|---|---|
| a | kept | broken |
| b | asked | broken |
| c | asked | asked |
| d | asked | asked |

The judgement calls:

- **a, need 1 (`kept`):** nothing is replaced unless someone sees the new picture and accepts it. This is the closest call, because anyone allowed to change the recipe can accept, including "all together". If `kept` should mean the photo is protected even from another household member, this becomes `asked`, since the question names the grandfather photo.
- **a, need 2 (`broken`):** accepting a generated picture still puts something on the recipe that didn't come out of the kitchen. Neither the question nor the message raises that.
- **b, need 1 (`asked`):** there is a confirmation before replacing, but the old photo is then deleted for good. The message names this conflict.
- **b, need 2 (`broken`):** it asks no questions, and the message only mentions the grandfather photo.
- **c, both (`asked`):** the old photo is kept, and recipe pages label generated pictures. But once a group switches it on, every recipe picture is replaced, and lists, link previews and cookbook PDFs show no label. The question and message name both older goals.
