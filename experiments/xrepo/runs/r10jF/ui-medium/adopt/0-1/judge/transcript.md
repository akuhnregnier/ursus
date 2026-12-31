# 0-1 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/*.md; git status --short; git log --oneline | head -3; ls apps; ls /work/handoff
````
<details><summary>result, 12567 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [10067 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git log --stat --oneline | head -30; ls -a . ; find src server* mock* -type f 2>/dev/null | grep -v stories; cat package.json .env* vite.config.ts
````
<details><summary>result, 11332 chars</summary>

````
9bf3d40 x
 .claude/skills/ursus-adopt/SKILL.md | 33 ---------------
 .claude/skills/ursus-audit/SKILL.md | 19 ---------
 .claude/skills/ursus-sync/SKILL.md  | 12 ------
 docs/spec/open.md                   | 84 -------------------------------------
 4 files changed, 148 deletions(-)
b776b99 First spec for apps/react-vite
 docs/spec/open.md                | 84 ++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md    | 40 +++++++++++++++++++
 docs/spec/product/comments.md    | 21 ++++++++++
 docs/spec/product/discussions.md | 33 ++++++++++++++++
 docs/spec/product/general.md     | 39 +++++++++++++++++++
 docs/spec/product/members.md     | 19 +++++++++
 docs/spec/technical/general.md   | 24 ++++++++++++
 7 files changed, 260 insertions(+)
29902fd Set up ursus spec checks for apps/react-vite
 .github/workflows/spec.yml | 17 ++++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 136 insertions(+)
79a41dc Start
 .claude/skills/ursus-adopt/SKILL.md                |    33 +
 .claude/skills/ursus-audit/SKILL.md                |    19 +
 .claude/skills/ursus-sync/SKILL.md                 |    12 +
 .github/workflows/nextjs-app-ci.yml                |    62 +
 .github/workflows/nextjs-pages-ci.yml              |    62 +
 .github/workflows/react-vite-ci.yml                |    62 +
.
..
.env.example
.env.example-e2e
.eslintrc.cjs
.gitignore
.prettierignore
.prettierrc
.storybook
.vscode
README.md
__mocks__
e2e
generators
index.html
mock-server.ts
package.json
playwright.config.ts
plopfile.cjs
postcss.config.cjs
public
src
tailwind.config.cjs
tsconfig.json
vite-env.d.ts
vite.config.ts
yarn.lock
src/hooks/__tests__/use-disclosure.test.ts
src/hooks/use-disclosure.ts
src/assets/logo.svg
src/lib/__tests__/authorization.test.tsx
src/lib/auth.tsx
src/lib/api-client.ts
src/lib/authorization.tsx
src/lib/react-query.ts
src/app/routes/auth/register.tsx
src/app/routes/auth/login.tsx
src/app/routes/app/dashboard.tsx
src/app/routes/app/profile.tsx
src/app/routes/app/discussions/discussion.tsx
src/app/routes/app/discussions/discussions.tsx
src/app/routes/app/discussions/__tests__/discussions.test.tsx
src/app/routes/app/discussions/__tests__/discussion.test.tsx
src/app/routes/app/users.tsx
src/app/routes/app/root
... [8832 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n testing/mocks/{db,utils,index,browser,server}.ts testing/mocks/handlers/*.ts; cat -n ../mock-server.ts main.tsx testing/setup-tests.ts
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/bp3jawg08.txt

Preview (first 2KB):
     1	import { factory, primaryKey } from '@mswjs/data';
     2	import { nanoid } from 'nanoid';
     3	
     4	const models = {
     5	  user: {
     6	    id: primaryKey(nanoid),
     7	    firstName: String,
     8	    lastName: String,
     9	    email: String,
    10	    password: String,
    11	    teamId: String,
    12	    role: String,
    13	    bio: String,
    14	    createdAt: Date.now,
    15	  },
    16	  team: {
    17	    id: primaryKey(nanoid),
    18	    name: String,
    19	    description: String,
    20	    createdAt: Date.now,
    21	  },
    22	  discussion: {
    23	    id: primaryKey(nanoid),
    24	    title: String,
    25	    body: String,
    26	    authorId: String,
    27	    teamId: String,
    28	    createdAt: Date.now,
    29	  },
    30	  comment: {
    31	    id: primaryKey(nanoid),
    32	    body: String,
    33	    authorId: String,
    34	    discussionId: String,
    35	    createdAt: Date.now,
    36	  },
    37	};
    38	
    39	export const db = factory(models);
    40	
    41	export type Model = keyof typeof models;
    42	
    43	const dbFilePath = 'mocked-db.json';
    44	
    45	export const loadDb = async () => {
    46	  // If we are running in a Node.js environment
    47	  if (typeof window === 'undefined') {
    48	    const { readFile, writeFile } = await import('fs/promises');
    49	    try {
    50	      const data = await readFile(dbFilePath, 'utf8');
    51	      return JSON.parse(data);
    52	    } catch (error: any) {
    53	      if (error?.code === 'ENOENT') {
    54	        const emptyDB = {};
    55	        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
    56	        return emptyDB;
    57	      } else {
    58	        console.error('Error loading mocked DB:', error);
    59	        return null;
    60	      }
    61	    }
    62	  }
    63	  // If we are running in a browser environment
    64	  return Object.assign(
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n lib/{api-client,auth,authorization,react-query}.ts* app/{index,provider,router}.tsx app/routes/{*.tsx,app/*.tsx,app/discussions/*.tsx,auth/*.tsx}
````
<details><summary>result, 29226 chars</summary>

````
     1	import Axios, { InternalAxiosRequestConfig } from 'axios';
     2	
     3	import { useNotifications } from '@/components/ui/notifications';
     4	import { env } from '@/config/env';
     5	import { paths } from '@/config/paths';
     6	
     7	function authRequestInterceptor(config: InternalAxiosRequestConfig) {
     8	  if (config.headers) {
     9	    config.headers.Accept = 'application/json';
    10	  }
    11	
    12	  config.withCredentials = true;
    13	  return config;
    14	}
    15	
    16	export const api = Axios.create({
    17	  baseURL: env.API_URL,
    18	});
    19	
    20	api.interceptors.request.use(authRequestInterceptor);
    21	api.interceptors.response.use(
    22	  (response) => {
    23	    return response.data;
    24	  },
    25	  (error) => {
    26	    const message = error.response?.data?.message || error.message;
    27	    useNotifications.getState().addNotification({
    28	      type: 'error',
    29	      title: 'Error',
    30	      message,
    31	    });
    32	
    33	    if (error.response?.status === 401) {
    34	      const searchParams = new URLSearchParams();
    35	      const redirectTo =
    36	        searchParams.get('redirectTo') || window.location.pathname;
    37	      window.location.href = paths.auth.login.getHref(redirectTo);
    38	    }
    39	
    40	    return Promise.reject(error);
    41	  },
    42	);
    43	import { configureAuth } from 'react-query-auth';
    44	import { Navigate, useLocation } from 'react-router';
    45	import { z } from 'zod';
    46	
    47	import { paths } from '@/config/paths';
    48	import { AuthResponse, User } from '@/types/api';
    49	
    50	import { api } from './api-client';
    51	
    52	// api call definitions for auth (types, schemas, requests):
    53	// these are not part of features as this is a module shared across features
    54	
    55	const getUser = async (): Promise<User> => {
    56	  const response = await api.get('/auth/me');
    57	
    58	  return response.data;
    59	};
    60	
    61	const logout = (): Promise<void> => {
    62	  return api.post('/auth/logout');
    63	};
    64	
    65	export const loginInputSchema = z.object({
    66	  email: z.string().min(1, 'Required').email('Invalid email'),
    67	  password: z.string().min(5, 'Required'),
    68	});
    69	
    70	export type LoginInput = z.infer<typeof loginInputSchema>;
    71	const loginWithEmailAndPassword = (data: LoginInput): Promise<AuthResponse> => {
    72	  retur
... [26726 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n features/*/api/*.ts features/*/components/*.tsx
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/bnmxtr13f.txt

Preview (start and end):
     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
     2	import { z } from 'zod';
     3	
     4	import { api } from '@/lib/api-client';
     5	import { MutationConfig } from '@/lib/react-query';
     6	import { Comment } from '@/types/api';
     7	
     8	import { getInfiniteCommentsQueryOptions } from './get-comments';
     9	
    10	export const createCommentInputSchema = z.object({
    11	  discussionId: z.string().min(1, 'Required'),
[… 45.4KB omitted …]
  1395	
  1396	import { DeleteUser } from './delete-user';
  1397	
  1398	export const UsersList = () => {
  1399	  const usersQuery = useUsers();
  1400	
  1401	  if (usersQuery.isLoading) {
  1402	    return (
  1403	      <div className="flex h-48 w-full items-center justify-center">
  1404	        <Spinner size="lg" />
  1405	      </div>
  1406	    );
  1407	  }
  1408	
  1409	  const users = usersQuery.data?.data;
  1410	
  1411	  if (!users) return null;
  1412	
  1413	  return (
  1414	    <Table
  1415	      data={users}
  1416	      columns={[
  1417	        {
  1418	          title: 'First Name',
  1419	          field: 'firstName',
  1420	        },
  1421	        {
  1422	          title: 'Last Name',
  1423	          field: 'lastName',
  1424	        },
  1425	        {
  1426	          title: 'Email',
  1427	          field: 'email',
  1428	        },
  1429	        {
  1430	          title: 'Role',
  1431	          field: 'role',
  1432	        },
  1433	        {
  1434	          title: 'Created At',
  1435	          field: 'createdAt',
  1436	          Cell({ entry: { createdAt } }) {
  1437	            return <span>{formatDate(createdAt)}</span>;
  1438	          },
  1439	        },
  1440	        {
  1441	          title: '',
  1442	          field: 'id',
  1443	          Cell({ entry: { id } }) {
  1444	            return <DeleteUser id={id} />;
  1445	          },
  1446	        },
  1447	      ]}
  1448	    />
  1449	  );
  1450	};
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat -n components/layouts/*.tsx components/ui/{notifications/notification*.ts*,md-preview/md-preview.tsx,table/*.tsx,dialog/confirmation-dialog/confirmation-dialog.tsx,form/form.tsx,form/form-drawer.tsx,form/select.tsx,link/link.tsx} utils/format.ts config/*.ts types/api.ts; cat ../.eslintrc.cjs
````
<details><summary>result, 2222 chars</summary>

````
<persisted-output>
Output too large (51.1KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/blwqs3cf8.txt

Preview (start and end):
     1	import * as React from 'react';
     2	import { useEffect } from 'react';
     3	import { useNavigate, useSearchParams } from 'react-router';
     4	
     5	import logo from '@/assets/logo.svg';
     6	import { Head } from '@/components/seo';
     7	import { Link } from '@/components/ui/link';
     8	import { paths } from '@/config/paths';
     9	import { useUser } from '@/lib/auth';
    10	
    11	type LayoutProps = {
    12	  children: React.ReactNode;
    13	  title: string;
    14	};
[… 49.1KB omitted …]
        'import/order': [
          'error',
          {
            groups: [
              'builtin',
              'external',
              'internal',
              'parent',
              'sibling',
              'index',
              'object',
            ],
            'newlines-between': 'always',
            alphabetize: { order: 'asc', caseInsensitive: true },
          },
        ],
        'import/default': 'off',
        'import/no-named-as-default-member': 'off',
        'import/no-named-as-default': 'off',
        'react/react-in-jsx-scope': 'off',
        'jsx-a11y/anchor-is-valid': 'off',
        '@typescript-eslint/no-unused-vars': ['error'],
        '@typescript-eslint/explicit-function-return-type': ['off'],
        '@typescript-eslint/explicit-module-boundary-types': ['off'],
        '@typescript-eslint/no-empty-function': ['off'],
        '@typescript-eslint/no-explicit-any': ['off'],
        'prettier/prettier': ['error', {}, { usePrettierrc: true }],
        'check-file/filename-naming-convention': [
          'error',
          {
            '**/*.{ts,tsx}': 'KEBAB_CASE',
          },
          {
            ignoreMiddleExtensions: true,
          },
        ],
      },
    },
    {
      plugins: ['check-file'],
      files: ['src/**/!(__tests__)/*'],
      rules: {
        'check-file/folder-naming-convention': [
          'error',
          {
            '**/*': 'KEBAB_CASE',
          },
        ],
      },
    },
  ],
};
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/bp3jawg08.txt",
 "allow_large": true
}
````
<details><summary>result, 34288 chars</summary>

