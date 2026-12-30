# 0-2 / judge


**1. Bash** 
````
cd /work/bulletproof-react; cat docs/spec/README.md; find docs/spec -type f; cat docs/spec/product/*.md docs/spec/technical/general.md docs/spec/technical/stand-in-server.md; cd apps/react-vite/src; find . -type f | grep -v stories | sort
````
<details><summary>result, 17600 chars</summary>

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
... [15100 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in testing/mocks/{utils,db,handlers/*,index,server,browser}.ts; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 28514 chars</summary>

````
=== testing/mocks/utils.ts
     1	import Cookies from 'js-cookie';
     2	import { delay } from 'msw';
     3	
     4	import { db } from './db';
     5	
     6	export const encode = (obj: any) => {
     7	  const btoa =
     8	    typeof window === 'undefined'
     9	      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
    10	      : window.btoa;
    11	  return btoa(JSON.stringify(obj));
    12	};
    13	
    14	export const decode = (str: string) => {
    15	  const atob =
    16	    typeof window === 'undefined'
    17	      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
    18	      : window.atob;
    19	  return JSON.parse(atob(str));
    20	};
    21	
    22	export const hash = (str: string) => {
    23	  let hash = 5381,
    24	    i = str.length;
    25	
    26	  while (i) {
    27	    hash = (hash * 33) ^ str.charCodeAt(--i);
    28	  }
    29	  return String(hash >>> 0);
    30	};
    31	
    32	export const networkDelay = () => {
    33	  const delayTime = import.meta.env.TEST
    34	    ? 200
    35	    : Math.floor(Math.random() * 700) + 300;
    36	  return delay(delayTime);
    37	};
    38	
    39	const omit = <T extends object>(obj: T, keys: string[]): T => {
    40	  const result = {} as T;
    41	  for (const key in obj) {
    42	    if (!keys.includes(key)) {
    43	      result[key] = obj[key];
    44	    }
    45	  }
    46	
    47	  return result;
    48	};
    49	
    50	export const sanitizeUser = <O extends object>(user: O) =>
    51	  omit<O>(user, ['password', 'iat']);
    52	
    53	export function authenticate({
    54	  email,
    55	  password,
    56	}: {
    57	  email: string;
    58	  password: string;
    59	}) {
    60	  const user = db.user.findFirst({
    61	    where: {
    62	      email: {
    63	        equals: email,
    64	      },
    65	    },
    66	  });
    67	
    68	  if (user?.password === hash(password)) {
    69	    const sanitizedUser = sanitizeUser(user);
    70	    const encodedToken = encode(sanitizedUser);
    71	    return { user: sanitizedUser, jwt: encodedToken };
    72	  }
    73	
    74	  const error = new Error('Invalid username or password');
    75	  throw error;
    76	}
    77	
    78	export const AUTH_COOKIE = `bulletproof_react_app_token`;
    79	
    80	export function requireAuth(cookies: Record<string, string>) {
    81	  try {
    82	    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    83	    if (!encodedToken) {
    8
... [26014 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in lib/{api-client,auth,authorization,react-query}* config/*.ts app/{index,provider,router}.tsx app/routes/{landing.tsx,app/*.tsx,auth/*.tsx} components/layouts/{dashboard,auth,content}-layout.tsx components/ui/notifications/*.ts* components/ui/md-preview/md-preview.tsx components/errors/main.tsx; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (46.9KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/bk7f98b05.txt

Preview (start and end):
=== lib/api-client.ts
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
[… 45KB omitted …]
    13	        <Notification
    14	          key={notification.id}
    15	          notification={notification}
    16	          onDismiss={dismissNotification}
    17	        />
    18	      ))}
    19	    </div>
    20	  );
    21	};
=== components/ui/md-preview/md-preview.tsx
     1	import createDOMPurify from 'dompurify';
     2	import { parse } from 'marked';
     3	
     4	const DOMPurify = createDOMPurify(window);
     5	
     6	export type MDPreviewProps = {
     7	  value: string;
     8	};
     9	
    10	export const MDPreview = ({ value = '' }: MDPreviewProps) => {
    11	  return (
    12	    <div
    13	      className="prose prose-slate w-full p-2"
    14	      dangerouslySetInnerHTML={{
    15	        __html: DOMPurify.sanitize(parse(value) as string),
    16	      }}
    17	    />
    18	  );
    19	};
=== components/errors/main.tsx
     1	import { Button } from '../ui/button';
     2	
     3	export const MainErrorFallback = () => {
     4	  return (
     5	    <div
     6	      className="flex h-screen w-screen flex-col items-center justify-center text-red-500"
     7	      role="alert"
     8	    >
     9	      <h2 className="text-lg font-semibold">Ooops, something went wrong :( </h2>
    10	      <Button
    11	        className="mt-4"
    12	        onClick={() => window.location.assign(window.location.origin)}
    13	      >
    14	        Refresh
    15	      </Button>
    16	    </div>
    17	  );
    18	};
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/*/*/*.ts* components/ui/{dialog,table,drawer}/{*.tsx,*/*.tsx} utils/format.ts types/api.ts main.tsx; do echo "=== $f"; cat -n $f; done; cd ..; ls -a; cat package.json vite.config.ts index.html .env*; cat mock-server.ts tailwind.config.*
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (93.8KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/b0ndjpdpm.txt

Preview (start and end):
=== features/auth/components/login-form.tsx
     1	import { Link, useSearchParams } from 'react-router';
     2	
     3	import { Button } from '@/components/ui/button';
     4	import { Form, Input } from '@/components/ui/form';
     5	import { paths } from '@/config/paths';
     6	import { useLogin, loginInputSchema } from '@/lib/auth';
     7	
     8	type LoginFormProps = {
     9	  onSuccess: () => void;
    10	};
    11	
    12	export const LoginForm = ({ onSuccess }: LoginFormProps) => {
[… 91.9KB omitted …]
        },
        secondary: {
          DEFAULT: 'hsl(var(--secondary))',
          foreground: 'hsl(var(--secondary-foreground))',
        },
        destructive: {
          DEFAULT: 'hsl(var(--destructive))',
          foreground: 'hsl(var(--destructive-foreground))',
        },
        muted: {
          DEFAULT: 'hsl(var(--muted))',
          foreground: 'hsl(var(--muted-foreground))',
        },
        accent: {
          DEFAULT: 'hsl(var(--accent))',
          foreground: 'hsl(var(--accent-foreground))',
        },
        popover: {
          DEFAULT: 'hsl(var(--popover))',
          foreground: 'hsl(var(--popover-foreground))',
        },
        card: {
          DEFAULT: 'hsl(var(--card))',
          foreground: 'hsl(var(--card-foreground))',
        },
      },
      borderRadius: {
        lg: 'var(--radius)',
        md: 'calc(var(--radius) - 2px)',
        sm: 'calc(var(--radius) - 4px)',
      },
      keyframes: {
        'accordion-down': {
          from: { height: '0' },
          to: { height: 'var(--radix-accordion-content-height)' },
        },
        'accordion-up': {
          from: { height: 'var(--radix-accordion-content-height)' },
          to: { height: '0' },
        },
      },
      animation: {
        'accordion-down': 'accordion-down 0.2s ease-out',
        'accordion-up': 'accordion-up 0.2s ease-out',
      },
    },
  },
  plugins: [require('tailwindcss-animate'), require('@tailwindcss/typography')],
};
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/bk7f98b05.txt"
}
````
<details><summary>result, 53744 chars</summary>

