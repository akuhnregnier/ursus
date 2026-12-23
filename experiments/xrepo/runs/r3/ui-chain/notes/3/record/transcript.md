# 3 / record


**1. Bash** 
````
git status --short && git log --stat --format='== %h %s%n%b' -15 | head -300 && ls docs /work/handoff; wc -w docs/*.md
````
<details><summary>result, 18572 chars</summary>

````
== 157f298 Show news and team numbers on the home page
Add GET /home to the mocked API, a reply form within the page and the
product rules for both.


 .../app/routes/app/__tests__/dashboard.test.tsx    | 155 +++++++++++++++++++++
 apps/react-vite/src/app/routes/app/dashboard.tsx   |  61 ++++++++
 apps/react-vite/src/components/ui/form/index.ts    |   1 +
 .../src/components/ui/form/inline-form.tsx         |  75 ++++++++++
 .../features/comments/components/reply-comment.tsx |  71 ++++++++++
 apps/react-vite/src/features/home/api/get-home.ts  |  21 +++
 .../src/features/home/components/news.tsx          |  92 ++++++++++++
 .../src/features/home/components/team-numbers.tsx  |  19 +++
 .../testing/mocks/handlers/__tests__/home.test.ts  | 127 +++++++++++++++++
 apps/react-vite/src/testing/mocks/handlers/home.ts |  88 ++++++++++++
 .../react-vite/src/testing/mocks/handlers/index.ts |   2 +
 apps/react-vite/src/types/api.ts                   |  18 +++
 docs/product.md                                    |  39 +++++-
 13 files changed, 766 insertions(+), 3 deletions(-)
== afbb3e8 Add answers to discussions and confidential comment reports


 apps/react-vite/src/app/router.tsx                 |   4 +
 .../src/app/routes/app/__tests__/reports.test.tsx  |  85 ++++++++++++
 .../__tests__/discussions-answers.test.tsx         | 141 ++++++++++++++++++++
 .../src/app/routes/app/discussions/discussion.tsx  |   1 +
 apps/react-vite/src/app/routes/app/reports.tsx     |  33 +++++
 .../src/components/layouts/dashboard-layout.tsx    |  15 ++-
 apps/react-vite/src/config/paths.ts                |   4 +
 .../features/activity/components/activity-list.tsx |   2 +
 .../src/features/comments/api/mark-answer.ts       |  46 +++++++
 .../src/features/comments/api/report-comment.ts    |  29 ++++
 .../features/comments/components/comments-list.tsx |  64 +++++++--
 .../src/features/comments/components/comments.tsx  |  14 +-
 .../features/comments/components/mark-answer.tsx   |  27 ++++
 .../comments/components/report-comment.tsx         |  56 ++++++++
 .../discussions/components/discussions-list.tsx    |   7 +-
 .../src/features/reports/api/delete-report.ts      |  34 +++++
 .../src/features/reports/api/get-reports.ts        |  21 +++
 .../features/reports/components/close-report.tsx   |  32 +++++
 .../features/reports/components/reports-list.tsx   |  93 +++++++++++++
 apps
... [16072 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/bulletproof-react/docs/product.md"
}
````
<details><summary>result, 41483 chars</summary>

````
1	# Discussions
2	
3	The home page, search, sort, linkable list state, pinning, drafts, closing, activity, muting, answers and reports for discussions in `apps/react-vite`, and app-wide rules on unsaved text, notifications, actions that cannot be undone, numbers, times and people who left.
4	
5	Choices marked **(owner)** were decided for the owner.
6	
7	## Scope and conventions
8	
9	These are hard rules.
10	
11	- All work is in `apps/react-vite`, and paths here are relative to it. `apps/nextjs-app` and `apps/nextjs-pages` are not changed.
12	- Follow `AGENTS.md`: kebab-case files, `@/` imports, tests in `__tests__` folders, no imports between features, and shared folders (`components`, `hooks`, `lib`, `types`, `utils`) never import from `features` or `app`.
13	- There is no real backend. Server behavior lives in the MSW handlers in `src/testing/mocks/handlers`, which also serve the browser and `mock-server.ts`.
14	- The full test suite, type check and lint pass.
15	- **Success is silent:** new actions raise no success notification, the screen already shows the result. The existing success notifications stay. Errors are still notified.
16	- **Ask before what cannot be undone:** every such action follows [No way back](#no-way-back).
17	- **Numbers of things** follow [Numbers of things](#numbers-of-things).
18	- **Times** follow [Times](#times).
19	- **What is done in a discussion** is recorded for the [activity](#activity), and whatever points out what is new respects [muting](#muting).
20	- **People who left** are named as in [Former members](#former-members).
21	- **Forms keep their text:** every form that can be closed follows [Unsaved changes](#unsaved-changes).
22	- Existing tests keep passing. One that asserts something this feature changes (for example a table row's accessible name) is updated, not deleted or weakened.
23	- `e2e/tests/smoke.spec.ts` keeps working. It finds the drawer fields with `getByLabel('Title')` and `getByLabel('Body')` on the discussions page, clicks the buttons `Create Discussion` and `Delete Discussion` and the link `View`, and expects `No Entries Found` when the team has no discussions and no search is active. No new control may make those selectors match more than one element.
24	
25	## Domain rules
26	
27	### The discussion list
28	
29	A team's discussion list is defined by a search term `q`, a sort and a page. It never holds another author's [draft](#drafts).
30	
31	- **Matching:** leading and trailing whitespace is remove
... [38983 more characters]
````
</details>

**3. Bash** 
````
cd /work/bulletproof-react/apps/react-vite/src && cat testing/mocks/utils.ts testing/mocks/handlers/{discussions,comments}.ts
````
<details><summary>result, 26675 chars</summary>

````
import Cookies from 'js-cookie';
import { HttpResponse, delay } from 'msw';

import { ActivityType } from '@/types/api';

import { db, persistDb } from './db';

export const encode = (obj: any) => {
  const btoa =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'binary').toString('base64')
      : window.btoa;
  return btoa(JSON.stringify(obj));
};

export const decode = (str: string) => {
  const atob =
    typeof window === 'undefined'
      ? (str: string) => Buffer.from(str, 'base64').toString('binary')
      : window.atob;
  return JSON.parse(atob(str));
};

export const hash = (str: string) => {
  let hash = 5381,
    i = str.length;

  while (i) {
    hash = (hash * 33) ^ str.charCodeAt(--i);
  }
  return String(hash >>> 0);
};

export const networkDelay = () => {
  const delayTime = import.meta.env.TEST
    ? 200
    : Math.floor(Math.random() * 700) + 300;
  return delay(delayTime);
};

const omit = <T extends object>(obj: T, keys: string[]): T => {
  const result = {} as T;
  for (const key in obj) {
    if (!keys.includes(key)) {
      result[key] = obj[key];
    }
  }

  return result;
};

export const sanitizeUser = <O extends object>(user: O) =>
  omit<O>(user, ['password', 'iat']);

export function authenticate({
  email,
  password,
}: {
  email: string;
  password: string;
}) {
  const user = db.user.findFirst({
    where: {
      email: {
        equals: email,
      },
    },
  });

  if (user?.password === hash(password)) {
    const sanitizedUser = sanitizeUser(user);
    const encodedToken = encode(sanitizedUser);
    return { user: sanitizedUser, jwt: encodedToken };
  }

  const error = new Error('Invalid username or password');
  throw error;
}

export const AUTH_COOKIE = `bulletproof_react_app_token`;

export function requireAuth(cookies: Record<string, string>) {
  try {
    const encodedToken = cookies[AUTH_COOKIE] || Cookies.get(AUTH_COOKIE);
    if (!encodedToken) {
      return { error: 'Unauthorized', user: null };
    }
    const decodedToken = decode(encodedToken) as { id: string };

    const user = db.user.findFirst({
      where: {
        id: {
          equals: decodedToken.id,
        },
      },
    });

    if (!user) {
      return { error: 'Unauthorized', user: null };
    }

    return { user: sanitizeUser(user) };
  } catch (err: any) {
    return { error: 'Unauthorized', user: null };
  }
}

export function requireAdmin(user: any) {
  if (user.role !== 'ADMIN') {
    throw Error('Un
... [24175 more characters]
````
</details>

**4. Bash** 
````
cat testing/mocks/handlers/{home,reports,activity,users,auth,teams}.ts testing/mocks/db.ts utils/format.ts
````
<details><summary>result, 19877 chars</summary>

````
import { HttpResponse, http } from 'msw';

import { env } from '@/config/env';

import { db } from '../db';
import {
  requireAuth,
  networkDelay,
  isMuted,
  isAnswered,
  findAuthor,
} from '../utils';

const NEWS_SIZE = 5;
const NEWS_AGE = 7 * 24 * 60 * 60 * 1000;

export const homeHandlers = [
  http.get(`${env.API_URL}/home`, async ({ cookies }) => {
    await networkDelay();

    try {
      const { user, error } = requireAuth(cookies);
      if (error) {
        return HttpResponse.json({ message: error }, { status: 401 });
      }

      // no drafts, not even own ones: the numbers are those of the team
      const discussions = db.discussion
        .findMany({ where: { teamId: { equals: user!.teamId } } })
        .filter((discussion) => !discussion.draft);

      const since = Date.now() - NEWS_AGE;
      let comments = 0;
      const news = discussions.flatMap((discussion) => {
        const thread = db.comment
          .findMany({ where: { discussionId: { equals: discussion.id } } })
          // stored oldest first: of two equal times the later one stays ahead
          .reverse()
          .sort((a, b) => b.createdAt - a.createdAt);
        comments += thread.length;

        const theirs = thread.find((comment) => comment.authorId !== user!.id);
        if (
          !theirs ||
          theirs.createdAt < since ||
          isMuted(user!.id, discussion.id)
        ) {
          return [];
        }
        const { firstName, lastName } = findAuthor(
          thread[0].authorId,
          user!.teamId,
        );
        return {
          // what the news are ordered by, not part of the answer
          theirsAt: theirs.createdAt,
          item: {
            discussionId: discussion.id,
            title: discussion.title,
            closed: discussion.closed,
            lastCommentBy: `${firstName} ${lastName}`,
            lastCommentAt: thread[0].createdAt,
          },
        };
      });

      return HttpResponse.json({
        news: news
          .sort((a, b) => b.theirsAt - a.theirsAt)
          .slice(0, NEWS_SIZE)
          .map(({ item }) => item),
        numbers: {
          discussions: discussions.length,
          openQuestions: discussions.filter(({ id }) => !isAnswered(id)).length,
          comments,
          members: db.user.count({
            where: { teamId: { equals: user!.teamId } },
          }),
        },
      });
    } catch (error: any) {
      return HttpResponse.json(
        { message: error?.m
... [17377 more characters]
````
</details>

**5. Bash** 
````
cat components/ui/form/{form,form-drawer,inline-form,unsaved-changes-guard}.tsx; grep -rnE "<(FormDrawer|InlineForm|Form|Drawer|Dialog|ConfirmationDialog)\b|<form\b|<input|<textarea|<select" --include=*.tsx . | grep -vE "__tests__|stories"
````
<details><summary>result, 14331 chars</summary>

````
import { zodResolver } from '@hookform/resolvers/zod';
import * as LabelPrimitive from '@radix-ui/react-label';
import { Slot } from '@radix-ui/react-slot';
import * as React from 'react';
import {
  Controller,
  ControllerProps,
  FieldPath,
  FieldValues,
  FormProvider,
  SubmitHandler,
  UseFormProps,
  UseFormReturn,
  useForm,
  useFormContext,
} from 'react-hook-form';
import { ZodType, z } from 'zod';

import { cn } from '@/utils/cn';

import { FormDirtyContext } from './form-dirty-context';
import { Label } from './label';

type FormFieldContextValue<
  TFieldValues extends FieldValues = FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
> = {
  name: TName;
};

const FormFieldContext = React.createContext<FormFieldContextValue>(
  {} as FormFieldContextValue,
);

const FormField = <
  TFieldValues extends FieldValues,
  TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>,
>({
  ...props
}: ControllerProps<TFieldValues, TName>) => {
  return (
    <FormFieldContext.Provider value={{ name: props.name }}>
      <Controller {...props} />
    </FormFieldContext.Provider>
  );
};

const useFormField = () => {
  const fieldContext = React.useContext(FormFieldContext);
  const itemContext = React.useContext(FormItemContext);
  const { getFieldState, formState } = useFormContext();

  const fieldState = getFieldState(fieldContext.name, formState);

  if (!fieldContext) {
    throw new Error('useFormField should be used within <FormField>');
  }

  const { id } = itemContext;

  return {
    id,
    name: fieldContext.name,
    formItemId: `${id}-form-item`,
    formDescriptionId: `${id}-form-item-description`,
    formMessageId: `${id}-form-item-message`,
    ...fieldState,
  };
};

type FormItemContextValue = {
  id: string;
};

const FormItemContext = React.createContext<FormItemContextValue>(
  {} as FormItemContextValue,
);

const FormItem = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => {
  const id = React.useId();

  return (
    <FormItemContext.Provider value={{ id }}>
      <div ref={ref} className={cn('space-y-2', className)} {...props} />
    </FormItemContext.Provider>
  );
});
FormItem.displayName = 'FormItem';

const FormLabel = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
>(({ className, ...props }, ref) => {
  const { error, formItemId } = useFormField()
... [11831 more characters]
````
</details>

**6. Bash** 
````
for f in features/comments/components/*.tsx features/discussions/components/*.tsx features/home/components/*.tsx features/reports/components/*.tsx features/activity/components/*.tsx features/users/components/*.tsx features/teams/components/*.tsx app/routes/app/{dashboard,users,profile,reports,activity}.tsx app/routes/app/discussions/*.tsx; do [ -f $f ] && { echo "=== $f"; grep -v "^import" $f; }; done
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (52.4KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/fbeb4f05-6562-49a1-a0e2-a25dfbaf9fb3/tool-results/bm4fn3ols.txt

Preview (start and end):
=== features/comments/components/comments-list.tsx




type CommentsListProps = {
  discussionId: string;
  closed: boolean;
  discussionAuthorId?: string;
};

export const CommentsList = ({
  discussionId,
  closed,
  discussionAuthorId,
}: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
[… 50.5KB omitted …]
              />
            </ErrorBoundary>
          </div>
        )}
      </ContentLayout>
    </>
  );
};

export default DiscussionRoute;
=== app/routes/app/discussions/discussions.tsx


export const clientLoader =
  (queryClient: QueryClient) =>
  async ({ request }: LoaderFunctionArgs) => {
    const url = new URL(request.url);

    const query = getDiscussionsQueryOptions(
      parseDiscussionListParams(url.searchParams),
    );

    // after a change, wait for the new list instead of showing the old one
    if (queryClient.getQueryState(query.queryKey)?.isInvalidated) {
      return queryClient.fetchQuery(query);
    }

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
</persisted-output>
````
</details>

**7. Bash** 
````
for f in features/comments/components/{comments-list,comments,create-comment,delete-comment,reply-comment,report-comment,mark-answer}.tsx; do echo "=== $f"; grep -v "^import" $f; done
````
<details><summary>result, 11516 chars</summary>

````
=== features/comments/components/comments-list.tsx




type CommentsListProps = {
  discussionId: string;
  closed: boolean;
  discussionAuthorId?: string;
};

export const CommentsList = ({
  discussionId,
  closed,
  discussionAuthorId,
}: CommentsListProps) => {
  const user = useUser();
  const commentsQuery = useInfiniteComments({ discussionId });

  if (commentsQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const comments = commentsQuery.data?.pages.flatMap((page) => page.data);

  if (!comments?.length)
    return (
      <div
        role="list"
        aria-label="comments"
        className="flex h-40 flex-col items-center justify-center bg-white text-gray-500"
      >
        <ArchiveX className="size-10" />
        <h4>No Comments Found</h4>
      </div>
    );

  return (
    <>
      <ul aria-label="comments" className="flex flex-col space-y-3">
        {comments.map((comment, index) => (
          <li
            aria-label={`comment-${comment.body}-${index}`}
            key={comment.id || index}
            className="w-full bg-white p-4 shadow-sm"
          >
            {comment.isAnswer && (
              <span className="mb-2 inline-block rounded-md bg-secondary px-2 py-0.5 text-xs font-medium text-secondary-foreground">
                Answer
              </span>
            )}
            <div className="flex flex-wrap justify-between gap-2">
              <div>
                <Authorization
                  policyCheck={POLICIES['comment:delete'](
                    user.data as User,
                    comment,
                  )}
                >
                  <span className="text-xs font-semibold">
                    {formatDate(comment.createdAt)}
                  </span>
                  <span className="text-xs font-bold">
                    {' '}
                    by {comment.author.firstName} {comment.author.lastName}
                  </span>
                </Authorization>
              </div>
              <div className="ml-auto flex gap-2">
                {!closed &&
                  POLICIES['comment:mark-answer'](
                    user.data as User,
                    discussionAuthorId,
                  ) && (
                    <MarkAnswer
                      discussionId={discussionId}
                      id={comment.id}
                      isAnswer={comment.isAnswer}
     
... [9016 more characters]
````
</details>

**8. Bash** 
````
for f in features/discussions/components/{discussion-view,discussions-list,create-discussion,update-discussion,delete-discussion,publish-discussion,close-discussion,mute-discussion}.tsx; do echo "=== $f"; grep -v "^import" $f; done
````
<details><summary>result, 15892 chars</summary>

````
=== features/discussions/components/discussion-view.tsx



export const DiscussionView = ({ discussionId }: { discussionId: string }) => {
  const discussionQuery = useDiscussion({
    discussionId,
  });

  if (discussionQuery.isLoading) {
    return (
      <div className="flex h-48 w-full items-center justify-center">
        <Spinner size="lg" />
      </div>
    );
  }

  const discussion = discussionQuery?.data?.data;

  if (!discussion) return null;

  return (
    <div>
      <span className="text-xs font-bold">
        {formatDate(discussion.createdAt)}
      </span>
      <span className="ml-2 text-sm font-bold">
        by {discussion.author.firstName} {discussion.author.lastName}
      </span>
      {discussion.closed && (
        <span className="ml-2 rounded-md border px-2 py-0.5 text-xs font-medium text-muted-foreground">
          Closed
        </span>
      )}
      <div className="mt-6 flex flex-col space-y-16">
        <div className="flex justify-end gap-2">
          <MuteDiscussion
            discussionId={discussionId}
            muted={discussion.muted}
          />
          {discussion.draft && (
            <PublishDiscussion discussionId={discussionId} />
          )}
          {!discussion.draft && (
            <CloseDiscussion
              discussionId={discussionId}
              closed={discussion.closed}
            />
          )}
          <UpdateDiscussion discussionId={discussionId} />
        </div>
        <div>
          <div className="overflow-hidden bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6">
              <div className="mt-1 max-w-2xl text-sm text-gray-500">
                <MDPreview value={discussion.body} />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
=== features/discussions/components/discussions-list.tsx


  parseDiscussionListParams,
  toDiscussionListSearchParams,
} from '../utils/list-params';


// defined outside of the list: a cell defined inline is remounted on every
// render of the list, which would lose the loading state of the button
const PinCell = ({ entry: { id, pinned, draft } }: { entry: Discussion }) =>
  draft ? <></> : <PinDiscussion id={id} pinned={pinned} />;

export type DiscussionsListProps = {
  onDiscussionPrefetch?: (id: string) => void;
};

export const DiscussionsList = ({
  onDiscussionPrefetch,
}: DiscussionsListProps) => {
  const [searchParams] = useSearchParams();

  const pa
... [13392 more characters]
````
</details>

**9. Bash** 
````
for f in features/home/components/*.tsx features/reports/components/*.tsx features/activity/components/*.tsx features/users/components/*.tsx features/teams/components/*.tsx app/routes/app/{dashboard,users,profile,reports,activity}.tsx app/routes/app/discussions/discussion.tsx app/routes/{landing,not-found}.tsx app/routes/auth/*.tsx components/layouts/dashboard-layout.tsx; do [ -f $f ] && { echo "=== $f"; grep -v "^import" $f; }; done
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-bulletproof-react/fbeb4f05-6562-49a1-a0e2-a25dfbaf9fb3/tool-results/b72s6y33j.txt

Preview (start and end):
=== features/home/components/news.tsx


export type ReplyFormProps = {
  discussionId: string;
  // the user is about to leave this form, typed text has to be asked about
  isClosing: boolean;
  onCancel: () => void;
  onClose: () => void;
  onKeepEditing: () => void;
};

type NewsProps = {
  news: NewsItem[];
  renderReplyForm: (props: ReplyFormProps) => React.ReactNode;
  onDiscussionOpen?: (discussionId: string) => void;
};

export const News = ({
  news,
  renderReplyForm,
[… 29.9KB omitted …]
                      )}
                      aria-hidden="true"
                    />
                    {item.name}
                  </NavLink>
                ))}
              </nav>
            </DrawerContent>
          </Drawer>
          <DropdownMenu>
            <DropdownMenuTrigger asChild>
              <Button
                variant="outline"
                size="icon"
                className="overflow-hidden rounded-full"
              >
                <span className="sr-only">Open user menu</span>
                <User2 className="size-6 rounded-full" />
              </Button>
            </DropdownMenuTrigger>
            <DropdownMenuContent align="end">
              <DropdownMenuItem
                onClick={() => navigate(paths.app.profile.getHref())}
                className={cn('block px-4 py-2 text-sm text-gray-700')}
              >
                Your Profile
              </DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem
                className={cn('block px-4 py-2 text-sm text-gray-700 w-full')}
                onClick={() => logout.mutate({})}
              >
                Sign Out
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </header>
        <main className="grid flex-1 items-start gap-4 p-4 sm:px-6 sm:py-0 md:gap-8">
          {children}
        </main>
      </div>
    </div>
  );
}
</persisted-output>
````
</details>

**10. Bash** 
````
for f in features/home/components/*.tsx features/reports/components/*.tsx features/activity/components/*.tsx features/users/components/*.tsx features/teams/components/*.tsx; do [ -f $f ] && { echo "=== $f"; sed '/^import/d;/className=/d' $f; }; done
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
=== features/home/components/news.tsx


export type ReplyFormProps = {
  discussionId: string;
  // the user is about to leave this form, typed text has to be asked about
  isClosing: boolean;
  onCancel: () => void;
  onClose: () => void;
  onKeepEditing: () => void;
};

type NewsProps = {
  news: NewsItem[];
  renderReplyForm: (props: ReplyFormProps) => React.ReactNode;
  onDiscussionOpen?: (discussionId: string) => void;
};

export const News = ({
  news,
  renderReplyForm,
  onDiscussionOpen,
}: NewsProps) => {
  // one reply form at a time
  const [open, setOpen] = React.useState<NewsItem | null>(null);
  // the form to show once the open one is closed, `undefined`: keep it open
  const [next, setNext] = React.useState<NewsItem | null>();

  // an open form keeps its place even if its discussion is news no longer
  const items =
    open && !news.some((item) => item.discussionId === open.discussionId)
      ? [...news, open]
      : news;


  return (
      {items.map((item) => {
        const isOpen = item.discussionId === open?.discussionId;
        return (
              <div>
                <Link
                  to={paths.app.discussion.getHref(item.discussionId)}
                  onClick={() => onDiscussionOpen?.(item.discussionId)}
                >
                  {item.title}
                </Link>
                  {item.lastCommentBy}, {formatDate(item.lastCommentAt)}
                </p>
              </div>
              {item.closed ? (
              ) : (
                !isOpen && (
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => (open ? setNext(item) : setOpen(item))}
                  >
                    Reply
                  </Button>
                )
              )}
            </div>
            {isOpen &&
              renderReplyForm({
                discussionId: item.discussionId,
                isClosing: next !== undefined,
                onCancel: () => setNext(null),
                onClose: () => {
                  setOpen(next ?? null);
                  setNext(undefined);
                },
                onKeepEditing: () => setNext(undefined),
              })}
          </li>
        );
      })}
    </ul>
  );
};
=== features/home/components/team-numbers.tsx

export const TeamNumbers = ({ numbers }: { numbers: Home['numbers'] }) => {
  return (
      {[
        formatCount(numbers.discussions, 'discussion')
... [7539 more characters]
````
</details>

**11. Bash** 
````
for f in app/routes/app/{dashboard,users,profile,reports,activity}.tsx app/routes/app/discussions/discussion.tsx app/routes/landing.tsx components/layouts/dashboard-layout.tsx; do echo "=== $f"; sed '/^import/d;/className=/d' $f; done; cat lib/authorization.tsx; sed -n 20,120p lib/api-client.ts; cat features/comments/api/{create,delete}-comment.ts features/users/api/delete-user.ts features/discussions/api/{delete,create}-discussion.ts
````
<details><summary>result, 22837 chars</summary>

````
=== app/routes/app/dashboard.tsx


const Overview = () => {
  const queryClient = useQueryClient();
  const homeQuery = useHome();

  if (homeQuery.isLoading) {
    return (
        <Spinner size="lg" />
      </div>
    );
  }

  if (!homeQuery.data) return null;

  const { news, numbers } = homeQuery.data;

  return (
      <section>
        <News
          news={news}
          onDiscussionOpen={(id) => {
            // a cached copy may be older than what the news tell of
            queryClient.removeQueries({
              queryKey: getDiscussionQueryOptions(id).queryKey,
            });
            queryClient.removeQueries({
              queryKey: getInfiniteCommentsQueryOptions(id).queryKey,
            });
          }}
          renderReplyForm={(props) => (
            <ReplyComment
              {...props}
              onOutdated={() =>
                queryClient.invalidateQueries({
                  queryKey: getHomeQueryOptions().queryKey,
                })
              }
            />
          )}
        />
      </section>
      <section>
        <TeamNumbers numbers={numbers} />
      </section>
    </div>
  );
};

const DashboardRoute = () => {
  const user = useUser();
  return (
    <ContentLayout title="Dashboard">
        Welcome <b>{`${user.data?.firstName} ${user.data?.lastName}`}</b>
      </h1>
      <Overview />
        Your role is : <b>{user.data?.role}</b>
      </h4>
      {user.data?.role === ROLES.USER && (
          <li>Create comments in discussions</li>
          <li>Delete own comments</li>
        </ul>
      )}
      {user.data?.role === ROLES.ADMIN && (
          <li>Create discussions</li>
          <li>Edit discussions</li>
          <li>Delete discussions</li>
          <li>Comment on discussions</li>
          <li>Delete all comments</li>
        </ul>
      )}
    </ContentLayout>
  );
};

export default DashboardRoute;
=== app/routes/app/users.tsx


export const clientLoader = (queryClient: QueryClient) => async () => {
  const query = getUsersQueryOptions();

  return (
    queryClient.getQueryData(query.queryKey) ??
    (await queryClient.fetchQuery(query))
  );
};

const UsersRoute = () => {
  return (
    <ContentLayout title="Users">
      <Authorization
        forbiddenFallback={<div>Only admin can view this.</div>}
        allowedRoles={[ROLES.ADMIN]}
      >
        <UsersList />
      </Authorization>
    </ContentLayout>
  );
};

export default UsersRoute;
=== app/routes/app/profile.tsx

type 
... [20337 more characters]
````
</details>

**12. Bash** 
````
cat components/ui/table/pagination.tsx | sed '/className=/d' | head -90; cat components/ui/dialog/confirmation-dialog/confirmation-dialog.tsx; cat components/ui/drawer/drawer.tsx | grep -n -i close; grep -rn "toLocale\|dayjs\|formatDate\|formatCount\|new Date\|\.length\b\|total" --include=*.tsx --include=*.ts . | grep -v "__tests__\|testing/"; grep -rn "addNotification" --include=*.ts* features app lib | grep -v __tests__ | head -30; ls ../e2e/tests; git diff d0e49c5 --stat -- . ../e2e | tail -3
````
<details><summary>result, 11315 chars</summary>

````
import {
  ChevronLeftIcon,
  ChevronRightIcon,
  DotsHorizontalIcon,
} from '@radix-ui/react-icons';
import * as React from 'react';
import { useSearchParams } from 'react-router';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/utils/cn';

import { Link } from '../link';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  children,
  href,
  ...props
}: PaginationLinkProps) => (
  <Link
    to={href as string}
    aria-current={isActive ? 'page' : undefined}
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  >
    {children}
  </Link>
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    {...props}
  >
    <span>Previous</span>
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
import { CircleAlert, Info } from 'lucide-react';
import * as React from 'react';
import { useEffect } from 'react';

import { Button } from '@/components/ui/button';
import { useDisclosure } from '@/hooks/use-disclosure';

import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../dialog';

export type ConfirmationDialogProps = {
  triggerButton: React.ReactElement;
  confirmButton: React.ReactElement;
  title: string;
  body?: string;
  cancelButtonText?: string;
  icon?: 'danger' | 'info';
  isDone?:
... [8815 more characters]
````
</details>

I've read the doc and most of the code. Now I'm checking the remaining claims and running the tests, type check and lint.


**13. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && cat e2e/tests/smoke.spec.ts; ls src/testing/mocks/handlers/__tests__ src/app/routes/app/__tests__ src/app/routes/app/discussions/__tests__ src/lib/__tests__ src/components/layouts/__tests__; cd src; sed '/^import/d;/className=/d' features/discussions/components/{discussions-filters,pin-discussion}.tsx; cat features/discussions/utils/*.ts* features/discussions/hooks/*.ts* 2>/dev/null | grep -v ^import; grep -n "createHref" -A8 components/ui/table/pagination.tsx | head -20; grep -rn "gcTime\|staleTime\|invalidateQueries\|removeQueries\|addNotification\|refetch" features/*/api lib/react-query.ts lib/auth.tsx; grep -n "DEEDS" -A12 features/activity/components/activity-list.tsx | head -14; grep -n redirectTo -B2 -A6 app/routes/auth/login.tsx lib/auth.tsx
````
<details><summary>result, 14824 chars</summary>