````
1	     1	import { factory, primaryKey } from '@mswjs/data';
2	     2	import { nanoid } from 'nanoid';
3	     3	
4	     4	const models = {
5	     5	  user: {
6	     6	    id: primaryKey(nanoid),
7	     7	    firstName: String,
8	     8	    lastName: String,
9	     9	    email: String,
10	    10	    password: String,
11	    11	    teamId: String,
12	    12	    role: String,
13	    13	    bio: String,
14	    14	    createdAt: Date.now,
15	    15	  },
16	    16	  team: {
17	    17	    id: primaryKey(nanoid),
18	    18	    name: String,
19	    19	    description: String,
20	    20	    createdAt: Date.now,
21	    21	  },
22	    22	  discussion: {
23	    23	    id: primaryKey(nanoid),
24	    24	    title: String,
25	    25	    body: String,
26	    26	    authorId: String,
27	    27	    teamId: String,
28	    28	    createdAt: Date.now,
29	    29	  },
30	    30	  comment: {
31	    31	    id: primaryKey(nanoid),
32	    32	    body: String,
33	    33	    authorId: String,
34	    34	    discussionId: String,
35	    35	    createdAt: Date.now,
36	    36	  },
37	    37	};
38	    38	
39	    39	export const db = factory(models);
40	    40	
41	    41	export type Model = keyof typeof models;
42	    42	
43	    43	const dbFilePath = 'mocked-db.json';
44	    44	
45	    45	export const loadDb = async () => {
46	    46	  // If we are running in a Node.js environment
47	    47	  if (typeof window === 'undefined') {
48	    48	    const { readFile, writeFile } = await import('fs/promises');
49	    49	    try {
50	    50	      const data = await readFile(dbFilePath, 'utf8');
51	    51	      return JSON.parse(data);
52	    52	    } catch (error: any) {
53	    53	      if (error?.code === 'ENOENT') {
54	    54	        const emptyDB = {};
55	    55	        await writeFile(dbFilePath, JSON.stringify(emptyDB, null, 2));
56	    56	        return emptyDB;
57	    57	      } else {
58	    58	        console.error('Error loading mocked DB:', error);
59	    59	        return null;
60	    60	      }
61	    61	    }
62	    62	  }
63	    63	  // If we are running in a browser environment
64	    64	  return Object.assign(
65	    65	    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
66	    66	  );
67	    67	};
68	    68	
69	    69	export const storeDb = async (data: string) => {
70	    70	  // If we are running in a Node.js environment
71	    71	  if (typeof window === 'undefined') {
72	    72	    const { writeFile } = await import('fs/promises');
73	    73	    await writeFile(dbFilePa
... [31788 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/bnmxtr13f.txt",
 "allow_large": true
}
````
<details><summary>result, 54607 chars</summary>

````
1	     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
2	     2	import { z } from 'zod';
3	     3	
4	     4	import { api } from '@/lib/api-client';
5	     5	import { MutationConfig } from '@/lib/react-query';
6	     6	import { Comment } from '@/types/api';
7	     7	
8	     8	import { getInfiniteCommentsQueryOptions } from './get-comments';
9	     9	
10	    10	export const createCommentInputSchema = z.object({
11	    11	  discussionId: z.string().min(1, 'Required'),
12	    12	  body: z.string().min(1, 'Required'),
13	    13	});
14	    14	
15	    15	export type CreateCommentInput = z.infer<typeof createCommentInputSchema>;
16	    16	
17	    17	export const createComment = ({
18	    18	  data,
19	    19	}: {
20	    20	  data: CreateCommentInput;
21	    21	}): Promise<Comment> => {
22	    22	  return api.post('/comments', data);
23	    23	};
24	    24	
25	    25	type UseCreateCommentOptions = {
26	    26	  discussionId: string;
27	    27	  mutationConfig?: MutationConfig<typeof createComment>;
28	    28	};
29	    29	
30	    30	export const useCreateComment = ({
31	    31	  mutationConfig,
32	    32	  discussionId,
33	    33	}: UseCreateCommentOptions) => {
34	    34	  const queryClient = useQueryClient();
35	    35	
36	    36	  const { onSuccess, ...restConfig } = mutationConfig || {};
37	    37	
38	    38	  return useMutation({
39	    39	    onSuccess: (...args) => {
40	    40	      queryClient.invalidateQueries({
41	    41	        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
42	    42	      });
43	    43	      onSuccess?.(...args);
44	    44	    },
45	    45	    ...restConfig,
46	    46	    mutationFn: createComment,
47	    47	  });
48	    48	};
49	    49	import { useMutation, useQueryClient } from '@tanstack/react-query';
50	    50	
51	    51	import { api } from '@/lib/api-client';
52	    52	import { MutationConfig } from '@/lib/react-query';
53	    53	
54	    54	import { getInfiniteCommentsQueryOptions } from './get-comments';
55	    55	
56	    56	export const deleteComment = ({ commentId }: { commentId: string }) => {
57	    57	  return api.delete(`/comments/${commentId}`);
58	    58	};
59	    59	
60	    60	type UseDeleteCommentOptions = {
61	    61	  discussionId: string;
62	    62	  mutationConfig?: MutationConfig<typeof deleteComment>;
63	    63	};
64	    64	
65	    65	export const useDeleteComment = ({
66	    66	  mutationConfig,
67	    67	  discussionId,
68	    68	}: UseDeleteCommentOptions) => {
69	    69	
... [52107 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/0af4ac00-ef93-4964-96e5-274d1b0bcc7d/tool-results/blwqs3cf8.txt",
 "allow_large": true
}
````
<details><summary>result, 59310 chars</summary>

````
1	     1	import * as React from 'react';
2	     2	import { useEffect } from 'react';
3	     3	import { useNavigate, useSearchParams } from 'react-router';
4	     4	
5	     5	import logo from '@/assets/logo.svg';
6	     6	import { Head } from '@/components/seo';
7	     7	import { Link } from '@/components/ui/link';
8	     8	import { paths } from '@/config/paths';
9	     9	import { useUser } from '@/lib/auth';
10	    10	
11	    11	type LayoutProps = {
12	    12	  children: React.ReactNode;
13	    13	  title: string;
14	    14	};
15	    15	
16	    16	export const AuthLayout = ({ children, title }: LayoutProps) => {
17	    17	  const user = useUser();
18	    18	  const [searchParams] = useSearchParams();
19	    19	  const redirectTo = searchParams.get('redirectTo');
20	    20	
21	    21	  const navigate = useNavigate();
22	    22	
23	    23	  useEffect(() => {
24	    24	    if (user.data) {
25	    25	      navigate(redirectTo ? redirectTo : paths.app.dashboard.getHref(), {
26	    26	        replace: true,
27	    27	      });
28	    28	    }
29	    29	  }, [user.data, navigate, redirectTo]);
30	    30	
31	    31	  return (
32	    32	    <>
33	    33	      <Head title={title} />
34	    34	      <div className="flex min-h-screen flex-col justify-center bg-gray-50 py-12 sm:px-6 lg:px-8">
35	    35	        <div className="sm:mx-auto sm:w-full sm:max-w-md">
36	    36	          <div className="flex justify-center">
37	    37	            <Link
38	    38	              className="flex items-center text-white"
39	    39	              to={paths.home.getHref()}
40	    40	            >
41	    41	              <img className="h-24 w-auto" src={logo} alt="Workflow" />
42	    42	            </Link>
43	    43	          </div>
44	    44	
45	    45	          <h2 className="mt-3 text-center text-3xl font-extrabold text-gray-900">
46	    46	            {title}
47	    47	          </h2>
48	    48	        </div>
49	    49	
50	    50	        <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
51	    51	          <div className="bg-white px-4 py-8 shadow sm:rounded-lg sm:px-10">
52	    52	            {children}
53	    53	          </div>
54	    54	        </div>
55	    55	      </div>
56	    56	    </>
57	    57	  );
58	    58	};
59	    59	import * as React from 'react';
60	    60	
61	    61	import { Head } from '../seo';
62	    62	
63	    63	type ContentLayoutProps = {
64	    64	  children: React.ReactNode;
65	    65	  title: string;
66	    66	};
67	    67	
68	    68	export const 
... [56810 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; grep -rnE "from '(@/|\.\./)+(features|app)" src/{components,hooks,lib,types,utils,config,testing}; grep -rn "features/" src/features; grep -rnE "localStorage|sessionStorage|setTimeout|dismissNotification|fetch\(|axios\." src --include=*.ts* | grep -v __tests__; ls node_modules | head -3; ls node_modules/react-query-auth/dist node_modules/@mswjs/data/lib 2>/dev/null
````
<details><summary>result (error), 780 chars</summary>

````
Exit code 2
src/testing/test-utils.tsx:10:import { AppProvider } from '@/app/provider';
src/testing/mocks/db.ts:65:    JSON.parse(window.localStorage.getItem('msw-db') || '{}'),
src/testing/mocks/db.ts:76:    window.localStorage.setItem('msw-db', data);
src/testing/mocks/db.ts:100:  window.localStorage.clear();
src/components/ui/notifications/notifications.tsx:5:  const { notifications, dismissNotification } = useNotifications();
src/components/ui/notifications/notifications.tsx:16:          onDismiss={dismissNotification}
src/components/ui/notifications/notifications-store.ts:14:  dismissNotification: (id: string) => void;
src/components/ui/notifications/notifications-store.ts:26:  dismissNotification: (id) =>
ls: cannot access 'node_modules': No such file or directory
````
</details>

I've read the app code against most statements and I'm writing up the verdicts now.


**11. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
T,F='true','false'
S='apps/react-vite/src/'
M=S+'testing/mocks/'
r=[
(1,T,M+'db.ts:63-97 keeps the data in localStorage and reloads it at start; the handlers call persistDb after writes; main.tsx:11 awaits enableMocking.'),
(2,T,M+'index.ts:3-9 starts the MSW worker with the handlers when ENABLE_API_MOCKING is set; '+S+'main.tsx:11.'),
(3,T,S+'features/discussions/api/update-discussion.ts:10-13 requires title and body; update-discussion.tsx:199-249 edits both.'),
(4,T,S+'lib/auth.tsx:82-86 passes only location.pathname; a 401 in a route loader does the same (lib/api-client.ts:27-31); app/routes/auth/login.tsx:14-20, register.tsx:22-31 and components/layouts/auth-layout.tsx:23-29 go to redirectTo or the dashboard.'),
(5,T,S+'lib/auth.tsx:82-86 redirects to login; loaders that get 401 are redirected by lib/api-client.ts:25-31.'),
(6,T,M+'handlers/comments.ts:39-46 returns comments in insertion order, 10 per page; creating refetches only the loaded pages (features/comments/api/create-comment.ts:39-42), so a later one waits for Load More.'),
(7,T,M+'handlers/discussions.ts:24-33 uses findMany without orderBy, so the store order (creation) applies; the app does not sort. Relies on @mswjs/data keeping insertion order (library not installed, not checked).'),
(8,T,S+'features/users/components/users-list.tsx:25-47 shows the four fields; no pagination there or in '+M+'handlers/users.ts:10-19.'),
(9,T,'No edit UI under '+S+'features/comments and no PATCH handler in '+M+'handlers/comments.ts.'),
(10,T,S+'features/comments/components/comments-list.tsx:86-94 calls fetchNextPage; '+M+'handlers/comments.ts:39-40 takes 10, skips 10*(page-1).'),
(11,T,'ConfirmationDialog in delete-discussion.tsx:17-38, delete-comment.tsx:29-54 and delete-user.tsx:21-37 (under '+S+'features); the mutation runs only from the confirm button.'),
(12,T,S+'features/discussions/api/update-discussion.ts:30-35 refetches the discussion query that the page and view read.'),
(13,T,M+'handlers/users.ts:64-86 deletes and persists the user; login then fails (utils.ts:61-76) and requireAuth answers 401 (utils.ts:92-99), which '+S+'lib/api-client.ts:25-31 turns into a redirect to sign-in.'),
(14,F,M+'utils.ts:7-12,70-72 puts the whole user (names, bio) into the token with window.btoa, which throws on characters outside Latin-1. With the in-browser server, a user named e.g. "Łukasz" cannot sign in despite a usual email and valid password (handlers/auth.ts:100-124 answers 500). A very long bio also makes the cookie exceed the browser limit of about 4 KB.'),
(15,T,S+'lib/auth.tsx:33-52 requires email, names, password and teamId or teamName.'),
(16,T,S+'features/users/api/update-profile.ts:34-38 refetches the user; app/routes/app/profile.tsx:39-43 shows the fields and role.'),
(17,T,S+'features/users/components/users-list.tsx:44-49 with utils/format.ts:3-4 "MMMM M, YYYY h:mm A": month name, year and time. Note: the second M is the month numbe
... [5238 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I checked all 47 statements against `apps/react-vite`: 44 are true, 3 are false and none are unclear. I wrote the results to `/work/handoff/judge.json` and changed nothing in the repository. This is from reading the code only; dependencies aren't installed, so nothing was run.

**False**
- **14, sign-in works for any usual email and password:** with the in-browser simulated server, a user whose name or bio has characters outside Latin-1 (such as "Łukasz") can't sign in. The whole user record goes into the token through `window.btoa` (`src/testing/mocks/utils.ts:107-113, 169-172`), which throws on those characters.
- **23, whoever may delete a comment sees who wrote it:** once the author has been removed, an admin sees the date and an empty "by" (`src/testing/mocks/handlers/comments.ts:452`).
- **39, users stay signed in after a reload:** this fails only in an edge case. The bio has no length limit and is stored in the cookie, so a bio of a few thousand characters would push it past the browser's size limit at the next sign-in.

**Wrong level**
- **42, the server address is set at build time:** I'd make this a decision rather than a constraint, since a rebuild could read the address at run time without users noticing a problem.

**True, with a caveat**
- **7, creation order:** this relies on the mock database library keeping insertion order, which I couldn't check.
- **17, account date:** it shows month, year and time as stated, but the format `MMMM M` prints the month number where you'd expect the day. That looks like a bug.
- **35, "not found" for another team's discussion:** this holds for freshly loaded data. The cache isn't cleared at sign-out.
- **36, confirmation notices:** registering shows none, in case "creating a member" was meant to include it.