````
1	=== lib/api-client.ts
2	     1	import Axios, { InternalAxiosRequestConfig } from 'axios';
3	     2	
4	     3	import { useNotifications } from '@/components/ui/notifications';
5	     4	import { env } from '@/config/env';
6	     5	import { paths } from '@/config/paths';
7	     6	
8	     7	function authRequestInterceptor(config: InternalAxiosRequestConfig) {
9	     8	  if (config.headers) {
10	     9	    config.headers.Accept = 'application/json';
11	    10	  }
12	    11	
13	    12	  config.withCredentials = true;
14	    13	  return config;
15	    14	}
16	    15	
17	    16	export const api = Axios.create({
18	    17	  baseURL: env.API_URL,
19	    18	});
20	    19	
21	    20	api.interceptors.request.use(authRequestInterceptor);
22	    21	api.interceptors.response.use(
23	    22	  (response) => {
24	    23	    return response.data;
25	    24	  },
26	    25	  (error) => {
27	    26	    const message = error.response?.data?.message || error.message;
28	    27	    useNotifications.getState().addNotification({
29	    28	      type: 'error',
30	    29	      title: 'Error',
31	    30	      message,
32	    31	    });
33	    32	
34	    33	    if (error.response?.status === 401) {
35	    34	      const searchParams = new URLSearchParams();
36	    35	      const redirectTo =
37	    36	        searchParams.get('redirectTo') || window.location.pathname;
38	    37	      window.location.href = paths.auth.login.getHref(redirectTo);
39	    38	    }
40	    39	
41	    40	    return Promise.reject(error);
42	    41	  },
43	    42	);
44	=== lib/auth.tsx
45	     1	import { configureAuth } from 'react-query-auth';
46	     2	import { Navigate, useLocation } from 'react-router';
47	     3	import { z } from 'zod';
48	     4	
49	     5	import { paths } from '@/config/paths';
50	     6	import { AuthResponse, User } from '@/types/api';
51	     7	
52	     8	import { api } from './api-client';
53	     9	
54	    10	// api call definitions for auth (types, schemas, requests):
55	    11	// these are not part of features as this is a module shared across features
56	    12	
57	    13	const getUser = async (): Promise<User> => {
58	    14	  const response = await api.get('/auth/me');
59	    15	
60	    16	  return response.data;
61	    17	};
62	    18	
63	    19	const logout = (): Promise<void> => {
64	    20	  return api.post('/auth/logout');
65	    21	};
66	    22	
67	    23	export const loginInputSchema = z.object({
68	    24	  email: z.string().min(1, 'Required').email('Invalid email'),
69	
... [51244 more characters]
````
</details>

**6. Bash** 
````
head -c 29000 /root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/b0ndjpdpm.txt
````
<details><summary>result, 28997 chars</summary>

````
=== features/auth/components/login-form.tsx
     1	import { Link, useSearchParams } from 'react-router';
     2	
     3	import { Button } from '@/components/ui/button';
     4	import { Form, Input } from '@/components/ui/form';
     5	import { paths } from '@/config/paths';
     6	import { useLogin, loginInputSchema } from '@/lib/auth';
     7	
     8	type LoginFormProps = {
     9	  onSuccess: () => void;
    10	};
    11	
    12	export const LoginForm = ({ onSuccess }: LoginFormProps) => {
    13	  const login = useLogin({
    14	    onSuccess,
    15	  });
    16	  const [searchParams] = useSearchParams();
    17	  const redirectTo = searchParams.get('redirectTo');
    18	
    19	  return (
    20	    <div>
    21	      <Form
    22	        onSubmit={(values) => {
    23	          login.mutate(values);
    24	        }}
    25	        schema={loginInputSchema}
    26	      >
    27	        {({ register, formState }) => (
    28	          <>
    29	            <Input
    30	              type="email"
    31	              label="Email Address"
    32	              error={formState.errors['email']}
    33	              registration={register('email')}
    34	            />
    35	            <Input
    36	              type="password"
    37	              label="Password"
    38	              error={formState.errors['password']}
    39	              registration={register('password')}
    40	            />
    41	            <div>
    42	              <Button
    43	                isLoading={login.isPending}
    44	                type="submit"
    45	                className="w-full"
    46	              >
    47	                Log in
    48	              </Button>
    49	            </div>
    50	          </>
    51	        )}
    52	      </Form>
    53	      <div className="mt-2 flex items-center justify-end">
    54	        <div className="text-sm">
    55	          <Link
    56	            to={paths.auth.register.getHref(redirectTo)}
    57	            className="font-medium text-blue-600 hover:text-blue-500"
    58	          >
    59	            Register
    60	          </Link>
    61	        </div>
    62	      </div>
    63	    </div>
    64	  );
    65	};
=== features/auth/components/register-form.tsx
     1	import * as React from 'react';
     2	import { Link, useSearchParams } from 'react-router';
     3	
     4	import { Button } from '@/components/ui/button';
     5	import { Form, Input, Select, Label, Switch } from '@/components/ui/form'
... [26497 more characters]
````
</details>

**7. Bash** 
````
head -c 58000 /root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/b0ndjpdpm.txt | tail -c 29000
````
<details><summary>result, 29000 chars</summary>

````
  73	};
=== features/discussions/components/delete-discussion.tsx
     1	import { Trash } from 'lucide-react';
     2	
     3	import { Button } from '@/components/ui/button';
     4	import { ConfirmationDialog } from '@/components/ui/dialog';
     5	import { useNotifications } from '@/components/ui/notifications';
     6	import { Authorization, ROLES } from '@/lib/authorization';
     7	
     8	import { useDeleteDiscussion } from '../api/delete-discussion';
     9	
    10	type DeleteDiscussionProps = {
    11	  id: string;
    12	};
    13	
    14	export const DeleteDiscussion = ({ id }: DeleteDiscussionProps) => {
    15	  const { addNotification } = useNotifications();
    16	  const deleteDiscussionMutation = useDeleteDiscussion({
    17	    mutationConfig: {
    18	      onSuccess: () => {
    19	        addNotification({
    20	          type: 'success',
    21	          title: 'Discussion Deleted',
    22	        });
    23	      },
    24	    },
    25	  });
    26	
    27	  return (
    28	    <Authorization allowedRoles={[ROLES.ADMIN]}>
    29	      <ConfirmationDialog
    30	        icon="danger"
    31	        title="Delete Discussion"
    32	        body="Are you sure you want to delete this discussion?"
    33	        triggerButton={
    34	          <Button variant="destructive" icon={<Trash className="size-4" />}>
    35	            Delete Discussion
    36	          </Button>
    37	        }
    38	        confirmButton={
    39	          <Button
    40	            isLoading={deleteDiscussionMutation.isPending}
    41	            type="button"
    42	            variant="destructive"
    43	            onClick={() =>
    44	              deleteDiscussionMutation.mutate({ discussionId: id })
    45	            }
    46	          >
    47	            Delete Discussion
    48	          </Button>
    49	        }
    50	      />
    51	    </Authorization>
    52	  );
    53	};
=== features/discussions/components/discussion-view.tsx
     1	import { MDPreview } from '@/components/ui/md-preview';
     2	import { Spinner } from '@/components/ui/spinner';
     3	import { formatDate } from '@/utils/format';
     4	
     5	import { useDiscussion } from '../api/get-discussion';
     6	import { UpdateDiscussion } from '../components/update-discussion';
     7	
     8	export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
     9	  const discussionQuery = useDiscussion({
    10	    discussionId,
    11	  });
    12	
    13	  if 
... [26500 more characters]
````
</details>

**8. Bash** 
````
head -c 80000 /root/.claude/projects/-work-bulletproof-react/c631c39f-2e12-4108-ab1f-c38675aaaddc/tool-results/b0ndjpdpm.txt | tail -c 22000
````
<details><summary>result, 21998 chars</summary>

````
alogFooter>
    49	      </DialogContent>
    50	    </Dialog>
    51	  );
    52	};
    53	
    54	test('should handle basic dialog flow', async () => {
    55	  rtlRender(<TestDialog />);
    56	
    57	  expect(screen.queryByText(titleText)).not.toBeInTheDocument();
    58	
    59	  await userEvent.click(screen.getByRole('button', { name: openButtonText }));
    60	
    61	  expect(await screen.findByText(titleText)).toBeInTheDocument();
    62	
    63	  await userEvent.click(screen.getByRole('button', { name: cancelButtonText }));
    64	
    65	  await waitFor(() =>
    66	    expect(screen.queryByText(titleText)).not.toBeInTheDocument(),
    67	  );
    68	});