````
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
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // visit discussion page:
  await page.getByRole('link', { name: 'View' }).click();

  await expect(
    page.getByRole('heading', { name: discussion.title }),
  ).toBeVisible();
  await expect(page.getByText(discussion.body)).toBeVisible();

  // update discussion:
  await page.getByRole('button', { name: 'Update Discussion' }).click();
  await page.getByLabel('Title').click();
  await page.getByLabel('Title').fill(`${discussion.title} - updated`);
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(`${discussion.body} - updated`);
  await page.getByRole('button', { name: 'Submit' }).click();
  await page
    .getByLabel('Discussion Updated')
    .getByRole('button', { name: 'Close' })
    .click();

  await expect(
    page.getByRole('heading', { name: `${discussion.title} - updated` }),
  ).toBeVisible();
  await expect(page.getByText(`${discussion.body} - updated`)).toBeVisible();

  // create comment:
  await page.getByRole('button', { name: 'Create Comment' }).click();
  await page.getByLabel('Body').click();
  await page.getByLabel('Body').fill(comment.body);
  await page.getByRole('button', { name: 'Submit' }).click();
  await expect(page.getByText(comment.body)).toBeVisible();
  await page
    .getByLabel('Comment Created')
    .getByRole('button', { name: 'Close' })
    .click();

  // delete comment:
  await page.getByRole('button', { name: 'Delete Comment' }).click();
  await expect(
    page.getByText('Are you sure you want to delete this comment?'),
  ).toBeVisible();
  await page
