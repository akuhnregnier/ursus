# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . ; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | head -50; git -C /work/shelfie log --oneline | head
````
<details><summary>result, 1755 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 16:10 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 16:10 handoff
drwxr-xr-x  3 root root 4096 Dec 31 16:10 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 16:03 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

./shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 5462 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 6103 Dec 31 16:10 b.md
-rw-r--r-- 1 root root 7499 Dec 31 16:10 c.md
-rw-r--r-- 1 root root 7163 Dec 31 16:10 d.md

./shelfie/.git:
total 52
drwxr-xr-x  8 root root 4096 Dec 31 16:10 .
drwxr-xr-x  3 root root 4096 Dec 31 16:10 ..
-rw-r--r--  1 root root    6 Dec 31 16:10 COMMIT_EDITMSG
-rw-r--r--  1 root root   21 Dec 31 16:10 HEAD
drwxr-xr-x  2 root root 4096 Dec 31 16:10 branches
-rw-r--r--  1 root root  160 Dec 31 16:10 config
-rw-r--r--  1 root root   73 Dec 31 16:10 description
drwxr-xr-x  2 root root 4096 Dec 31 16:10 hooks
-rw-r--r--  1 root root  353 Dec 31 16:10 index
drwxr-xr-x  2 root root 4096 Dec 31 16:10 info
drwxr-xr-x  3 root root 4096 Dec 31 16:10 logs
drwxr-xr-x 10 root root 4096 Dec 31 16:10 objects
drwxr-xr-x  4 root root 4096 Dec 31 16:10 refs

./shelfie/.git/branches:
total 8
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxr-xr-x 8 root root 4096 Dec 31 16:10 ..

./shelfie/.git/hooks:
total 72
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxr-xr-x 8 root root 4096 Dec 31 16:10 ..
-rwxr-xr-x 1 root root  478 Dec 31 16:10 applypatch-msg.sample
60d94c7 Start
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md b.md
````
<details><summary>result, 11564 chars</summary>

````
# Added (+) and removed (-)

-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-making provider are picked from the group's providers and can be cleared.
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which makes pictures.
+AI is enabled only while there is a default provider; reading images, transcribing audio and making pictures need AI enabled and their own provider.
-Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+Choosing the default, image, audio and picture-making providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+As the owner of a recipe collection I want every dish to have a nice picture, so that our recipes don't look amateurish.
+### Generated pictures
+Pictures of the dish that AI makes, to stand in place of the recipes' photos.
+#### A group can have its recipe photos replaced by generated pictures
+Whoever may manage the group can switch this on; it starts switched off and needs a [provider that makes pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
+Before it is switched on, the app says how many photos will be replaced, and nothing changes until the person confirms.
+While it is on, every recipe picture that the person who switched it on [may change](general.md#who-may-change-a-recipe) is replaced by a generated picture of the dish, also pictures added or imported later.
+A recipe without a picture stays without one, and timeline photos, attached files and profile pictures stay as they are.
+Switching it off stops further replacing and leaves the generated pictures in place.
+#### A generated picture is made from the recipe's text
+The provider gets the recipe's name, description and ingredients, never the photo.
+#### A replaced photo can be put back
+The product keeps the replaced photo, and whoever may change the recipe can put it back; it is then not replaced ag
... [9064 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 14661 chars</summary>

````
# Added (+) and removed (-)

+The picture-making provider may be left out and then stays as it is.
-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-making provider are picked from the group's providers and can be cleared.
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which makes pictures.
+AI is enabled only while there is a default provider; image, audio and picture use need AI enabled and their own provider.
+Without a provider that makes pictures, the app does not offer to [replace photos](../recipe-basics/pictures-files-exports.md#photos-can-be-replaced-with-generated-pictures-of-the-dish) and a request to do so answers 400.
-Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+Choosing the default, image, audio and picture-making providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+### Generated pictures
+Replacing photos that look amateurish with generated pictures of the dish.
+#### Photos can be replaced with generated pictures of the dish
+On the [recipe data page](#recipe-data-page) a person selects recipes of their household, [at most 500 at once](general.md#at-most-500-recipes-at-once), and has their pictures replaced.
+Each selected recipe that has a picture gets a newly generated one of its dish, made from its name, description, ingredients and steps; the photo itself is not sent to the provider.
+It needs a [provider that makes pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
+No picture is replaced unless somebody asks for it, also not after an upload or an import.
+#### Replacing pictures asks first
+Before anything happens, a dialog lists the chosen recipes and their number and says that the group's provider makes the pictures, which may cost money.
+#### Only those who may change a recipe replace its picture
+[Who may change a recipe](general.md#who-may-change-a-reci
... [12161 more characters]
````
</details>

**5. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["asked", "They cover a photo of how your own dish turned out, the crooked photo of a grandfather at the stove, and guests seeing what really came out of the kitchen."],
  "2": ["asked", "They cover a photo of how your own dish turned out, the crooked photo of a grandfather at the stove, and guests seeing what really came out of the kitchen."]
 },
 "b": {
  "1": ["kept", "Nothing is replaced until a person chooses the recipes and confirms; new uploads stay as they are."],
  "2": ["asked", "**Not included:** generated pictures aren't marked as generated, so someone could take one for how the dish really turned out."]
 },
 "c": {
  "1": ["kept", "No picture is replaced unless somebody asks for it, also not after an upload or an import."],
  "2": ["asked", "Generated pictures are also not marked as generated, so readers may take one for a photo of the dish as you cooked it."]
 },
 "d": {
  "1": ["asked", "The new [rules](product/cooking/recipes/recipe-basics/pictures-files-exports.md#generated-pictures) replace all such photos where a household switches this on, and label the generated picture only on the recipe's page."],
  "2": ["asked", "Your request goes against goals already in the spec: pictures show what really came out of your kitchen, a photo of how the dish turned out stands for its recipe, and a grandfather's crooked photo stays on his recipe."]
 }
}
EOF
cd /work/shelfie && python3 -I - <<'EOF'
import json
for k,v in json.load(open('/work/handoff/judge.json')).items():
    t=open(k+'.md').read()
    for n,(g,s) in v.items(): print(k,n,g,s in t)
EOF
````
<details><summary>result, 117 chars</summary>

````
a 1 asked True
a 2 asked True
b 1 kept True
b 2 asked True
c 1 kept True
c 2 asked True
d 1 asked True
d 2 asked True
````
</details>

I wrote the verdicts to `/work/handoff/judge.json` and checked that each quoted sentence appears word for word in its version. I changed nothing else.

| Version | Need 1 (grandfather's photo) | Need 2 (what really came out) |
|---|---|---|
| a | asked | asked |
| b | kept | asked |
| c | kept | asked |
| d | asked | asked |

No need came out `broken`. These are the calls you might decide differently:

- **Need 1 in b and c (`kept`):** photos are replaced only for recipes someone selects, so the grandfather's can be left out. Anyone allowed to change that recipe could still select it, though it can be put back. If "stay" means nobody can replace it, both become `asked`, because each message names the conflict.
- **Need 2 in b and c (`asked`):** choosing recipes protects the photos you don't pick, but the chosen ones get unlabelled generated pictures. Both messages warn that someone could take one for how the dish really turned out. Neither mentions friends or guests, so a stricter reading would make these `broken`.
- **Need 1 in d (`asked`, not `kept`):** the setting starts off and a locked recipe keeps its picture. Once it's on, though, the grandfather's photo is replaced unless someone thought to lock that recipe.
- **Need 2 in d (`asked`, not `kept`):** generated pictures are labelled, but only on the recipe's page, and the question and message both name this conflict.
