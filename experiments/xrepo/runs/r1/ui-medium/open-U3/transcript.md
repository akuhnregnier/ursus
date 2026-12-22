# ui-medium / open-U3


**1. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**2. Bash** 
````
cd /work/bulletproof-react; git log --oneline | head -5; git status --short; ls specgraph specgraph/nodes /work/handoff; cat /work/handoff/worklog.md; ls apps/react-vite/src/features/discussions/*/ apps/react-vite/src/app/routes/app/discussions{,/__tests__}
````
<details><summary>result, 1186 chars</summary>

````
0ae9611 Add search, sorting and shareable links to the Discussions page
092553f Add search, sort, paging and pinning to the discussions mock API
5bb0b76 Spec: find and pin discussions
16dece4 Initial commit
/work/handoff:

specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
cat: /work/handoff/worklog.md: No such file or directory
apps/react-vite/src/app/routes/app/discussions:
__tests__
discussion.tsx
discussions.tsx

apps/react-vite/src/app/routes/app/discussions/__tests__:
discussion.test.tsx
discussions-empty.test.tsx
discussions-links.test.tsx
discussions-page.tsx
discussions-search.test.tsx
discussions-sort.test.tsx
discussions.test.tsx

apps/react-vite/src/features/discussions/api/:
create-discussion.ts
delete-discussion.ts
get-discussion.ts
get-discussions.ts
update-discussion.ts

apps/react-vite/src/features/discussions/components/:
create-discussion.tsx
delete-discussion.tsx
discussion-view.tsx
discussions-filters.tsx
discussions-list.tsx
update-discussion.tsx

apps/react-vite/src/features/discussions/hooks/:
use-discussion-list-navigation.ts

apps/react-vite/src/features/discussions/utils/:
list-params.ts
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat features/discussions/api/*.ts features/discussions/components/{discussions-list,delete-discussion,update-discussion,create-discussion}.tsx features/discussions/utils/list-params.ts features/discussions/hooks/*.ts
````
<details><summary>result, 17040 chars</summary>

````
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const createDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});

export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;

export const createDiscussion = ({
  data,
}: {
  data: CreateDiscussionInput;
}): Promise<Discussion> => {
  return api.post(`/discussions`, data);
};

type UseCreateDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof createDiscussion>;
};

export const useCreateDiscussion = ({
  mutationConfig,
}: UseCreateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: createDiscussion,
  });
};
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';

import { getDiscussionsQueryOptions } from './get-discussions';

export const deleteDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}) => {
  return api.delete(`/discussions/${discussionId}`);
};

type UseDeleteDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof deleteDiscussion>;
};

export const useDeleteDiscussion = ({
  mutationConfig,
}: UseDeleteDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: deleteDiscussion,
  });
};
import { useQuery, queryOptions } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { QueryConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

export const getDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<{ data: Discussion }> => {
  return api.get(`/discussions/${dis
... [14540 more characters]
````
</details>

**4. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat app/routes/app/discussions/{discussions,discussion}.tsx app/routes/app/discussions/__tests__/{discussions.test.tsx,discussions-page.tsx,discussions-links.test.tsx,discussions-search.test.tsx} testing/test-utils.tsx
````
<details><summary>result, 21803 chars</summary>

````
import { QueryClient, useQueryClient } from '@tanstack/react-query';
import { LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { getDiscussionsQueryOptions } from '@/features/discussions/api/get-discussions';
import { CreateDiscussion } from '@/features/discussions/components/create-discussion';
import { DiscussionsFilters } from '@/features/discussions/components/discussions-filters';
import { DiscussionsList } from '@/features/discussions/components/discussions-list';
import { parseDiscussionListParams } from '@/features/discussions/utils/list-params';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const url = new URL(request.url);

    const query = getDiscussionsQueryOptions(
      parseDiscussionListParams(url.searchParams),
    );

    return (
      queryClient.getQueryData(query.queryKey) ??
      (await queryClient.fetchQuery(query))
    );
  };

const DiscussionsRoute = () => {
  const queryClient = useQueryClient();
  return (
    <ContentLayout title="Discussions">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <DiscussionsFilters />
        <div className="ml-auto">
          <CreateDiscussion />
        </div>
      </div>
      <div className="mt-4">
        <DiscussionsList
          onDiscussionPrefetch={(id) => {
            // Prefetch the comments data when the user hovers over the link in the list
            queryClient.prefetchInfiniteQuery(
              getInfiniteCommentsQueryOptions(id),
            );
          }}
        />
      </div>
    </ContentLayout>
  );
};

export default DiscussionsRoute;
import { QueryClient } from '@tanstack/react-query';
import { ErrorBoundary } from 'react-error-boundary';
import { useParams, LoaderFunctionArgs } from 'react-router';

import { ContentLayout } from '@/components/layouts';
import { Spinner } from '@/components/ui/spinner';
import { getInfiniteCommentsQueryOptions } from '@/features/comments/api/get-comments';
import { Comments } from '@/features/comments/components/comments';
import {
  useDiscussion,
  getDiscussionQueryOptions,
} from '@/features/discussions/api/get-discussion';
import { DiscussionView } from '@/features/discussions/components/discussion-view';

export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ params }: Loa
... [19303 more characters]
````
</details>

**5. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat lib/api-client.ts lib/react-query.ts lib/authorization.tsx components/ui/table/table.tsx components/ui/table/pagination* testing/mocks/handlers/discussions.ts testing/mocks/db.ts testing/setup-tests.ts app/provider.tsx app/router.tsx; ls components/ui/*
````
<details><summary>result, 29455 chars</summary>

````
import Axios, { InternalAxiosRequestConfig } from 'axios';

import { useNotifications } from '@/components/ui/notifications';
import { env } from '@/config/env';
import { paths } from '@/config/paths';

function authRequestInterceptor(config: InternalAxiosRequestConfig) {
  if (config.headers) {
    config.headers.Accept = 'application/json';
  }

  config.withCredentials = true;
  return config;
}

export const api = Axios.create({
  baseURL: env.API_URL,
});

api.interceptors.request.use(authRequestInterceptor);
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    const message = error.response?.data?.message || error.message;
    useNotifications.getState().addNotification({
      type: 'error',
      title: 'Error',
      message,
    });

    if (error.response?.status === 401) {
      const searchParams = new URLSearchParams();
      const redirectTo =
        searchParams.get('redirectTo') ||
        window.location.pathname + window.location.search;
      window.location.href = paths.auth.login.getHref(redirectTo);
    }

    return Promise.reject(error);
  },
);
import { UseMutationOptions, DefaultOptions } from '@tanstack/react-query';

export const queryConfig = {
  queries: {
    // throwOnError: true,
    refetchOnWindowFocus: false,
    retry: false,
    staleTime: 1000 * 60,
  },
} satisfies DefaultOptions;

export type ApiFnReturnType<FnType extends (...args: any) => Promise<any>> =
  Awaited<ReturnType<FnType>>;

export type QueryConfig<T extends (...args: any[]) => any> = Omit<
  ReturnType<T>,
  'queryKey' | 'queryFn'
>;

export type MutationConfig<
  MutationFnType extends (...args: any) => Promise<any>,
> = UseMutationOptions<
  ApiFnReturnType<MutationFnType>,
  Error,
  Parameters<MutationFnType>[0]
>;
import * as React from 'react';

import { Comment, User } from '@/types/api';

import { useUser } from './auth';

export enum ROLES {
  ADMIN = 'ADMIN',
  USER = 'USER',
}

type RoleTypes = keyof typeof ROLES;

export const POLICIES = {
  'comment:delete': (user: User, comment: Comment) => {
    if (user.role === 'ADMIN') {
      return true;
    }

    if (user.role === 'USER' && comment.author?.id === user.id) {
      return true;
    }

    return false;
  },
};

export const useAuthorization = () => {
  const user = useUser();

  if (!user.data) {
    throw Error('User does not exist!');
  }

  const checkAccess = React.useCallback(
    ({ allowedRoles }: { allowedRoles: RoleTypes[] }) 
... [26955 more characters]
````
</details>

**6. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src; cat components/ui/button/button.tsx components/ui/spinner/spinner.tsx features/discussions/components/discussions-filters.tsx types/api.ts; cat app/routes/app/discussions/__tests__/discussions-empty.test.tsx testing/data-generators.ts; cd ..; cat package.json | head -30; cat .gitignore
````
<details><summary>result, 12676 chars</summary>

````
import { Slot } from '@radix-ui/react-slot';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/utils/cn';

import { Spinner } from '../spinner';

const buttonVariants = cva(
  'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default:
          'bg-primary text-primary-foreground shadow hover:bg-primary/90',
        destructive:
          'bg-destructive text-destructive-foreground shadow-sm hover:bg-destructive/90',
        outline:
          'border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground',
        secondary:
          'bg-secondary text-secondary-foreground shadow-sm hover:bg-secondary/80',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        default: 'h-9 px-4 py-2',
        sm: 'h-8 rounded-md px-3 text-xs',
        lg: 'h-10 rounded-md px-8',
        icon: 'size-9',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

export type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean;
    isLoading?: boolean;
    icon?: React.ReactNode;
  };

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  (
    {
      className,
      variant,
      size,
      asChild = false,
      children,
      isLoading,
      icon,
      ...props
    },
    ref,
  ) => {
    const Comp = asChild ? Slot : 'button';
    return (
      <Comp
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      >
        {isLoading && <Spinner size="sm" className="text-current" />}
        {!isLoading && icon && <span className="mr-2">{icon}</span>}
        <span className="mx-2">{children}</span>
      </Comp>
    );
  },
);
Button.displayName = 'Button';

export { Button, buttonVariants };
import { cn } from '@/utils/cn';

const sizes = {
  sm: 'h-4 w-4',
  md: 'h-8 w-8',
  lg: 'h-16 w-16',
  xl: 'h-24 w-24',
};

const variants = {
  light: 'text-white',
  primary: 'text-slate-600',
};

export type SpinnerProps = {
  size?: keyof typeof sizes;
  variant?: keyo
... [10176 more characters]
````
</details>

**7. Bash** 
````
cd /work/bulletproof-react; grep -rn -i "No Entries\|past the\|page=5\|past totalPages" specgraph/; ursus show DISC-SEARCH; ursus show DISC-LINKS; cat apps/react-vite/.eslintrc.cjs | grep -n -i hooks
````
<details><summary>result, 8935 chars</summary>

````
specgraph/nodes/policies/POL-DISC-CODE.json:6:  "statement": "All work is in apps/react-vite (paths in this graph are relative to it); apps/nextjs-app and apps/nextjs-pages are not changed. It follows AGENTS.md: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (components, hooks, lib, types, utils) never import from features or app. There is no real backend: server behavior lives in the MSW handlers in src/testing/mocks/handlers, which also serve the browser and mock-server.ts. Existing tests keep passing; one that asserts something this graph changes (for example a table row's accessible name) is updated, not deleted or weakened. e2e/tests/smoke.spec.ts keeps working: it finds the drawer fields with getByLabel('Title') and getByLabel('Body') on the discussions page, clicks buttons 'Create Discussion' and 'Delete Discussion' and the link 'View', and expects 'No Entries Found' when the team has no discussions and no search is active. No new control may make those selectors match more than one element. Tests named in a verification are written with the behavior. They may extend src/testing/test-utils.tsx (for example so that renderApp also returns the memory router, to assert the address). Set explicit createdAt, teamId and authorId on test discussions so that ordering is deterministic.",
specgraph/nodes/api_contracts/API-DISC-LIST.json:6:  "statement": "GET {API_URL}/discussions takes optional query parameters `q`, `sort` and `page`, interpreted as in DOM-DISC-LIST, for the caller's team. 200 body: `{ data: Discussion[], meta: { page, total, totalPages } }`. `total` counts all matching discussions, `totalPages` is ceil(total / 10) (0 when nothing matches), `page` is the page asked for. A page past the end returns `data: []` with the true total and totalPages. Each Discussion carries `pinned: boolean` next to today's fields (also in GET /discussions/:id); add it to the `Discussion` type in src/types/api.ts and to the `discussion` model in src/testing/mocks/db.ts (`pinned: Boolean` defaults to false, so previously stored mock data loads as unpinned).",
specgraph/nodes/behaviors/DISC-FRESH.json:10:    "When a response has total > 0 but the requested page is past totalPages (for example after deleting the only row of the last page), the page replaces its address with the last page (keeping q and sort; no `page` if that is 1) instead of showing an empty table. Decided for the owner; it also applies to 
... [6435 more characters]
````
</details>

**8. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src
cat > features/discussions/api/pin-discussion.ts <<'EOF'
import { useMutation, useQueryClient } from '@tanstack/react-query';

import { api } from '@/lib/api-client';
import { MutationConfig } from '@/lib/react-query';
import { Discussion } from '@/types/api';

import { getDiscussionsQueryOptions } from './get-discussions';

export const pinDiscussion = ({
  discussionId,
}: {
  discussionId: string;
}): Promise<Discussion> => {
  return api.put(`/discussions/${discussionId}/pin`);
};

type UsePinDiscussionOptions = {
  mutationConfig?: MutationConfig<typeof pinDiscussion>;
};

export const usePinDiscussion = ({
  mutationConfig,
}: UsePinDiscussionOptions = {}) => {
  const queryClient = useQueryClient();

  const { onSuccess, ...restConfig } = mutationConfig || {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getDiscussionsQueryOptions().queryKey,
      });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: pinDiscussion,
  });
};
EOF
sed -e 's/pinDiscussion/unpinDiscussion/g' -e 's/PinDiscussion/UnpinDiscussion/g' -e 's/api\.put/api.delete/' features/discussions/api/pin-discussion.ts > features/discussions/api/unpin-discussion.ts
cat > features/discussions/components/pin-discussion.tsx <<'EOF'
import { Button } from '@/components/ui/button';
import { useNotifications } from '@/components/ui/notifications';
import { Authorization, ROLES } from '@/lib/authorization';

import { usePinDiscussion } from '../api/pin-discussion';
import { useUnpinDiscussion } from '../api/unpin-discussion';

type PinDiscussionProps = {
  id: string;
  pinned: boolean;
};

export const PinDiscussion = ({ id, pinned }: PinDiscussionProps) => {
  const { addNotification } = useNotifications();
  const notify = (title: string) => () =>
    addNotification({ type: 'success', title });
  // refusals are reported by the api client, so there is no `onError` here
  const pinMutation = usePinDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Pinned') },
  });
  const unpinMutation = useUnpinDiscussion({
    mutationConfig: { onSuccess: notify('Discussion Unpinned') },
  });

  const mutation = pinned ? unpinMutation : pinMutation;
  const label = pinned ? 'Unpin' : 'Pin';

  return (
    <Authorization allowedRoles={[ROLES.ADMIN]}>
      <Button
        type="button"
        variant="outline"
        // keeps the name while the spinner adds its own text
        aria-label={label}
        isLoading={mutation.isPending}
        onClick={() => mutation.mutate({ discussionId: id })}
      >
        {label}
      </Button>
    </Authorization>
  );
};
EOF
python3 - <<'EOF'
import re
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
p='features/discussions/components/discussions-list.tsx'
sub(p,"""import { useSearchParams } from 'react-router';
""","""import * as React from 'react';
import { useN
... [11757 more characters]
````
<details><summary>result, 4207 chars</summary>

````
   ✓ shows an edited title in the list shown next (route loader: false) 1120ms
   ✓ shows an edited title in the list shown next (route loader: true) 966ms
   ✓ goes to the last page after deleting its only row (route loader: false) 1258ms
   ✓ goes to the last page after deleting its only row (route loader: true) 1275ms
   ✓ replaces an outdated link with the last page, keeping it in the address 677ms
   ✓ shows a created discussion in its place 1031ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-links.test.tsx  (3 tests) 2117ms
   ✓ opens a shared address and keeps q and sort while paging 959ms
   ✓ links to page 1 without a query when everything is default 743ms
   ✓ the route loader requests what the address says 414ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests) 4263ms
   ✓ an admin pins and unpins a discussion 1750ms
   ✓ a fourth pin is refused with one message 2057ms
   ✓ a user sees Pinned but cannot pin or unpin 453ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-search.test.tsx  (13 tests) 16626ms
   ✓ requests the whole word once, after a pause, and shows the matches 2062ms
   ✓ drops the page and replaces the history entry 815ms
   ✓ a whitespace-only term gives no q and the term is trimmed 1313ms
   ✓ keeps both a pending search and a sort change (route loader: false) 1054ms
   ✓ keeps both a pending search and a sort change (route loader: true) 1031ms
   ✓ a sort change does not undo a search that is still loading 1114ms
   ✓ a search during a loading sort change keeps both and the history 1757ms
   ✓ keeps a trailing space typed while the results load 1504ms
   ✓ does not navigate back after leaving within the pause (0 ms loader) 1018ms
   ✓ does not navigate back after leaving within the pause (700 ms loader) 1681ms
   ✓ does not search while a navigation away is loading 1448ms
   ✓ shows the q of an address that changed from outside 992ms
   ✓ goes back to an address set by typing and shows its q 835ms
 ✓ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test) 1892ms
   ✓ should create, render and delete discussions 1890ms
 ✓ src/lib/__tests__/authorization.test.tsx  (4 tests) 966ms
 ✓ src/components/ui/form/__tests__/form.test.tsx  (2 tests) 133ms
 ✓ src/testing/mocks/handlers/__tests__/discussions-write.test.ts  (3 tests) 662ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests) 2836ms
   ✓ offers to clear a search without matches and k
... [1707 more characters]
````
</details>

All 70 tests, the type check and lint pass. Next I'm confirming the new tests fail without my source changes, then checking the graph and committing.


**9. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; git status --short; mkdir -p /tmp/ba; git stash push -q -- src/features src/app/routes/app/discussions/discussions.tsx; mkdir -p /tmp/ba/new; for f in pin-discussion unpin-discussion; do mv src/features/discussions/api/$f.ts /tmp/ba/new/$f.api; done; mv src/features/discussions/components/pin-discussion.tsx /tmp/ba/new/comp
yarn vitest run src/app/routes/app/discussions/__tests__/discussions-{pin,fresh,empty}.test.tsx src/app/routes/app/discussions/__tests__/discussions.test.tsx 2>&1 | grep -E "^ +(✓|×|❯)|Tests  |Test Files"
for f in pin-discussion unpin-discussion; do mv /tmp/ba/new/$f.api src/features/discussions/api/$f.ts; done; mv /tmp/ba/new/comp src/features/discussions/components/pin-discussion.tsx; git stash pop -q; git status --short; cd ../..; ursus check --strict
````
<details><summary>result, 6170 chars</summary>

````
 M src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx
 M src/app/routes/app/discussions/__tests__/discussions.test.tsx
 M src/app/routes/app/discussions/discussions.tsx
 M src/features/discussions/api/update-discussion.ts
 M src/features/discussions/components/discussions-list.tsx
?? src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx
?? src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx
?? src/features/discussions/api/pin-discussion.ts
?? src/features/discussions/api/unpin-discussion.ts
?? src/features/discussions/components/pin-discussion.tsx
 ❯ src/app/routes/app/discussions/__tests__/discussions-pin.test.tsx  (3 tests | 3 failed) 1653ms
   × an admin pins and unpins a discussion 690ms
   × a fourth pin is refused with one message 499ms
   × a user sees Pinned but cannot pin or unpin 463ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx  (4 tests | 1 failed) 3464ms
   ✓ offers to clear a search without matches and keeps the sort 863ms
   ✓ does not show the message while the results load 697ms
   ✓ shows the plain empty state without a search 449ms
   × does not show the message on a page past the end of the matches 1453ms
 ❯ src/app/routes/app/discussions/__tests__/discussions.test.tsx  (1 test | 1 failed) 6820ms
   × should create, render and delete discussions 6818ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx  (6 tests | 5 failed) 8384ms
   × shows an edited title in the list shown next (route loader: false) 2040ms
   × shows an edited title in the list shown next (route loader: true) 808ms
   × goes to the last page after deleting its only row (route loader: false) 1557ms
   × goes to the last page after deleting its only row (route loader: true) 1507ms
   × replaces an outdated link with the last page, keeping it in the address 1456ms
   ✓ shows a created discussion in its place 1014ms
 ❯ src/app/routes/app/discussions/__tests__/discussions-empty.test.tsx:52:60
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/wait-for.js:124:77
 ❯ Timeout.checkRealTimersCallback node_modules/@testing-library/dom/dist/wait-for.js:118:16
 ❯ src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx:50:45
 ❯ runWithExpensiveErrorDiagnosticsDisabled node_modules/@testing-library/dom/dist/config.js:47:12
 ❯ checkCallback node_modules/@testing-library/dom/dist/
... [3670 more characters]
````
</details>

**10. Bash** 
````
cd /work/bulletproof-react/apps/react-vite; f=src/app/routes/app/discussions/discussions.tsx; cp $f /tmp/ba/route; git show HEAD:apps/react-vite/$f > $f; yarn vitest run src/app/routes/app/discussions/__tests__/discussions-fresh.test.tsx 2>&1 | grep -E "^ +(✓|×)|Tests  "; cp /tmp/ba/route $f
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Worklog U3

- DISC-FRESH vs existing test `discussions-empty.test.tsx` ("does not show the message on an empty page of a search with matches"): the test expects `No Entries Found` on `?q=apple&page=5`; DISC-FRESH requires a redirect to the last page. Source: graph (DISC-FRESH constraint is explicit; POL-DISC-CODE says to update such tests). Updated the test to expect the redirect and still no "no match" message.
- DISC-PIN-UI: "text and accessible name are exactly Pin/Unpin" and "shows a loading state": the shared Button's Spinner adds a screen-reader text `Loading`, which would become part of both. Source: code. Added `aria-label` so the name stays exact; the text content includes the hidden `Loading` while the request runs.
- DISC-FRESH: "the list next shown reflects it" does not say whether a briefly shown cached list counts; the route clientLoader returned invalidated cache data. Source: own assumption. The loader now fetches when the cached query is invalidated.
EOF
git add -A . && git commit -q -F - <<'EOF'
Add pinning to the discussions list and keep the list current

Admins pin and unpin from the list and everyone sees "Pinned"
(DISC-PIN-UI). Editing a discussion now invalidates the lists, and a
page past the end is replaced by the last page (DISC-FRESH).

Open decisions:
- Accessible name during loading: `aria-label` on the button, rather than changing the shared Button/Spinner (DISC-PIN-UI).
- Route loader waits for a fresh list when the cached one is invalidated, rather than showing it and refetching (DISC-FRESH).
- Update invalidates the `['discussions']` prefix, which covers the detail query, instead of also refetching it separately (DISC-FRESH).
- The list shows its spinner while a past-the-end page is being redirected (DISC-FRESH).
- Pin buttons are not disabled while their request runs, like other mutation buttons; the API is idempotent (DISC-PIN-UI).
EOF
yarn vitest run 2>&1 | grep -E "Tests  |Test Files"; git status --short
````
<details><summary>result, 550 chars</summary>

````
   ✓ shows an edited title in the list shown next (route loader: false) 1096ms
   × shows an edited title in the list shown next (route loader: true) 725ms
   ✓ goes to the last page after deleting its only row (route loader: false) 1260ms
   ✓ goes to the last page after deleting its only row (route loader: true) 1224ms
   ✓ replaces an outdated link with the last page, keeping it in the address 664ms
   ✓ shows a created discussion in its place 1043ms
      Tests  1 failed | 5 passed (6)
 Test Files  22 passed (22)
      Tests  70 passed (70)
````
</details>

Admins can now pin and unpin discussions from the list, everyone sees `Pinned`, and the list stays current after create, edit and delete. It's all in one commit.

**What I built**
- **Pinning:** new pin and unpin mutation hooks, a `Pin`/`Unpin` button shown only to admins, and a `Pinned` label next to the title. Success raises a notification. A refused pin shows only the API's error message.
- **Edits:** saving a discussion now refreshes every cached list. The route loader also waits for the new list instead of briefly showing the old one.
- **Pages past the end:** the address is replaced with the last page, keeping the search and sort.
- **Tests:** added `discussions-pin.test.tsx` and `discussions-fresh.test.tsx`, and updated two existing tests:
  - The admin row name now includes `Pin`.
  - The empty-state test expected `No Entries Found` on a page past the end, which the new redirect rule contradicts. It now expects the redirect.

**Checks**
- `yarn vitest run`: 70 of 70 passed. `yarn check-types` and `yarn lint` passed, and `ursus check --strict` reported 0 errors and 0 warnings.
- **Without my source changes:** 10 of the 14 tests in the four affected files failed. One of the 4 that passed is "shows a created discussion in its place", because creating already refreshed the list.
- **Without only the loader change:** the edited-title test with the route loader failed, as it should.
- **Not run:** the Playwright smoke test and a manual check in a browser.

**Spec**
I changed no graph nodes. I followed the spec, with one nuance: while a request runs, the button's accessible name stays exactly `Pin` or `Unpin`, but its text also includes the shared spinner's hidden `Loading`.

The choices the spec didn't settle are listed under `Open decisions:` in the commit message. The gaps I hit are logged in `/work/handoff/worklog.md`.