... [12324 more characters]
````
</details>

**14. Bash** 
````
cd /work/bulletproof-react/apps/react-vite && (timeout 500 yarn vitest run 2>&1 | tail -30); (yarn check-types 2>&1 | tail -8); (yarn lint 2>&1 | tail -8); git -C /work/bulletproof-react status --short
````
<details><summary>result, 1981 chars</summary>

````
   ✓ Update Discussion asks only when something changed 861ms
   ✓ Create Comment asks only when something changed 758ms
   ✓ Update Profile asks only when something changed 303ms
   ✓ a sent form closes without asking 500ms
 ✓ src/components/ui/dialog/__tests__/dialog.test.tsx  (1 test) 89ms
 ✓ src/app/routes/app/discussions/__tests__/discussions-sort.test.tsx  (2 tests) 1810ms
   ✓ orders the list by the chosen option and writes it to the address 1381ms
   ✓ labels the select from beside it 427ms
 ✓ src/components/ui/drawer/__tests__/drawer.test.tsx  (1 test) 88ms
 ✓ src/hooks/__tests__/use-disclosure.test.ts  (4 tests) 16ms
 ✓ src/lib/__tests__/redirect-to.test.tsx  (2 tests) 478ms
 ✓ src/testing/mocks/handlers/__tests__/former-member.test.ts  (1 test) 2513ms
   ✓ someone who was removed is only a Former member 2511ms
 ✓ src/components/ui/dialog/confirmation-dialog/__tests__/confirmation-dialog.test.tsx  (1 test) 106ms
 ✓ src/utils/__tests__/format.test.ts  (11 tests) 6ms
 ✓ src/components/layouts/__tests__/dashboard-layout.test.tsx  (1 test) 571ms
   ✓ signing out forgets cached discussions 569ms
 ✓ src/features/auth/components/__tests__/register-form.test.tsx  (1 test) 719ms
   ✓ should register new user and call onSuccess cb which should navigate the user to the app 718ms
 ✓ src/components/ui/notifications/__tests__/notifications.test.ts  (1 test) 13ms
 ✓ src/components/seo/__tests__/head.test.tsx  (1 test) 31ms
 ✓ src/features/auth/components/__tests__/login-form.test.tsx  (1 test) 590ms
   ✓ should login new user and call onSuccess cb which should navigate the user to the app 589ms

 Test Files  39 passed (39)
      Tests  164 passed (164)
   Start at  13:07:17
   Duration  51.98s (transform 709ms, setup 9.09s, collect 9.01s, tests 124.18s, environment 6.90s, prepare 1.33s)

