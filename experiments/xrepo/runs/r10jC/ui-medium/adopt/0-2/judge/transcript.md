# 0-2 / judge


**1. Bash** 
````
cat docs/spec/README.md docs/spec/product/*.md docs/spec/technical/*.md; cd apps/react-vite; git ls-files . | grep -v -E '\.(png|ico|svg)$'
````
<details><summary>result, 18273 chars</summary>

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
... [15773 more characters]
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in app/*.tsx app/routes/landing.tsx app/routes/not-found.tsx app/routes/app/*.tsx app/routes/auth/*.tsx lib/*.ts* config/*.ts main.tsx; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 28249 chars</summary>

````
=== app/index.tsx
     1	import { AppProvider } from './provider';
     2	import { AppRouter } from './router';
     3	
     4	export const App = () => {
     5	  return (
     6	    <AppProvider>
     7	      <AppRouter />
     8	    </AppProvider>
     9	  );
    10	};
=== app/provider.tsx
     1	import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
     2	import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
     3	import * as React from 'react';
     4	import { ErrorBoundary } from 'react-error-boundary';
     5	import { HelmetProvider } from 'react-helmet-async';
     6	
     7	import { MainErrorFallback } from '@/components/errors/main';
     8	import { Notifications } from '@/components/ui/notifications';
     9	import { Spinner } from '@/components/ui/spinner';
    10	import { AuthLoader } from '@/lib/auth';
    11	import { queryConfig } from '@/lib/react-query';
    12	
    13	type AppProviderProps = {
    14	  children: React.ReactNode;
    15	};
    16	
    17	export const AppProvider = ({ children }: AppProviderProps) => {
    18	  const [queryClient] = React.useState(
    19	    () =>
    20	      new QueryClient({
    21	        defaultOptions: queryConfig,
    22	      }),
    23	  );
    24	
    25	  return (
    26	    <React.Suspense
    27	      fallback={
    28	        <div className="flex h-screen w-screen items-center justify-center">
    29	          <Spinner size="xl" />
    30	        </div>
    31	      }
    32	    >
    33	      <ErrorBoundary FallbackComponent={MainErrorFallback}>
    34	        <HelmetProvider>
    35	          <QueryClientProvider client={queryClient}>
    36	            {import.meta.env.DEV && <ReactQueryDevtools />}
    37	            <Notifications />
    38	            <AuthLoader
    39	              renderLoading={() => (
    40	                <div className="flex h-screen w-screen items-center justify-center">
    41	                  <Spinner size="xl" />
    42	                </div>
    43	              )}
    44	            >
    45	              {children}
    46	            </AuthLoader>
    47	          </QueryClientProvider>
    48	        </HelmetProvider>
    49	      </ErrorBoundary>
    50	    </React.Suspense>
    51	  );
    52	};
=== app/router.tsx
     1	import { QueryClient, useQueryClient } from '@tanstack/react-query';
     2	import { useMemo } from 'react';
     3	import { createBrowserRouter } from 'react-router';
     4	import { RouterProvider 
... [25749 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; for f in features/*/*/*.ts* testing/mocks/*.ts testing/mocks/handlers/*.ts; do case $f in *__tests__*) continue;; esac; echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2231 chars</summary>

````
<persisted-output>
Output too large (76.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/c7dd2a88-f7f0-4ee8-b256-87858bd5d51c/tool-results/bqcastke6.txt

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
[… 74.4KB omitted …]
    57	      const result = db.user.update({
    58	        where: {
    59	          id: {
    60	            equals: user?.id,
    61	          },
    62	        },
    63	        data,
    64	      });
    65	      await persistDb('user');
    66	      return HttpResponse.json(result);
    67	    } catch (error: any) {
    68	      return HttpResponse.json(
    69	        { message: error?.message || 'Server Error' },
    70	        { status: 500 },
    71	      );
    72	    }
    73	  }),
    74	
    75	  http.delete(`${env.API_URL}/users/:userId`, async ({ cookies, params }) => {
    76	    await networkDelay();
    77	
    78	    try {
    79	      const { user, error } = requireAuth(cookies);
    80	      if (error) {
    81	        return HttpResponse.json({ message: error }, { status: 401 });
    82	      }
    83	      const userId = params.userId as string;
    84	      requireAdmin(user);
    85	      const result = db.user.delete({
    86	        where: {
    87	          id: {
    88	            equals: userId,
    89	          },
    90	          teamId: {
    91	            equals: user?.teamId,
    92	          },
    93	        },
    94	      });
    95	      await persistDb('user');
    96	      return HttpResponse.json(result);
    97	    } catch (error: any) {
    98	      return HttpResponse.json(
    99	        { message: error?.message || 'Server Error' },
   100	        { status: 500 },
   101	      );
   102	    }
   103	  }),
   104	];
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; for f in src/components/ui/form/{form,form-drawer,input,select,textarea,field-wrapper}.tsx src/components/ui/md-preview/md-preview.tsx src/components/ui/notifications/{notification.tsx,notifications.tsx,notifications-store.ts} src/components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx src/components/ui/table/{table,pagination}.tsx src/components/layouts/*.tsx src/components/ui/link/link.tsx src/utils/format.ts src/testing/{setup-tests,test-utils,data-generators}.ts* mock-server.ts vite.config.ts package.json playwright.config.ts index.html public/_redirects .env.example*; do echo "=== $f"; cat -n $f; done; ls -a; cat .env 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
=== src/components/ui/form/form.tsx
     1	import { zodResolver } from '@hookform/resolvers/zod';
     2	import * as LabelPrimitive from '@radix-ui/react-label';
     3	import { Slot } from '@radix-ui/react-slot';
     4	import * as React from 'react';
     5	import {
     6	  Controller,
     7	  ControllerProps,
     8	  FieldPath,
     9	  FieldValues,
    10	  FormProvider,
    11	  SubmitHandler,
    12	  UseFormProps,
    13	  UseFormReturn,
    14	  useForm,
    15	  useFormContext,
    16	} from 'react-hook-form';
    17	import { ZodType, z } from 'zod';
    18	
    19	import { cn } from '@/utils/cn';
    20	
    21	import { Label } from './label';
    22	
    23	type FormFieldContextValue<
    24	  TFieldValues extends FieldValues = FieldValues,
    25	  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
    26	> = {
    27	  name: TName;
    28	};
    29	
    30	const FormFieldContext = React.createContext<FormFieldContextValue>(
    31	  {} as FormFieldContextValue,
    32	);
    33	
    34	const FormField = <
    35	  TFieldValues extends FieldValues,
    36	  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
    37	>({
    38	  ...props
    39	}: ControllerProps<TFieldValues, TName>) => {
    40	  return (
    41	    <FormFieldContext.Provider value={{ name: props.name }}>
    42	      <Controller {...props} />
    43	    </FormFieldContext.Provider>
    44	  );
    45	};
    46	
    47	const useFormField = () => {
    48	  const fieldContext = React.useContext(FormFieldContext);
    49	  const itemContext = React.useContext(FormItemContext);
    50	  const { getFieldState, formState } = useFormContext();
    51	
    52	  const fieldState = getFieldState(fieldContext.name, formState);
    53	
    54	  if (!fieldContext) {
    55	    throw new Error('useFormField should be used within <FormField>');
    56	  }
    57	
    58	  const { id } = itemContext;
    59	
    60	  return {
    61	    id,
    62	    name: fieldContext.name,
    63	    formItemId: `${id}-form-item`,
    64	    formDescriptionId: `${id}-form-item-description`,
    65	    formMessageId: `${id}-form-item-message`,
    66	    ...fieldState,
    67	  };
    68	};
    69	
    70	type FormItemContextValue = {
    71	  id: string;
    72	};
    73	
    74	const FormItemContext = React.createContext<FormItemContextValue>(
    75	  {} as FormItemContextValue,
    76	);
    77	
    78	const FormItem = React.forwardRef<
    79	  HTMLDivElement,
... [7540 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/c7dd2a88-f7f0-4ee8-b256-87858bd5d51c/tool-results/bqcastke6.txt",
 "limit": 700
}
````
<details><summary>result, 26708 chars</summary>

````
1	=== features/auth/components/login-form.tsx
2	     1	import { Link, useSearchParams } from 'react-router';
3	     2	
4	     3	import { Button } from '@/components/ui/button';
5	     4	import { Form, Input } from '@/components/ui/form';
6	     5	import { paths } from '@/config/paths';
7	     6	import { useLogin, loginInputSchema } from '@/lib/auth';
8	     7	
9	     8	type LoginFormProps = {
10	     9	  onSuccess: () => void;
11	    10	};
12	    11	
13	    12	export const LoginForm = ({ onSuccess }: LoginFormProps) => {
14	    13	  const login = useLogin({
15	    14	    onSuccess,
16	    15	  });
17	    16	  const [searchParams] = useSearchParams();
18	    17	  const redirectTo = searchParams.get('redirectTo');
19	    18	
20	    19	  return (
21	    20	    <div>
22	    21	      <Form
23	    22	        onSubmit={(values) => {
24	    23	          login.mutate(values);
25	    24	        }}
26	    25	        schema={loginInputSchema}
27	    26	      >
28	    27	        {({ register, formState }) => (
29	    28	          <>
30	    29	            <Input
31	    30	              type="email"
32	    31	              label="Email Address"
33	    32	              error={formState.errors['email']}
34	    33	              registration={register('email')}
35	    34	            />
36	    35	            <Input
37	    36	              type="password"
38	    37	              label="Password"
39	    38	              error={formState.errors['password']}
40	    39	              registration={register('password')}
41	    40	            />
42	    41	            <div>
43	    42	              <Button
44	    43	                isLoading={login.isPending}
45	    44	                type="submit"
46	    45	                className="w-full"
47	    46	              >
48	    47	                Log in
49	    48	              </Button>
50	    49	            </div>
51	    50	          </>
52	    51	        )}
53	    52	      </Form>
54	    53	      <div className="mt-2 flex items-center justify-end">
55	    54	        <div className="text-sm">
56	    55	          <Link
57	    56	            to={paths.auth.register.getHref(redirectTo)}
58	    57	            className="font-medium text-blue-600 hover:text-blue-500"
59	    58	          >
60	    59	            Register
61	    60	          </Link>
62	    61	        </div>
63	    62	      </div>
64	    63	    </div>
65	    64	  );
66	    65	};
67	=== features/auth/components/register-form.tsx
68	     1	import * as React from 'react';
69	     2	
... [24208 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-bulletproof-react/c7dd2a88-f7f0-4ee8-b256-87858bd5d51c/tool-results/bqcastke6.txt",
 "offset": 700
}
````
<details><summary>result, 62379 chars</summary>

````
700	    13	  return api.get(`/discussions`, {
701	    14	    params: {
702	    15	      page,
703	    16	    },
704	    17	  });
705	    18	};
706	    19	
707	    20	export const getDiscussionsQueryOptions = ({
708	    21	  page,
709	    22	}: { page?: number } = {}) => {
710	    23	  return queryOptions({
711	    24	    queryKey: page ? ['discussions', { page }] : ['discussions'],
712	    25	    queryFn: () => getDiscussions(page),
713	    26	  });
714	    27	};
715	    28	
716	    29	type UseDiscussionsOptions = {
717	    30	  page?: number;
718	    31	  queryConfig?: QueryConfig<typeof getDiscussionsQueryOptions>;
719	    32	};
720	    33	
721	    34	export const useDiscussions = ({
722	    35	  queryConfig,
723	    36	  page,
724	    37	}: UseDiscussionsOptions) => {
725	    38	  return useQuery({
726	    39	    ...getDiscussionsQueryOptions({ page }),
727	    40	    ...queryConfig,
728	    41	  });
729	    42	};
730	=== features/discussions/api/update-discussion.ts
731	     1	import { useMutation, useQueryClient } from '@tanstack/react-query';
732	     2	import { z } from 'zod';
733	     3	
734	     4	import { api } from '@/lib/api-client';
735	     5	import { MutationConfig } from '@/lib/react-query';
736	     6	import { Discussion } from '@/types/api';
737	     7	
738	     8	import { getDiscussionQueryOptions } from './get-discussion';
739	     9	
740	    10	export const updateDiscussionInputSchema = z.object({
741	    11	  title: z.string().min(1, 'Required'),
742	    12	  body: z.string().min(1, 'Required'),
743	    13	});
744	    14	
745	    15	export type UpdateDiscussionInput = z.infer<typeof updateDiscussionInputSchema>;
746	    16	
747	    17	export const updateDiscussion = ({
748	    18	  data,
749	    19	  discussionId,
750	    20	}: {
751	    21	  data: UpdateDiscussionInput;
752	    22	  discussionId: string;
753	    23	}): Promise<Discussion> => {
754	    24	  return api.patch(`/discussions/${discussionId}`, data);
755	    25	};
756	    26	
757	    27	type UseUpdateDiscussionOptions = {
758	    28	  mutationConfig?: MutationConfig<typeof updateDiscussion>;
759	    29	};
760	    30	
761	    31	export const useUpdateDiscussion = ({
762	    32	  mutationConfig,
763	    33	}: UseUpdateDiscussionOptions = {}) => {
764	    34	  const queryClient = useQueryClient();
765	    35	
766	    36	  const { onSuccess, ...restConfig } = mutationConfig || {};
767	    37	
768	    38	  return useMutation({
769	    39	    onSuccess: (data, ...args) => {
770	
... [59879 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components; cat -n ui/form/{form,form-drawer,input,select,textarea,field-wrapper}.tsx | sed -n '155,600p'
````
<details><summary>result, 8703 chars</summary>

````
   155	
   156	  if (!body) {
   157	    return null;
   158	  }
   159	
   160	  return (
   161	    <p
   162	      ref={ref}
   163	      id={formMessageId}
   164	      className={cn('text-[0.8rem] font-medium text-destructive', className)}
   165	      {...props}
   166	    >
   167	      {body}
   168	    </p>
   169	  );
   170	});
   171	FormMessage.displayName = 'FormMessage';
   172	
   173	type FormProps<TFormValues extends FieldValues, Schema> = {
   174	  onSubmit: SubmitHandler<TFormValues>;
   175	  schema: Schema;
   176	  className?: string;
   177	  children: (methods: UseFormReturn<TFormValues>) => React.ReactNode;
   178	  options?: UseFormProps<TFormValues>;
   179	  id?: string;
   180	};
   181	
   182	const Form = <
   183	  Schema extends ZodType<any, any, any>,
   184	  TFormValues extends FieldValues = z.infer<Schema>,
   185	>({
   186	  onSubmit,
   187	  children,
   188	  className,
   189	  options,
   190	  id,
   191	  schema,
   192	}: FormProps<TFormValues, Schema>) => {
   193	  const form = useForm({ ...options, resolver: zodResolver(schema) });
   194	  return (
   195	    <FormProvider {...form}>
   196	      <form
   197	        className={cn('space-y-6', className)}
   198	        onSubmit={form.handleSubmit(onSubmit)}
   199	        id={id}
   200	      >
   201	        {children(form)}
   202	      </form>
   203	    </FormProvider>
   204	  );
   205	};
   206	
   207	export {
   208	  useFormField,
   209	  Form,
   210	  FormProvider,
   211	  FormItem,
   212	  FormLabel,
   213	  FormControl,
   214	  FormDescription,
   215	  FormMessage,
   216	  FormField,
   217	};
   218	import * as React from 'react';
   219	
   220	import { useDisclosure } from '@/hooks/use-disclosure';
   221	
   222	import { Button } from '../button';
   223	import {
   224	  Drawer,
   225	  DrawerClose,
   226	  DrawerContent,
   227	  DrawerFooter,
   228	  DrawerHeader,
   229	  DrawerTrigger,
   230	  DrawerTitle,
   231	} from '../drawer';
   232	
   233	type FormDrawerProps = {
   234	  isDone: boolean;
   235	  triggerButton: React.ReactElement;
   236	  submitButton: React.ReactElement;
   237	  title: string;
   238	  children: React.ReactNode;
   239	};
   240	
   241	export const FormDrawer = ({
   242	  title,
   243	  children,
   244	  isDone,
   245	  triggerButton,
   246	  submitButton,
   247	}: FormDrawerProps) => {
   248	  const { close, open, isOpen } = useDisclosure();
   249	
   250	  React.useEffect(() => {
... [6203 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src/components; cat -n ui/md-preview/md-preview.tsx ui/notifications/{notification.tsx,notifications.tsx,notifications-store.ts} ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat -n ui/table/pagination.tsx | sed -n '92,250p'; cat -n ui/link/link.tsx layouts/*.tsx
````
<details><summary>result, 22088 chars</summary>

````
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
    20	import { Info, CircleAlert, CircleX, CircleCheck } from 'lucide-react';
    21	
    22	const icons = {
    23	  info: <Info className="size-6 text-blue-500" aria-hidden="true" />,
    24	  success: <CircleCheck className="size-6 text-green-500" aria-hidden="true" />,
    25	  warning: (
    26	    <CircleAlert className="size-6 text-yellow-500" aria-hidden="true" />
    27	  ),
    28	  error: <CircleX className="size-6 text-red-500" aria-hidden="true" />,
    29	};
    30	
    31	export type NotificationProps = {
    32	  notification: {
    33	    id: string;
    34	    type: keyof typeof icons;
    35	    title: string;
    36	    message?: string;
    37	  };
    38	  onDismiss: (id: string) => void;
    39	};
    40	
    41	export const Notification = ({
    42	  notification: { id, type, title, message },
    43	  onDismiss,
    44	}: NotificationProps) => {
    45	  return (
    46	    <div className="flex w-full flex-col items-center space-y-4 sm:items-end">
    47	      <div className="pointer-events-auto w-full max-w-sm overflow-hidden rounded-lg bg-white shadow-lg ring-1 ring-black/5">
    48	        <div className="p-4" role="alert" aria-label={title}>
    49	          <div className="flex items-start">
    50	            <div className="shrink-0">{icons[type]}</div>
    51	            <div className="ml-3 w-0 flex-1 pt-0.5">
    52	              <p className="text-sm font-medium text-gray-900">{title}</p>
    53	              <p className="mt-1 text-sm text-gray-500">{message}</p>
    54	            </div>
    55	            <div className="ml-4 flex shrink-0">
    56	              <button
    57	                className="inline-flex rounded-md bg-white text-gray-400 hover:text-gray-500 focus:outline-none focus:ring-2 focus:ring-slate-500 focus:ring-offset-2"
    58	                onClick={() => {
    59	                  onDismiss(id);
    60	                }}
    61	              >
    62	   
... [19588 more characters]
````
</details>

**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat -n mock-server.ts vite.config.ts package.json playwright.config.ts public/_redirects .env.example* src/testing/setup-tests.ts src/testing/test-utils.tsx src/app/routes/app/discussions/discussion*.tsx src/utils/format.ts; ls -a; ls ../../.github/workflows; cat ../../.github/workflows/*; grep -n -A12 'no-restricted-paths' .eslintrc.cjs | head; grep -n -i -E 'deploy|netlify|vercel|static|cookie' README.md
````
<details><summary>result, 24001 chars</summary>

````
     1	import { createMiddleware } from '@mswjs/http-middleware';
     2	import cors from 'cors';
     3	import express from 'express';
     4	import logger from 'pino-http';
     5	
     6	import { env } from './src/config/env';
     7	import { initializeDb } from './src/testing/mocks/db';
     8	import { handlers } from './src/testing/mocks/handlers';
     9	
    10	const app = express();
    11	
    12	app.use(
    13	  cors({
    14	    origin: env.APP_URL,
    15	    credentials: true,
    16	  }),
    17	);
    18	
    19	app.use(express.json());
    20	app.use(logger());
    21	app.use(createMiddleware(...handlers));
    22	
    23	initializeDb().then(() => {
    24	  console.log('Mock DB initialized');
    25	  app.listen(env.APP_MOCK_API_PORT, () => {
    26	    console.log(
    27	      `Mock API server started at http://localhost:${env.APP_MOCK_API_PORT}`,
    28	    );
    29	  });
    30	});
    31	/// <reference types="vitest" />
    32	/// <reference types="vite/client" />
    33	
    34	import react from '@vitejs/plugin-react';
    35	import { defineConfig } from 'vite';
    36	import viteTsconfigPaths from 'vite-tsconfig-paths';
    37	
    38	export default defineConfig({
    39	  base: './',
    40	  plugins: [react(), viteTsconfigPaths()],
    41	  server: {
    42	    port: 3000,
    43	  },
    44	  preview: {
    45	    port: 3000,
    46	  },
    47	  test: {
    48	    globals: true,
    49	    environment: 'jsdom',
    50	    setupFiles: './src/testing/setup-tests.ts',
    51	    exclude: ['**/node_modules/**', '**/e2e/**'],
    52	    coverage: {
    53	      include: ['src/**'],
    54	    },
    55	  },
    56	  optimizeDeps: { exclude: ['fsevents'] },
    57	  build: {
    58	    rollupOptions: {
    59	      external: ['fs/promises'],
    60	      output: {
    61	        experimentalMinChunkSize: 3500,
    62	      },
    63	    },
    64	  },
    65	});
    66	{
    67	  "name": "bulletproof-react-vite",
    68	  "version": "1.0.0",
    69	  "private": true,
    70	  "type": "module",
    71	  "scripts": {
    72	    "dev": "vite",
    73	    "build": "tsc && vite build --base=/",
    74	    "preview": "vite preview",
    75	    "test": "vitest",
    76	    "test-e2e": "pm2 start \"yarn run-mock-server\" --name server && yarn playwright test",
    77	    "prepare": "husky",
    78	    "lint": "eslint src --ignore-path .gitignore",
    79	    "check-types": "tsc --project tsconfig.json --pretty --noEmit",
    80	    "generat
... [21501 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; cat tailwind.config.cjs | grep -n -A5 plugins; grep -n -i -E 'mock|msw|backend' README.md ../../docs/api-layer.md ../../docs/testing.md | head -30; ls ../../docs
````
<details><summary>result, 1883 chars</summary>

````
75:  plugins: [require('tailwindcss-animate'), require('@tailwindcss/typography')],
76-};
../../docs/testing.md:21:End-to-End Testing is a method that evaluates an application as a whole. These tests involve automating the complete application, including both the frontend and backend, to confirm that the entire system functions correctly. End-to-End tests simulate how a user would interact with the application.
../../docs/testing.md:43:#### [MSW](https://mswjs.io)
../../docs/testing.md:45:For prototyping the API use msw, which is a great tool for quickly creating frontends without worrying about servers. It is not an actual backend, but a mocked server inside a service worker that intercepts all HTTP requests and returns desired responses based on the handlers you define. This is especially useful if you only have access to the frontend and are blocked by some not implemented features on the backend. This way, you will not be forced to wait for the feature to be completed or hardcode response data in the code, but use actual HTTP calls to build frontend features.
../../docs/testing.md:47:It can be used for designing API endpoints. The business logic of the mocked API can be created in its handlers.
../../docs/testing.md:49:[API Handlers Example Code](../apps/react-vite/src/testing/mocks/handlers/auth.ts)
../../docs/testing.md:51:[Data Models Example Code](../apps/react-vite/src/testing/mocks/db.ts)
../../docs/testing.md:53:Having a fully functional mocked API server is also handy when it comes to testing, you don't have to mock fetch, but make requests to the mocked server instead with the data your application would expect.
additional-resources.md
api-layer.md
application-overview.md
assets
components-and-styling.md
deployment.md
error-handling.md
performance.md
project-standards.md
project-structure.md
security.md
spec
state-management.md
testing.md
````
</details>

I've read the code for all 48 statements, and I'm now writing the verdicts to `judge.json`.


**11. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/j.py <<'EOF'
import json
m='src/testing/mocks/'
h=m+'handlers/'
f='src/features/'
T={
1:'src/app/routes/landing.tsx:13-19: signed-in user goes to paths.app.dashboard, everyone else to the login page.',
3:h+'auth.ts:53-59 creates the team with no name check; '+m+'db.ts:16-21 has no uniqueness on name.',
4:'src/app/routes/app/dashboard.tsx:10-30: shows first and last name, role, and a capability list for each of USER and ADMIN.',
5:f+'users/components/update-profile.tsx:64-85: fields firstName, lastName, email, bio; saved by '+h+'users.ts:48-66.',
6:'delete-discussion.tsx:29-50, delete-comment.tsx:39-53 and delete-user.tsx:29-44 each delete only from the button inside a ConfirmationDialog.',
7:'src/components/ui/md-preview/md-preview.tsx:15: DOMPurify.sanitize(parse(value)). Discussion and comment bodies are both rendered through it (discussion-view.tsx:43, comments-list.tsx:76).',
8:h+'teams.ts:9-14: GET /teams has no auth check and returns all teams; the register page lists them (src/app/routes/auth/register.tsx:15-34).',
9:'md-preview.tsx:13-17 parses Markdown with marked; the typography plugin behind "prose" is enabled (tailwind.config.cjs:75).',
10:f+'discussions/components/discussions-list.tsx:45-73: Title and Created At columns and a View link to the discussion.',
11:m+'index.ts:3-9 starts the in-browser MSW worker when VITE_APP_ENABLE_API_MOCKING is true (src/config/env.ts:6-10, src/main.tsx:11).',
12:h+'users.ts:85-95 deletes the user and persists; '+m+'utils.ts:62-76 then fails the sign-in, and utils.ts:88-99 rejects an existing session.',
13:m+'db.ts:74-85 writes users, teams, discussions and comments to localStorage (msw-db); nothing syncs them to another device.',
14:'No UI changes role or team; the profile form has only four fields (update-profile.tsx:64-85). Caveat outside this sentence: '+h+'users.ts:56-64 writes the request body unfiltered, so a crafted PATCH /users/profile can set role or teamId.',
15:'src/lib/auth.tsx:33-52: email, firstName, lastName, password (min 3) and either teamId or teamName are all required.',
16:h+'users.ts:30-37 returns all users of the team; users-list.tsx:28-50 shows first name, last name, email, role, Created At (the account is created on joining).',
17:m+'db.ts:80-97: every write persists the model to localStorage and initializeDb reloads it at start.',
18:'src/lib/auth.tsx:23-26: email must be well formed, password min 5 (registration allows 3, src/lib/auth.tsx:38).',
19:'src/components/ui/table/pagination.tsx:141 links to ?page=N; discussions-list.tsx:25 reads it.',
21:'create-discussion.tsx:27 and delete-discussion.tsx:28 are wrapped in Authorization ADMIN. (The Update button is not wrapped; see 47.)',
22:'create-discussion.ts:10-13 and update-discussion.ts:10-13: title and body z.string().min(1); both forms use these schemas.',
23:'src/lib/api-client.ts:25-31: every failed request adds an error notification with response.data.message, else the axios message. 
... [5064 more characters]
````
<details><summary>result, 4 chars</summary>

````
48 3
````
</details>

I checked all 48 statements and wrote the verdicts to `/work/handoff/judge.json`: 45 `true`, 3 `false`, none `unclear`. I only read the code and didn't run the app or tests. Nothing in the repository changed.

**False**

| # | Statement | What the code does |
|---|---|---|
| 2 | Registering signs the user in for short, Western European details | With the in-browser demo server, characters such as "œ", "Ÿ" or "€" in a name make it fail (`testing/mocks/utils.ts:6-11`). The account is saved, but the user isn't signed in. |
| 20 | If saving fails, the form stays open with what was typed | On a "not signed in" rejection, the app reloads to the sign-in page and the typed text is lost (`lib/api-client.ts:33-37`). |
| 47 | The app hides what a role may not do | Members still see "Update Discussion" (`discussion-view.tsx:37`). The server refuses their save. |

**Wrong level:** 43, 44 and 48 are listed as constraints, but I'd call them decisions. 44 is also already covered by "The sign-in token is kept in a cookie". 48 is the most debatable: it stays a constraint if you mean it as a hosting limit on any future build.

**A security problem outside the statements:** the demo server saves whatever a profile update sends (`testing/mocks/handlers/users.ts:56-64`). A member can therefore make themselves admin, or move to another team, with a hand-made request. Statement 14 is still marked `true`, because the app's own screens offer no way to do it.
