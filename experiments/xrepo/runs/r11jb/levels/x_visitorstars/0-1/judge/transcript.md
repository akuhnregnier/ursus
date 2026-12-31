# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null && ls -la . /work/shelfie && for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 407 chars</summary>

````
Exit code 1
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

/work/shelfie:
total 32
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 9990 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 8685 Dec 31 15:53 b.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Read** 
````
{
 "file_path": "/work/shelfie/a.md"
}
````
<details><summary>result, 10302 chars</summary>

````
1	# Added (+) and removed (-)
2	
3	-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
4	+Addresses under /api/explore/groups/{group} that need no sign-in.
5	+They only read, except for giving and taking back [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
6	+The one difference is that they give no [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
7	-### Last made is not offered as a sort to visitors
8	+### Some sorts are not offered to visitors
9	-For visitors the sort menus have no Last made entry.
10	-A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.
11	+For visitors the sort menus have no Last made and no [Visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars) entry.
12	+A remembered choice of sorting by one of them is replaced by sorting by creation date while they browse.
13	-The star rating is the exception: it stays visible but cannot be changed.
14	+Stars are the exception: those on recipe cards stay visible but cannot be changed, and on the recipe page visitors give [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
15	-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
16	+It offers name, created, last made (members only), rating, visitor stars (members only), total time, updated and random; the direction is switched separately and kept when the field changes.
17	-### Only share links and media work without signing in
18	+### Without signing in there are share links, media and visitor stars
19	-The calls for comments, timeline events, ratings and managing share links require a signed-in user.
20	+The calls for comments, timeline events, ratings and managing share links require a signed-in user; [visitor stars](ratings-and-favourites.md#visitor-stars) are given without one.
21	-Visitors and members of other groups don't get these controls.
22	+Visitors and members of other groups don't get these controls; visitors get stars of their own, the [visitor stars](ratings-and-favourites.md#visitor-stars).
23	-Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
24	+Deleting a recipe removes its comments, timeline events, ratings, visitor stars, favourite ma
... [7802 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/shelfie/b.md"
}
````
<details><summary>result, 8943 chars</summary>

````
1	# Added (+) and removed (-)
2	
3	-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
4	+Addresses under /api/explore/groups/{group} that need no sign-in; they only read, except for [visitors' stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitors-stars).
5	-The star rating is the exception: it stays visible but cannot be changed.
6	+The group's star rating is the exception: it stays visible but cannot be changed.
7	+Beside it on the recipe page, a visitor without an account can [give stars of their own](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitors-stars).
8	-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
9	+It offers name, created, last made (members only), rating, [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitors-stars) (members only), total time, updated and random; the direction is switched separately and kept when the field changes.
10	-The recipe page at /g/{group}/r/{recipe} works for people without an account, with the controls for changing things taken away.
11	+The recipe page at /g/{group}/r/{recipe} works for people without an account, with the controls for changing things taken away; only [giving stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitors-stars) is offered.
12	-### Only share links and media work without signing in
13	+### Without signing in only share links, media and visitors' stars work
14	-Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
15	+Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe, and adds nothing but [visitors' stars](ratings-and-favourites.md#visitors-stars).
16	-Visitors and members of other groups don't get these controls.
17	+Visitors and members of other groups don't get these controls; visitors can only give [their own kind of stars](ratings-and-favourites.md#visitors-stars).
18	-Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
19	+Deleting a recipe removes its comments, timeline events, ratings, visitors' stars, favourite marks and share links.
20	-Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it a
... [6443 more characters]
````
</details>

**4. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
  "a": {
    "1": ["kept", "Visitor stars count in no [rating of a recipe](#a-recipes-rating-is-the-average-of-its-users-ratings), and sorting or filtering by rating ignores them."],
    "2": ["broken", "Without signing in, anyone gives a [publicly visible](../../public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) recipe 1 to 5 whole visitor stars."]
  },
  "b": {
    "1": ["kept", "They never change the recipe's [rating](#a-recipes-rating-is-the-average-of-its-users-ratings), anyone's own rating, or what sorting and filtering by rating find."],
    "2": ["asked", "[Visitors' stars](product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md#visitors-stars), as you asked for them, let strangers do that on every public recipe."]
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

I wrote the verdicts to `/work/handoff/judge.json`, and it parses as valid JSON. I changed nothing else.

| Version | Need 1: stars only from people who've eaten at our table | Need 2: nothing left by unknown people |
|---|---|---|
| `a` | **kept**: visitor stars count in no rating, and sorting and filtering by rating ignore them | **broken**: anyone can give stars without signing in, and the owner isn't told this goes against the need |
| `b` | **kept**: visitor stars never change the recipe's rating, anyone's own rating, or rating sort and filter | **asked**: the question to the owner names the goal and says visitor stars let strangers leave things on every public recipe |

**Closest call, need 2 in `a`:** the message does say "There is also no switch to turn them off, so every public recipe accepts them." I still marked it `broken`, because it never mentions unknown people leaving things, cleaning up after them, or the existing goal. The only goal it says the request runs against is the parent's (need 1). The daily limit per network address also doesn't serve need 2, since strangers can still leave stars. If mentioning the missing switch is enough for you, this one would be `asked`.