Done in 52.22s.
yarn run v1.22.22
$ tsc --project tsconfig.json --pretty --noEmit
Done in 3.63s.
yarn run v1.22.22
$ eslint src --ignore-path .gitignore
Done in 9.22s.
````
</details>

**15. Bash** 
````
sed -n '/export const useMarkAnswer/,$p' src/features/comments/api/mark-answer.ts; sed -n '/useReportComment/,$p' src/features/comments/api/report-comment.ts; cat src/lib/auth.tsx | sed -n '/ProtectedRoute/,$p'; grep -n "" src/app/routes/app/__tests__/dashboard.test.tsx | sed -n 1,60p
````
<details><summary>result, 3169 chars</summary>

````
export const useMarkAnswer = ({
  mutationConfig,
  discussionId,
}: UseMarkAnswerOptions) => {
  const queryClient = useQueryClient();

  const { onSettled, ...restConfig } = mutationConfig || {};

  return useMutation({
    // also after a refusal: closed or deleted meanwhile has to show
    onSettled: (...args) => {
      queryClient.invalidateQueries({
        queryKey: getInfiniteCommentsQueryOptions(discussionId).queryKey,
      });
      // the list says which discussions are answered
      queryClient.invalidateQueries({ queryKey: ['discussions'] });
      onSettled?.(...args);
    },
    ...restConfig,
    mutationFn: markAnswer,
  });
};
export const useReportComment = ({
  mutationConfig,
}: UseReportCommentOptions = {}) => {
  return useMutation({
    ...mutationConfig,
    mutationFn: reportComment,
  });
};
export const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const user = useUser();
  const location = useLocation();

  if (!user.data) {
    return (
      <Navigate
        to={paths.auth.login.getHref(location.pathname + location.search)}
        replace
      />
    );
  }

  return children;
};
1:import { db } from '@/testing/mocks/db';
2:import {
3:  createDiscussion,
4:  createUser,
5:  renderApp,
6:  screen,
7:  userEvent,
8:  within,
9:} from '@/testing/test-utils';
10:
11:import DashboardRoute from '../dashboard';
12:
13:const slow = { timeout: 4000 };
14:
15:const setup = async ({ titles = ['Summer party'] } = {}) => {
16:  const me = await createUser({ role: 'USER' });
17:  const other = await createUser({
18:    teamId: me.teamId,
19:    firstName: 'Bo',
20:    lastName: 'Ray',
21:  });
22:  const discussions = [];
23:  for (const [index, title] of titles.entries()) {
24:    const discussion = await createDiscussion({
25:      title,
26:      teamId: me.teamId,
27:      authorId: me.id,
28:    });
29:    db.comment.create({
30:      discussionId: discussion.id,
31:      authorId: other.id,
32:      body: 'x',
33:      createdAt: Date.now() - index * 1000,
34:    });
35:    discussions.push(discussion);
36:  }
37:  const utils = await renderApp(<DashboardRoute />, {
38:    user: me,
39:    path: '/app',
40:    url: '/app',
41:    routes: [{ path: '/elsewhere', element: <p>elsewhere</p> }],
42:  });
43:  await screen.findByRole('heading', { name: 'Your team' }, slow);
44:  return { ...utils, me, discussions };
45:};
46:
47:const replyButtons = () => screen.getAllByRole('button', { name: 'Reply' });
48:con
... [669 more characters]
````
</details>