=== components/ui/dialog/confirmation-dialog/confirmation-dialog.stories.tsx
     1	import { Meta, StoryObj } from '@storybook/react';
     2	
     3	import { Button } from '@/components/ui/button';
     4	
     5	import { ConfirmationDialog } from './confirmation-dialog';
     6	
     7	const meta: Meta<typeof ConfirmationDialog> = {
     8	  component: ConfirmationDialog,
     9	};
    10	
    11	export default meta;
    12	
    13	type Story = StoryObj<typeof ConfirmationDialog>;
    14	
    15	export const Danger: Story = {
    16	  args: {
    17	    icon: 'danger',
    18	    title: 'Confirmation',
    19	    body: 'Hello World',
    20	    confirmButton: <Button className="bg-red-500">Confirm</Button>,
    21	    triggerButton: <Button>Open</Button>,
    22	  },
    23	};
    24	
    25	export const Info: Story = {
    26	  args: {
    27	    icon: 'info',
    28	    title: 'Confirmation',
    29	    body: 'Hello World',
    30	    confirmButton: <Button>Confirm</Button>,
    31	    triggerButton: <Button>Open</Button>,
    32	  },
    33	};
=== components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx
     1	import { CircleAlert, Info } from 'lucide-react';
     2	import * as React from 'react';
     3	import { useEffect } from 'react';
     4	
     5	import { Button } from '@/components/ui/button';
     6	import { useDisclosure } from '@/hooks/use-disclosure';
     7	
     8	import {
     9	  Dialog,
    10	  DialogContent,
    11	  DialogFooter,
    12	  DialogHeader,
    13	  DialogTitle,
    14	  DialogTrigger,
    15	} from '../dialog';
    16	
    17	export type ConfirmationDialogProps = {
    18	  triggerButton: React.ReactElement;
    19	  confirmButton: React.ReactElement;
    20	  title: string;
    21	  body?: string;
    22	  cancelButtonText?: string;
    23	  icon?:
... [19498 more characters]
````
</details>

**9. Bash** 
````
cat src/utils/format.ts src/types/api.ts src/main.tsx src/components/ui/link/link.tsx src/components/ui/form/{form-drawer,form,select}.tsx vite.config.ts index.html mock-server.ts .env.example; ls -a . public; cat vercel.json netlify.toml public/_redirects .env 2>/dev/null; grep -n '"' package.json | head -30; grep -rn "addNotification\|retry\|Cookies\|localStorage" src --include=*.ts* | grep -v "testing/\|stories\|__tests__"
````
<details><summary>result, 14880 chars</summary>

````
import { default as dayjs } from 'dayjs';

export const formatDate = (date: number) =>
  dayjs(date).format('MMMM M, YYYY h:mm A');
// let's imagine this file is autogenerated from the backend
// ideally, we want to keep these api related types in sync
// with the backend instead of manually writing them out

export type BaseEntity = {
  id: string;
  createdAt: number;
};

export type Entity<T> = {
  [K in keyof T]: T[K];
} & BaseEntity;

export type Meta = {
  page: number;
  total: number;
  totalPages: number;
};

export type User = Entity<{
  firstName: string;
  lastName: string;
  email: string;
  role: 'ADMIN' | 'USER';
  teamId: string;
  bio: string;
}>;

export type AuthResponse = {
  jwt: string;
  user: User;
};

export type Team = Entity<{
  name: string;
  description: string;
}>;

export type Discussion = Entity<{
  title: string;
  body: string;
  teamId: string;
  author: User;
}>;

export type Comment = Entity<{
  body: string;
  discussionId: string;
  author: User;
}>;
import * as React from 'react';
import { createRoot } from 'react-dom/client';

import './index.css';
import { App } from './app';
import { enableMocking } from './testing/mocks';

const root = document.getElementById('root');
if (!root) throw new Error('No root element found');

enableMocking().then(() => {
  createRoot(root).render(
    <React.StrictMode>
      <App />
    </React.StrictMode>,
  );
});
import { Link as RouterLink, LinkProps } from 'react-router';

import { cn } from '@/utils/cn';

export const Link = ({ className, children, ...props }: LinkProps) => {
  return (
    <RouterLink
      className={cn('text-slate-600 hover:text-slate-900', className)}
      {...props}
    >
      {children}
    </RouterLink>
  );
};
import * as React from 'react';

import { useDisclosure } from '@/hooks/use-disclosure';

import { Button } from '../button';
import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerFooter,
  DrawerHeader,
  DrawerTrigger,
  DrawerTitle,
} from '../drawer';

