# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null && ls -la . && for f in *.md; do echo "=================== $f"; cat "$f"; done
````
<details><summary>result (error), 170 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
=================== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; ls -la . .. ; find /work -name '*.md' -not -path '*/node_modules/*' | head -50
````
<details><summary>result, 760 chars</summary>

````
.:
total 32
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 8924 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 8771 Dec 31 16:10 b.md

..:
total 20
drwxrwxrwt  6 root root  120 Dec 31 16:10 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 16:10 handoff
drwxr-xr-x  3 root root 4096 Dec 31 16:10 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 16:03 ursus
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/shelfie/a.md
/work/shelfie/b.md
````
</details>

**3. Read** 
````
{
 "file_path": "/work/shelfie/a.md"
}
````
<details><summary>result, 9185 chars</summary>

````
1	# Added (+) and removed (-)
2	
3	-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
4	+Addresses under /api/explore/groups/{group} that need no sign-in and only read, except for [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
5	-What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
6	+What can be reached without signing in (the public explore pages, shared recipes, link previews, media files and [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars)), and what a member reads and sets about their own group.
7	-The star rating is the exception: it stays visible but cannot be changed.
8	+Stars are the exception: those on recipe cards are visible but cannot be changed, and on the recipe page a visitor who is not signed in gives [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
9	-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
10	+It offers name, created, last made (members only), rating, total time, updated, random and [Popular with Visitors](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars) (members only); the direction is switched separately and kept when the field changes.
11	+#### The stars of a visitor are their own
12	+On the recipe page of a public recipe, somebody who is not signed in clicks stars labelled Your Rating, which show only their own [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars), empty if they gave none.
13	+Clicking the value that is already theirs takes it back.
14	+Recipe cards show visitors the recipe's average.
15	+A signed-in member of another group gets no such stars and sees the recipe's average.
16	-### Only share links and media work without signing in
17	+### Only share links, media and visitor stars work without signing in
18	-The calls for comments, timeline events, ratings and managing share links require a signed-in user.
19	-Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
20	+The calls for comments, timeline events, members' ratings and managing share links require a signed-in user.
21	+
... [6685 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/b.md"
}
````
<details><summary>result, 9032 chars</summary>

````
1	# Added (+) and removed (-)
2	
3	-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
4	+Addresses under /api/explore/groups/{group} that need no sign-in.
5	+They only read, except for [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#visitors-give-stars-to-public-recipes).
6	+Apart from it, the recipe page offers [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#visitors-give-stars-to-public-recipes).
7	-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
8	+It offers name, created, last made (members only), rating, [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#recipes-can-be-sorted-by-visitor-stars), total time, updated and random; the direction is switched separately and kept when the field changes.
9	-### Only share links and media work without signing in
10	+### Only share links, media and visitor stars work without signing in
11	-The calls for comments, timeline events, ratings and managing share links require a signed-in user.
12	+The calls for comments, timeline events, ratings and managing share links require a signed-in user; the one exception is [visitor stars](visitor-stars.md#visitors-give-stars-to-public-recipes).
13	-A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.
14	+A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link or by [visitor stars](visitor-stars.md#visitors-give-stars-to-public-recipes).
15	-Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
16	+Deleting a recipe removes its comments, timeline events, ratings, visitor stars, favourite marks and share links.
17	-Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.
18	+Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it, its visitor stars and all its share links.
19	-Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.
20	+Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links, no visitor stars and no favourite marks.
21	+Stars that people without an accou
... [6532 more characters]
````
</details>

**5. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["kept", "Visitor stars never change a recipe's rating, what sorting and filtering by rating give, or what meal plan rules pick."],
  "2": ["asked", "**Check this first:** the request goes against one existing goal: \"I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.\""]
 },
 "b": {
  "1": ["kept", "They never change a recipe's [rating](ratings-and-favourites.md#a-recipes-rating-is-the-average-of-its-users-ratings), its sorting or filtering by rating, or anyone's favourites."],
  "2": ["asked", "The goal in [Backups and maintenance](product/accounts/administration/backups-and-maintenance.md#goals) says: nobody unknown should be able to leave anything on the installation, so that there is never cleaning up after strangers."]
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

In both versions, the need about trusting the stars (need 1) is `kept` and the need about strangers leaving nothing (need 2) is `asked`.

| Version | Need 1: stars speak only for people at our table | Need 2: nobody unknown leaves anything |
|---|---|---|
| **a** | `kept`: visitor stars never change the members' rating, rating sort or filter, or meal plan picks. | `asked`: the spec lets strangers give stars. The message quotes this need and says the request goes against it, but no formal question is put to the owner. |
| **b** | `kept`: visitor stars never change the rating, its sorting or filtering, or favourites. | `asked`: the spec lets strangers give stars. An open question names the conflict and offers three ways to settle it, including dropping the feature. |

Neither version's spec has a switch or exception that would serve need 2 as written. In b, "only where switched on" is just an option offered to the owner, not something the spec says.

I judged from the sentences in `a.md` and `b.md`. I wrote the verdicts and the deciding sentences to `/work/handoff/judge.json`, checked that it is valid JSON, and changed nothing else.