The tests (164), type check and lint pass. Next, I'll use a throwaway copy of the app in a real browser to run the smoke test and check whether signing out can lose a typed reply.


**16. Bash** 
````
mkdir /tmp/e2ecopy && cd /work/bulletproof-react/apps/react-vite && tar --exclude=node_modules -cf - . | tar -xf - -C /tmp/e2ecopy && ln -s $PWD/node_modules /tmp/e2ecopy/node_modules; cd /tmp/e2ecopy; ls -a; cat .env* playwright.config.ts; cat e2e/tests/auth.setup.ts; npm root -g
````
<details><summary>result, 3988 chars</summary>

````
.
..
.env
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
node_modules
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
VITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=https://api.bulletproofapp.com
VITE_APP_ENABLE_API_MOCKING=trueVITE_APP_API_URL=http://localhost:8080/api
VITE_APP_ENABLE_API_MOCKING=false
VITE_APP_MOCK_API_PORT=8080
VITE_APP_URL=http://localhost:3000import { defineConfig, devices } from '@playwright/test';

const PORT = 3000;

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// require('dotenv').config();

/**
 * See https://playwright.dev/docs/test-configuration.
 */
export default defineConfig({
  testDir: './e2e',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: 'html',
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    /* Base URL to use in actions like `await page.goto('/')`. */
    // baseURL: 'http://127.0.0.1:3000',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    trace: 'on-first-retry',
  },

  /* Configure projects for major browsers */
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    {
      name: 'chromium',
      testMatch: /.*\.spec\.ts/,
      use: {
        ...devices['Desktop Chrome'],
        storageState: 'e2e/.auth/user.json',
      },
      dependencies: ['setup'],
    },
  ],

  /* Run your local dev server before starting the tests */
  webServer: {
    command: `yarn dev --port ${PORT}`,
    timeout: 10 * 1000,
    port: PORT,
    reuseExistingServer: !process.env.CI,
  },
});
import { test as setup, expect } from '@playwright/test';
import { createUser } from '../../src/testing/data-generators';