type FormDrawerProps = {
  isDone: boolean;
  triggerButton: React.ReactElement;
  submitButton: React.ReactElement;
  title: string;
  children: React.ReactNode;
};

export const FormDrawer = ({
  title,
  children,
  isDone,
  triggerButton,
  submitButton,
}: FormDrawerProps) => {
  const { close, open, isOpen } = useDisclosure();

  React.useEffect(() => {
    if (isDone) {
      close();
    }
  }, [isDone, close]);

  return (
    <Drawer
      open={isOpen}
      onOpenChange={(is
... [12380 more characters]
````
</details>

**10. Bash** 
````
cat node_modules/@mswjs/data/package.json | grep '"version"'; ls node_modules/@mswjs/data/lib/query; cat node_modules/@mswjs/data/lib/query/executeQuery.js; grep -n "delete\b\|delete(\|delete:" -A14 node_modules/@mswjs/data/lib/factory.js | head -90; grep -A20 '"version"\|getAll' node_modules/@mswjs/data/lib/factory.js | grep -n getAll -A6; grep -n "redirect\|location" node_modules/react-query-auth/dist/*.js | head; ls node_modules/react-query-auth/dist; cat node_modules/react-query-auth/dist/index.js
````
<details><summary>result (error), 623 chars</summary>

````
Exit code 1
cat: node_modules/@mswjs/data/package.json: No such file or directory
ls: cannot access 'node_modules/@mswjs/data/lib/query': No such file or directory
cat: node_modules/@mswjs/data/lib/query/executeQuery.js: No such file or directory
grep: node_modules/@mswjs/data/lib/factory.js: No such file or directory
grep: node_modules/@mswjs/data/lib/factory.js: No such file or directory
grep: node_modules/react-query-auth/dist/*.js: No such file or directory
ls: cannot access 'node_modules/react-query-auth/dist': No such file or directory
cat: node_modules/react-query-auth/dist/index.js: No such file or directory
````
</details>

**11. Bash** 
````
cd /; find / -type d \( -path '*@mswjs/data' -o -path '*npm-@mswjs-data*' -o -name react-query-auth \) -not -path /proc 2>/dev/null | head; grep -n -A4 '^"@mswjs/data\|^react-query-auth\|^"@mswjs/data' /work/bulletproof-react/apps/react-vite/yarn.lock; ls /work/bulletproof-react/apps/react-vite/e2e /work/bulletproof-react/apps/react-vite/__mocks__; cat /work/bulletproof-react/apps/react-vite/src/testing/{test-utils.tsx,setup-tests.ts}; cat /work/bulletproof-react/apps/react-vite/src/app/routes/app/discussions/{discussions,discussion}.tsx
````
<details><summary>result, 9000 chars</summary>

````
/usr/local/share/.cache/yarn/v6/npm-react-query-auth-2.4.3-63d0faf866a5844b18c89257f9c17121ac3b682c-integrity/node_modules/react-query-auth
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/extensions
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/model
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/comparators
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/relations
1463:"@mswjs/data@^0.16.1":
1464-  version "0.16.1"
1465-  resolved "https://registry.yarnpkg.com/@mswjs/data/-/data-0.16.1.tgz#ee41b95b8f2e954a07b0eb54154592a2459064d1"
1466-  integrity sha512-VhJvL/VmgAuU9/tDOcKcxHfNd+8nxYntZnrkaQEQPvZZnFwQQR9bzI1FTRROGxCHVoyfv9v84AEkl/7CIw4FAg==
1467-  dependencies:
--
8741:react-query-auth@^2.4.3:
8742-  version "2.4.3"
8743-  resolved "https://registry.yarnpkg.com/react-query-auth/-/react-query-auth-2.4.3.tgz#63d0faf866a5844b18c89257f9c17121ac3b682c"
8744-  integrity sha512-sSDX4OZSyBTvTOItiWEH/SsTfKg7AEAc7qOL1qsxx+vIx5s82VeUyj4W1vNlHY9nFeU1accm1hRW1FVF2TzaiA==
8745-
/work/bulletproof-react/apps/react-vite/__mocks__:
vitest-env.d.ts
zustand.ts

/work/bulletproof-react/apps/react-vite/e2e:
tests
import {
  render as rtlRender,
  screen,
  waitForElementToBeRemoved,
} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Cookies from 'js-cookie';
import { RouterProvider, createMemoryRouter } from 'react-router';

import { AppProvider } from '@/app/provider';

import {
  createDiscussion as generateDiscussion,
  createUser as generateUser,
} from './data-generators';
import 
... [6500 more characters]
````
</details>

Checking a few library behaviours (record order, sign-in handling) before I write the verdicts.


**12. Bash** 
````
C=/usr/local/share/.cache/yarn/v6; D=$C/npm-@mswjs-data-0.16.1-*/node_modules/@mswjs/data/lib; ls $D $D/db $D/query $D/model; cat $D/db/Database.js; cat $D/query/executeQuery.js $D/query/paginateResults.js; grep -n "update\|delete\|findMany" -A6 $D/factory.js | head -150; cat $C/npm-react-query-auth-2.4.3-*/node_modules/react-query-auth/dist/*.{js,mjs} | head -90
````
<details><summary>result, 19669 chars</summary>

````
/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib:
comparators
db
errors
extensions
factory.d.ts
factory.js
glossary.d.ts
glossary.js
index.d.ts
index.js
model
nullable.d.ts
nullable.js
primaryKey.d.ts
primaryKey.js
query
relations
utils

/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/db:
Database.d.ts
Database.js
drop.d.ts
drop.js

/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/model:
createModel.d.ts
createModel.js
defineRelationalProperties.d.ts
defineRelationalProperties.js
generateGraphQLHandlers.d.ts
generateGraphQLHandlers.js
generateRestHandlers.d.ts
generateRestHandlers.js
getDefinition.d.ts
getDefinition.js
parseModelDefinition.d.ts
parseModelDefinition.js
updateEntity.d.ts
updateEntity.js

/usr/local/share/.cache/yarn/v6/npm-@mswjs-data-0.16.1-ee41b95b8f2e954a07b0eb54154592a2459064d1-integrity/node_modules/@mswjs/data/lib/query:
compileQuery.d.ts
compileQuery.js
executeQuery.d.ts
executeQuery.js
getComparatorsForValue.d.ts
getComparatorsForValue.js
paginateResults.d.ts
paginateResults.js
queryTypes.d.ts
queryTypes.js
sortResults.d.ts
sortResults.js
"use strict";
var __assign = (this && this.__assign) || function () {
    __assign = Object.assign || function(t) {
        for (var s, i = 1, n = arguments.length; i < n; i++) {
            s = arguments[i];
            for (var p in s) if (Object.prototype.hasOwnProperty.call(s, p))
                t[p] = s[p];
        }
        return t;
    };
    return __assign.apply(this, arguments);
};
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
exports.__esModule = true;
exports.Database = exports.SERIALIZED_INTERNAL_PROPERTIES_KEY = void 0;
var md5_1 = __importDefault(require("md5"));
var outvariant_1 = require("outvariant");
var strict_event_emitter_1 = require("strict-event-emitter");
var glossary_1 = require("../glossary");
exports.SERIALIZED_INTERNAL_PROPERTIES_KEY = 'SERIALIZED_INTERNAL_PROPERTIES';
var callOrder = 0;
var Database = /** @class */ (function () {
    function Database(dictionary) {
        this.events = new strict_event_emitter_1.Emitter();
        this.models = Object.keys(dictionary).reduce(function (acc, modelName) {
            acc[mod
... [17169 more characters]
````
</details>

**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat src/testing/data-generators.ts; ls e2e/tests; cat e2e/tests/smoke.spec.ts; grep -rn "Unauthorized\|error" src/testing/mocks/utils.ts | head -3; cat src/components/ui/dropdown/dropdown.tsx | head -20; grep -n "teams" -r src/app/routes/auth; git log --oneline | head -5
````
<details><summary>result, 6007 chars</summary>

````
import {
  randCompanyName,
  randUserName,
  randEmail,
  randParagraph,
  randUuid,
  randPassword,
  randCatchPhrase,
} from '@ngneat/falso';

const generateUser = () => ({
  id: randUuid() + Math.random(),
  firstName: randUserName({ withAccents: false }),
  lastName: randUserName({ withAccents: false }),
  email: randEmail(),
  password: randPassword(),
  teamId: randUuid(),
  teamName: randCompanyName(),
  role: 'ADMIN',
  bio: randParagraph(),
  createdAt: Date.now(),
});

export const createUser = <T extends Partial<ReturnType<typeof generateUser>>>(
  overrides?: T,
) => {
  return { ...generateUser(), ...overrides };
};

const generateTeam = () => ({
  id: randUuid(),
  name: randCompanyName(),
  description: randParagraph(),
  createdAt: Date.now(),
});

export const createTeam = <T extends Partial<ReturnType<typeof generateTeam>>>(
  overrides?: T,
) => {
  return { ...generateTeam(), ...overrides };
};

const generateDiscussion = () => ({
  id: randUuid(),
  title: randCatchPhrase(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createDiscussion = <
  T extends Partial<ReturnType<typeof generateDiscussion>>,
>(
  overrides?: T & {
    authorId?: string;
    teamId?: string;
  },
) => {
  return { ...generateDiscussion(), ...overrides };
};

const generateComment = () => ({
  id: randUuid(),
  body: randParagraph(),
  createdAt: Date.now(),
});

export const createComment = <
  T extends Partial<ReturnType<typeof generateComment>>,
>(
  overrides?: T & {
    authorId?: string;
    discussionId?: string;
  },
) => {
  return { ...generateComment(), ...overrides };
};
auth.setup.ts
profile.spec.ts
smoke.spec.ts
import { test, expect } from '@playwright/test';

import {
  createDiscussion,
  createComment,
} from '../../src/testing/data-generators';
test('smoke', async ({ page }) => {
  const discussion = createDiscussion();
  const comment = createComment();

  await page.goto('/');
  await page.getByRole('button', { name: 'Get started' }).click();
  await page.waitForURL('/app');

  // create discussion:
  await page.getByRole('link', { name: 'Discussions' }).click();
  await page.waitForURL('/app/discussions');

  await page.getByRole('button', { name: 'Create Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(discussion.title);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(discussion.body);
  await page.getByRole('button', { name: 'Submit
... [3507 more characters]
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A='apps/react-vite/src/'
M=A+'testing/mocks/'
H=M+'handlers/'
F=A+'features/'
R=A+'app/routes/'
S=[]
def s(n,v,e,level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":level is None}
    if level: d["level"]=level
    S.append(d)
s(1,"true",H+"discussions.ts:42-51 returns findMany without orderBy, 10 per page; @mswjs/data 0.16.1 keeps insertion order, also after an update (Map.set), so oldest first. "+F+"discussions/components/discussions-list.tsx:45-56 shows title and date.")
s(2,"true",A+"components/layouts/dashboard-layout.tsx:97 hides the sidebar below 'sm'; 130-170 show a button (sm:hidden) that opens the navigation in a drawer.")
s(3,"true",H+"teams.ts:9-14 returns all teams without a sign-in check; "+R+"auth/register.tsx:15-34 and "+F+"auth/components/register-form.tsx:77-86 offer their names once 'Join Existing Team' is on.")
s(4,"true",H+"users.ts:85-95 removes the user; "+M+"utils.ts:88-98 then refuses the old cookie and 53-75 refuses the login.")
s(5,"true",R+"landing.tsx:13-18: dashboard if useUser has data, otherwise the sign-in page.")
s(6,"true",A+"components/ui/notifications/notifications-store.ts:17-32 keeps messages in memory with no timer; only the close button dismisses (notification.tsx:37-45).")
s(7,"true",H+"discussions.ts:92-108 answers 404 'Discussion not found' for another team's discussion; the app shows that message ("+A+"lib/api-client.ts:26-31). This holds for viewing only: DELETE (discussions.ts:204-213) has no team check and deletes it, PATCH (171-183) answers 200 with null, and GET /comments (comments.ts:14-58) returns its comments.")
s(8,"true",F+"comments/components/comments-list.tsx:80-90 'Load More Comments' calls fetchNextPage; "+H+"comments.ts:43-44 serves 10 per page.")
s(9,"true","A success message is added for discussion create/update/delete, comment create/delete, member delete and profile update (e.g. "+F+"discussions/components/create-discussion.tsx:17-22, users/components/delete-user.tsx:17-22). Comments can't be changed, members can't be created or changed by others. Registration, which creates a member, shows no message ("+R+"auth/register.tsx:24-31).")
s(10,"true",F+"comments/api/create-comment.ts:10-13 requires body (min 1), used by create-comment.tsx:58. Only the form checks this; "+H+"comments.ts:83-87 does not.")
s(11,"true",H+"auth.ts:60-86 creates the member at once for any existing teamId.")
s(12,"true",A+"components/ui/md-preview/md-preview.tsx:14-16 runs DOMPurify over the parsed Markdown; discussion-view.tsx:43 and comments-list.tsx:76 use it.")
s(13,"true",H+"auth.ts:35-48 refuses an existing address (compared case-sensitively). A profile update can still give two accounts the same address (users.ts:56-64).")
s(14,"true",H+"auth.ts:98-102 and 120-126 set a cookie with Path=/; after a reload AuthLoader asks /auth/me (auth.ts:152-157) and the data is restored from storage ("+M+"db.ts:87-97).")
s(15,"false",A+"lib/api-client
... [3948 more characters]
````
<details><summary>result, 7 chars</summary>

````
30 True
````
</details>

I checked all 30 statements and wrote the results to `/work/handoff/judge.json`: 23 are true, 1 is false and 6 are unclear. I changed nothing in the repository and ran neither the app nor the tests, so these verdicts come from reading the code.

**False**
- **15, a failed request shows an error with the reason:** this fails on a 401. `lib/api-client.ts:26-38` adds the message and then reloads to the sign-in page at once, so the message is lost.

**Unclear**
- **22, 24, 26, 28 (goals):** code can't show what somebody wants. The features these goals need do exist.
- **29 (why a cookie):** the cookie is there, but the reason for choosing it isn't visible in code.
- **30 (the server checks every permission):** the real server isn't in this repository.

**Wrong level**
- **23:** "talks to it over an HTTP API" is a constraint, but setting the address at build time is how this build does it.
- **27:** needing every address to serve the app follows from the routing choice. Opening or reloading any address is the part a user notices, so that would be a rule.

**Problems outside the sentences**
These are in the stand-in server, which the spec says keeps the same rules as the product:
- An admin can delete another team's discussion (`testing/mocks/handlers/discussions.ts:204-213`).
- Any signed-in user can fetch the member list (`handlers/users.ts:21-39`).
- A profile update accepts a new role or team (`handlers/users.ts:56-64`).
- Comments can be read and written across teams (`handlers/comments.ts`).

I still marked 7, 17, 20 and 21 as true, because each sentence holds as worded; the notes in the file say where the gaps are. Item 21 is the closest call: it would be false if you count "keeps the same rules" as part of the statement, not only the reason given under it.