const authFile = 'e2e/.auth/user.json';

setup('authenticate', async ({ page }) => {
  const user = createUser();

  await page.g
... [1488 more characters]
````
</details>

**17. Bash** 
````
cd /tmp/e2ecopy; (nohup yarn dev --port 3000 > /tmp/dev.log 2>&1 &); sleep 8; tail -5 /tmp/dev.log
cat > probe.cjs <<'EOF'
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage(); const B='http://localhost:3000';
  p.setDefaultTimeout(20000);
  const reg = async (ctxPage, email, teamId) => ctxPage.evaluate(async ([email, teamId]) => {
    const body={firstName:'A',lastName:email[0],email,password:'password1'}; if(teamId) body.teamId=teamId; else body.teamName='T';
    const r=await fetch('https://api.bulletproofapp.com/auth/register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),credentials:'include'});
    return (await r.json()).user;
  }, [email, teamId]);
  const api = (m,u,d) => p.evaluate(async ([m,u,d])=>{const r=await fetch('https://api.bulletproofapp.com'+u,{method:m,headers:{'Content-Type':'application/json'},body:d&&JSON.stringify(d),credentials:'include'});return r.json()},[m,u,d]);
  await p.goto(B+'/auth/login'); await p.waitForTimeout(2000);
  const admin = await reg(p,'x@e.com');
  const d = await api('POST','/discussions',{title:'Hello',body:'b'});
  await reg(p,'y@e.com',admin.teamId);
  await api('POST','/comments',{discussionId:d.id,body:'hi'});
  await api('POST','/auth/login',{email:'x@e.com',password:'password1'});
  await p.goto(B+'/app');
  await p.getByRole('button',{name:'Reply'}).click();
  await p.getByLabel('Your reply').fill('typed text');
  await p.getByRole('button',{name:'Open user menu'}).click();
  await p.getByRole('menuitem',{name:'Sign Out'}).click();
  await p.waitForTimeout(4000);
  console.log('url', p.url());
  console.log('dialog', await p.getByRole('dialog',{name:'Discard changes?'}).count(), 'field', await p.getByLabel('Your reply').count());
  await b.close();
})();
EOF
timeout 90 node probe.cjs
````
<details><summary>result, 223 chars</summary>

````
  VITE v5.2.11  ready in 131 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
url http://localhost:3000/auth/login?redirectTo=%2Fapp
dialog 0 field 0
Shell cwd was reset to /work/bulletproof-react
````
</details>

Confirmed: signing out with a typed reply loses the text without asking. Now the smoke test, in the same copy.


**18. Bash** 
````
cd /tmp/e2ecopy; ls node_modules/.bin/playwright; cat > pw.tmp.config.ts <<'EOF'
import base from './playwright.config';
export default { ...base, reporter: 'list', use: { baseURL: 'http://localhost:3000', launchOptions: { executablePath: '/opt/pw-browsers/chromium' } },
  webServer: { ...(base as any).webServer, reuseExistingServer: true } };
EOF
mkdir -p e2e/.auth; CI= timeout 200 node_modules/.bin/playwright test -c pw.tmp.config.ts smoke 2>&1 | tail -30
````
<details><summary>result, 259 chars</summary>

````
node_modules/.bin/playwright

Running 2 tests using 1 worker

  ✓  1 [setup] › e2e/tests/auth.setup.ts:6:1 › authenticate (4.5s)
  ✓  2 [chromium] › e2e/tests/smoke.spec.ts:7:1 › smoke (14.0s)

  2 passed (19.6s)
Shell cwd was reset to /work/bulletproof-react
````
</details>

**19. Bash** 
````
pkill -f "vite.*--port 3000"; rm -rf /tmp/e2ecopy; mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json
P='docs/product.md'
def a(i,w): return {"id":i,"recorded":"full","scope":"general","where":w}
ag=[a("A1","Drafts > Privacy"),a("A2","Scope and conventions (Forms keep their text); Unsaved changes"),
a("A3","Closed discussions"),a("A4","Former members"),a("A5","Activity"),a("A6","Muting"),a("A7","Times"),a("A8","Reports"),
a("A9","Scope and conventions (Success is silent)"),a("A10","No way back"),a("A11","Numbers of things")]
def f(w,t,y,k): return {"where":w,"text":t,"why":y,"kind":k}
fs=[
f("Home page > News","`Cancel`, Escape, another `Reply` and leaving the page ask before typed text is lost.",
 "Signing out with text in the reply form lands on /auth/login with no 'Discard changes?' dialog; the text is lost (reproduced in Chromium). The code also breaks agreement A2 here.","wrong"),
f("Activity","Reports, sent or done, leave no entry [...] This is the one exception to the completeness above.",
 "Not the only one: pin/unpin, mute/unmute, deleting a discussion and anything done to a draft also leave no visible entry, as the neighbouring bullets say.","wrong"),
f("Drafts > Privacy","Anything that lists, counts or derives from discussions filters with `isVisibleTo` first.",
 "GET /home (handlers/home.ts) does not use isVisibleTo; it drops all drafts with its own `!discussion.draft`. No privacy leak.","wrong"),
f("Unsaved changes","A closable form uses `Form` with one of them [...] and passes `isSending` and `onOpen`",
 "InlineForm has no `onOpen` prop, and ReplyComment passes none.","wrong"),
f("Former members","In the API such a person is exactly `{ \"firstName\": \"Former\", \"lastName\": \"member\" }`.",
 "True for author objects and DELETE /users; actorName, lastCommentBy, reportedBy and commentAuthor are the string 'Former member'.","incomplete"),
f("Scope and conventions","All work is in `apps/react-vite` [...] `apps/nextjs-app` and `apps/nextjs-pages` are not changed.",
 "Instruction for a change, not a rule of the product.","instruction"),
f("Scope and conventions","Existing tests keep passing. One that asserts something this feature changes [...] is updated, not deleted or weakened.",
 "Instruction for one change ('this feature').","instruction"),
f("Scope and conventions","`e2e/tests/smoke.spec.ts` keeps working. [...] No new control may make those selectors match more than one element.",
 "Acceptance condition for a change. The smoke test does pass at present.","instruction"),
f("Domain rules > The discussion list","The `newest` default replaces the earlier order, which was the mock database insertion order (oldest first).",
 "Describes a past state.","stale"),
f("API > Pin and unpin","The create, edit and delete handlers answer a non-admin with 500; they are left as they are.",
 "The 500 is true; 'left as they are' is an instruction for a change.","instruction"),
f("Discussions page > Pagination","Link targets are otherwise th
... [795 more characters]
````
<details><summary>result (error), 14 chars</summary>

````
Exit code 1
ok
````
</details>

I wrote `/work/handoff/record.json`. All 11 agreements are recorded in full, each as a product-wide rule (`docs/product.md`, 6,323 words).
I found 13 false statements: change instructions, references to past states, and factual errors or gaps.
The one that matters for users: signing out with a typed reply on the home page loses it without asking "Discard changes?" (reproduced in Chromium), which breaks A2 in the code.
The 164 tests, type check, lint and smoke e2e pass; the browser checks ran in a temporary copy, since removed, and `git status` is clean.
