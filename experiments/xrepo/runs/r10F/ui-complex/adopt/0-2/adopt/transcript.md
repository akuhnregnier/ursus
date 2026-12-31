# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status && git branch -a && git log --oneline | head -5; ls docs docs/spec ci .github/workflows 2>&1; ls -a /work/ursus /work/ursus/template; find /work/ursus/template -type f; ls -a . excalidraw-app excalidraw-app/*/ 
````
<details><summary>result, 2740 chars</summary>

````
On branch main
nothing to commit, working tree clean
* main
efabb3b Start
ls: cannot access 'docs': No such file or directory
ls: cannot access 'docs/spec': No such file or directory
ls: cannot access 'ci': No such file or directory
.github/workflows:
autorelease-excalidraw.yml
build-docker.yml
cancel.yml
lint.yml
locales-coverage.yml
publish-docker.yml
semantic-pr-title.yml
sentry-production.yml
size-limit.yml
stats.yml
test-coverage-pr.yml
test.yml
/work/ursus:
.
..
template

/work/ursus/template:
.
..
ci
docs
skills
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
.:
.
..
.claude
.codesandbox
.dockerignore
.editorconfig
.env.development
.env.production
.env.test
.eslintignore
.eslintrc.json
.git
.gitattributes
.github
.gitignore
.husky
.lintstagedrc.js
.prettierignore
.watchmanconfig
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
Dockerfile
LICENSE
README.md
crowdin.yml
dev-docs
docker-compose.yml
examples
excalidraw-app
firebase-project
package.json
packages
pnpm-lock.yaml
pnpm-workspace.yaml
public
scripts
setupTests.ts
tsconfig.json
vercel.json
vitest.config.mts

excalidraw-app:
.
..
App.tsx
CustomStats.tsx
ExcalidrawPlusIframeExport.tsx
app-jotai.ts
app-language
app_constants.ts
app_routes.ts
bug-issue-template.js
collab
components
data
debugCollaborators.ts
global.d.ts
index.html
index.scss
index.tsx
package.json
sentry.ts
share
tests
useHandleAppTheme.ts
vite-env.d.ts
vite.config.mts

excalidraw-app/app-language/:
.
..
LanguageList.tsx
language-detector.ts
language-state.ts

excalidraw-app/collab/:
.
..
Collab.tsx
CollabError.scss
CollabError.tsx
Portal.tsx
joinAnswers.ts
reconnectPacing.ts

excalidraw-app/components/:
.
..
AI.tsx
AppFooter.tsx
AppMainMenu.tsx
AppSidebar.scss
AppSidebar.tsx
AppWelcomeScreen.tsx
DebugCanvas.tsx
EncryptedIcon.tsx
ExcalidrawPlusPromoBanner.tsx
ExportToExcalidrawPlus.tsx
TopErrorBoundary.tsx

excalidraw-app/data/:
.
..
FileManager.ts
LocalData.ts
Locker.ts
TTDStorage.ts
cacheMermaidChunks.ts
fileStatusStore.ts
firebase.ts
firebaseSDK.ts
googleFonts.tsx
index.ts
localStorage.ts
syncable.ts
tabSync.ts

excalidraw-app/share/:
.
..
QRCode.tsx
ShareDialog.scss
ShareDialog.tsx
qrcode.chunk.ts

excalidraw-app/tests/:
.
..
LanguageList.test.tsx
MobileMenu.test.tsx
__snapshot
... [240 more characters]
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/check-spec.sh ci/github-workflow.yml ci/spec.markdownlint.json; cd /work/excalidraw; cat AGENTS.md; ls .claude .claude/*; cat .gitignore .eslintignore .prettierignore; cat .husky/* .lintstagedrc.js .github/workflows/lint.yml
````
<details><summary>result, 14493 chars</summary>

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
... [11993 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app; wc -l collab/* share/* data/* App.tsx app_constants.ts app_routes.ts index.tsx components/*.tsx tests/*.ts*; cat app_constants.ts
````
<details><summary>result, 3931 chars</summary>

````
  1462 collab/Collab.tsx
    35 collab/CollabError.scss
    55 collab/CollabError.tsx
   666 collab/Portal.tsx
   138 collab/joinAnswers.ts
    81 collab/reconnectPacing.ts
    56 share/QRCode.tsx
   191 share/ShareDialog.scss
   281 share/ShareDialog.tsx
     5 share/qrcode.chunk.ts
   296 data/FileManager.ts
   284 data/LocalData.ts
    18 data/Locker.ts
    51 data/TTDStorage.ts
    42 data/cacheMermaidChunks.ts
    48 data/fileStatusStore.ts
   322 data/firebase.ts
    15 data/firebaseSDK.ts
    28 data/googleFonts.tsx
   321 data/index.ts
   100 data/localStorage.ts
    30 data/syncable.ts
    39 data/tabSync.ts
  1346 App.tsx
    72 app_constants.ts
    11 app_routes.ts
    20 index.tsx
   186 components/AI.tsx
    26 components/AppFooter.tsx
    89 components/AppMainMenu.tsx
   131 components/AppSidebar.tsx
    82 components/AppWelcomeScreen.tsx
   566 components/DebugCanvas.tsx
    21 components/EncryptedIcon.tsx
    36 components/ExcalidrawPlusPromoBanner.tsx
   131 components/ExportToExcalidrawPlus.tsx
   146 components/TopErrorBoundary.tsx
    59 tests/LanguageList.test.tsx
    39 tests/MobileMenu.test.tsx
    20 tests/appRoutes.test.ts
   260 tests/collab.test.tsx
   412 tests/collabJoin.test.tsx
   256 tests/collabLeave.test.tsx
  1714 tests/collabMessageFormat.test.tsx
   287 tests/collabPointers.test.tsx
   232 tests/collabReconnect.test.tsx
   172 tests/collabUnmount.test.tsx
    22 tests/firebase.test.ts
   304 tests/joinAnswers.test.ts
   204 tests/reconnectPacing.test.ts
 11408 total
// time constants (ms)
export const SAVE_TO_LOCAL_STORAGE_TIMEOUT = 300;
export const INITIAL_SCENE_UPDATE_TIMEOUT = 5000;
export const FILE_UPLOAD_TIMEOUT = 300;
export const LOAD_IMAGES_TIMEOUT = 500;
export const SYNC_FULL_SCENE_INTERVAL_MS = 20000;
export const SYNC_BROWSER_TABS_TIMEOUT = 50;
export const DELETED_ELEMENT_TIMEOUT = 24 * 60 * 60 * 1000; // 1 day

// should be aligned with MAX_ALLOWED_FILE_BYTES
export const FILE_UPLOAD_MAX_BYTES = 4 * 1024 * 1024; // 4 MiB
// 1 year (https://stackoverflow.com/a/25201898/927631)
export const FILE_CACHE_MAX_AGE_SEC = 31536000;

export const WS_EVENTS = {
  JOIN_ROOM: "join-room",
  SERVER_VOLATILE: "server-volatile-broadcast",
  SERVER: "server-broadcast",
  CLIENT: "client-broadcast",
  // the same four in the second message format (`collabMessageFormat.ts` in
  // the editor), on a server that relays it
  JOIN_ROOM_V2: "join-room-v2",
  SERVER_VOLATILE_V2: "server-volatile-broadcast-v2",
  SERVER_V2: "serv
... [1431 more characters]
````
</details>

**5. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Collab.tsx
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/0986d419-789a-4c0b-b201-ec2a16b10f74/tool-results/bdm72zmkf.txt

Preview (start and end):
import {
  CaptureUpdateAction,
  PointerBatcher,
  decodeMessages,
  getSceneVersion,
  mergeByIndex,
  resolveElementPatches,
  restoreElements,
  zoomToFitBounds,
  reconcileElements,
  throttleCollabUpdate,
  UnknownFrameFormatError,
} from "@excalidraw/excalidraw";
import { ErrorDialog } from "@excalidraw/excalidraw/components/ErrorDialog";
import { APP_NAME, cloneJSON, EVENT, toBrandedType } from "@excalidraw/common";
import {
  IDLE_THRESHOLD,
  ACTIVE_THRESHOLD,
  UserIdleState,
[… 43.2KB omitted …]
    if (socketId && this.collaborators.has(socketId)) {
      this.updateCollaborator(socketId, { username });
    }
  };

  getUsername = () => this.state.username;

  setActiveRoomLink = (activeRoomLink: string | null) => {
    this.setState({ activeRoomLink });
    appJotaiStore.set(activeRoomLinkAtom, activeRoomLink);
  };

  getActiveRoomLink = () => this.state.activeRoomLink;

  setErrorIndicator = (errorMessage: string | null) => {
    appJotaiStore.set(collabErrorIndicatorAtom, {
      message: errorMessage,
      nonce: Date.now(),
    });
  };

  resetErrorIndicator = (resetDialogNotifiedErrors = false) => {
    appJotaiStore.set(collabErrorIndicatorAtom, { message: null, nonce: 0 });
    if (resetDialogNotifiedErrors) {
      this.setState({
        dialogNotifiedErrors: {},
      });
    }
  };

  setErrorDialog = (errorMessage: string | null) => {
    this.setState({
      errorMessage,
    });
  };

  render() {
    const { errorMessage } = this.state;

    return (
      <>
        {errorMessage != null && (
          <ErrorDialog onClose={() => this.setErrorDialog(null)}>
            {errorMessage}
          </ErrorDialog>
        )}
      </>
    );
  }
}

declare global {
  interface Window {
    collab: InstanceType<typeof Collab>;
  }
}

if (isTestEnv() || isDevEnv()) {
  window.collab = window.collab || ({} as Window["collab"]);
}

export default Collab;

export type TCollabClass = Collab;
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Portal.tsx collab/joinAnswers.ts collab/reconnectPacing.ts collab/CollabError.tsx
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-excalidraw/0986d419-789a-4c0b-b201-ec2a16b10f74/tool-results/bkm70vgid.txt

Preview (first 2KB):
import {
  CaptureUpdateAction,
  COLLAB_PROTOCOL,
  ElementRequests,
  LegacyPeers,
  MessageOutbox,
  SentElements,
  ToldSelection,
  encodeMessages,
} from "@excalidraw/excalidraw";
import { trackEvent } from "@excalidraw/excalidraw/analytics";
import { encryptData } from "@excalidraw/excalidraw/data/encryption";
import { newElementWith } from "@excalidraw/element";
import throttle from "lodash.throttle";

import type { UserIdleState } from "@excalidraw/common";
import type {
  ExcalidrawElement,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";
import type {
  OnUserFollowedPayload,
  SocketId,
} from "@excalidraw/excalidraw/types";

import { WS_EVENTS, FILE_UPLOAD_TIMEOUT, WS_SUBTYPES } from "../app_constants";

import { isSyncableElement } from "../data/syncable";

import { JoinAnswers } from "./joinAnswers";
import { paceReconnects } from "./reconnectPacing";

import type { SocketUpdateData, SocketUpdateDataSource } from "../data";
import type { TCollabClass } from "./Collab";
import type { Socket } from "socket.io-client";
import type { SyncableExcalidrawElement } from "../data/syncable";

class Portal {
  collab: TCollabClass;
  socket: Socket | null = null;
  socketInitialized: boolean = false; // we don't want the socket to emit any updates until it is fully initialized
  roomId: string | null = null;
  roomKey: string | null = null;
  broadcastedElementVersions: Map<string, number> = new Map();
  /**
   * The newest message format the server relays that this client knows: the
   * second one (`collabMessageFormat.ts` in the editor) once the server said
   * so. A server that says nothing relays the first one only.
   */
  protocol: 1 | typeof COLLAB_PROTOCOL = 1;
  /** the members of the room that need every message in the first format */
  private legacyPeers = new LegacyPeers();
  /** what the room has of the elements sent to it in the second format */
  private sentElements = new SentElements();
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "limit": 500
}
````
<details><summary>result, 18022 chars</summary>

````
1	import {
2	  CaptureUpdateAction,
3	  PointerBatcher,
4	  decodeMessages,
5	  getSceneVersion,
6	  mergeByIndex,
7	  resolveElementPatches,
8	  restoreElements,
9	  zoomToFitBounds,
10	  reconcileElements,
11	  throttleCollabUpdate,
12	  UnknownFrameFormatError,
13	} from "@excalidraw/excalidraw";
14	import { ErrorDialog } from "@excalidraw/excalidraw/components/ErrorDialog";
15	import { APP_NAME, cloneJSON, EVENT, toBrandedType } from "@excalidraw/common";
16	import {
17	  IDLE_THRESHOLD,
18	  ACTIVE_THRESHOLD,
19	  UserIdleState,
20	  assertNever,
21	  debounce,
22	  isDevEnv,
23	  isShallowEqual,
24	  isTestEnv,
25	  preventUnload,
26	  resolvablePromise,
27	  throttleRAF,
28	} from "@excalidraw/common";
29	import {
30	  decryptData,
31	  IV_LENGTH_BYTES,
32	} from "@excalidraw/excalidraw/data/encryption";
33	import { shouldDiscardRemoteElement } from "@excalidraw/excalidraw/data/reconcile";
34	import { getVisibleSceneBounds } from "@excalidraw/element";
35	import { newElementWith } from "@excalidraw/element";
36	import { isImageElement, isInitializedImageElement } from "@excalidraw/element";
37	import { AbortError } from "@excalidraw/excalidraw/errors";
38	import { t } from "@excalidraw/excalidraw/i18n";
39	import { withBatchedUpdates } from "@excalidraw/excalidraw/reactUtils";
40	
41	import throttle from "lodash.throttle";
42	import { PureComponent } from "react";
43	
44	import { bumpElementVersions } from "@excalidraw/excalidraw/data/restore";
45	
46	import type {
47	  ReconciledExcalidrawElement,
48	  RemoteExcalidrawElement,
49	} from "@excalidraw/excalidraw/data/reconcile";
50	import type { ImportedDataState } from "@excalidraw/excalidraw/data/types";
51	import type {
52	  ExcalidrawElement,
53	  FileId,
54	  InitializedExcalidrawImageElement,
55	  OrderedExcalidrawElement,
56	} from "@excalidraw/element/types";
57	import type {
58	  BinaryFileData,
59	  ExcalidrawImperativeAPI,
60	  SocketId,
61	  Collaborator,
62	  Gesture,
63	  UserToFollow,
64	} from "@excalidraw/excalidraw/types";
65	import type { Mutable, ValueOf } from "@excalidraw/common/utility-types";
66	
67	import { appJotaiStore, atom } from "../app-jotai";
68	import {
69	  FILE_UPLOAD_MAX_BYTES,
70	  FIREBASE_STORAGE_PREFIXES,
71	  INITIAL_SCENE_UPDATE_TIMEOUT,
72	  LOAD_IMAGES_TIMEOUT,
73	  WS_SUBTYPES,
74	  SYNC_FULL_SCENE_INTERVAL_MS,
75	  WS_EVENTS,
76	} from "../app_constants";
77	import { generateCollaborationLinkData, getCollaborationLink } from "../data";
78	import {
79	  en
... [15522 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "offset": 500,
 "limit": 500
}
````
<details><summary>result, 18029 chars</summary>

````
500	      .map((element) => (element as InitializedExcalidrawImageElement).fileId);
501	
502	    return await this.fileManager.getFiles(unfetchedImages);
503	  };
504	
505	  private decryptPayload = async (
506	    iv: Uint8Array<ArrayBuffer>,
507	    encryptedData: ArrayBuffer,
508	    decryptionKey: string,
509	  ): Promise<ValueOf<SocketUpdateDataSource>> => {
510	    try {
511	      const decrypted = await decryptData(iv, encryptedData, decryptionKey);
512	
513	      const decodedData = new TextDecoder("utf-8").decode(
514	        new Uint8Array(decrypted),
515	      );
516	      return JSON.parse(decodedData);
517	    } catch (error) {
518	      window.alert(t("alerts.decryptFailed"));
519	      console.error(error);
520	      return {
521	        type: WS_SUBTYPES.INVALID_RESPONSE,
522	      };
523	    }
524	  };
525	
526	  /** The messages of a frame in the second format. */
527	  private decryptFrame = async (
528	    message: ArrayBuffer,
529	    decryptionKey: string,
530	  ): Promise<ValueOf<SocketUpdateDataSource>[]> => {
531	    try {
532	      const bytes = new Uint8Array(message);
533	      const decrypted = await decryptData(
534	        bytes.subarray(0, IV_LENGTH_BYTES),
535	        bytes.subarray(IV_LENGTH_BYTES),
536	        decryptionKey,
537	      );
538	      return decodeMessages(
539	        new Uint8Array(decrypted),
540	      ) as ValueOf<SocketUpdateDataSource>[];
541	    } catch (error) {
542	      if (error instanceof UnknownFrameFormatError) {
543	        // A collaborator on a newer version. Not an alert: every frame they
544	        // send would raise one.
545	        this.askToReloadForNewerVersion();
546	        return [];
547	      }
548	      window.alert(t("alerts.decryptFailed"));
549	      console.error(error);
550	      return [];
551	    }
552	  };
553	
554	  /** asked already: once until the page is reloaded is enough */
555	  private askedToReload = false;
556	
557	  private askToReloadForNewerVersion = () => {
558	    if (this.askedToReload) {
559	      return;
560	    }
561	    this.askedToReload = true;
562	    this.excalidrawAPI.setToast({
563	      message: t("alerts.collabNewerVersion"),
564	      closable: true,
565	      duration: Infinity,
566	    });
567	  };
568	
569	  private decryptQueue: Promise<unknown> = Promise.resolve();
570	
571	  /**
572	   * Decrypts messages in the order they arrived. Decrypting takes a varying
573	   * amount of time, and pointer updates sent together (the path up to a
574
... [15529 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "offset": 1000
}
````
<details><summary>result, 16385 chars</summary>

````
1000	        console.error(error);
1001	      } finally {
1002	        this.portal.socketInitialized = true;
1003	      }
1004	    } else {
1005	      this.portal.socketInitialized = true;
1006	    }
1007	    return null;
1008	  };
1009	
1010	  /**
1011	   * Brings the scene up to date with what the room has saved. Storage is the
1012	   * source of truth for the scene: collaborators only relay changes as they
1013	   * make them, and may have missed some themselves.
1014	   */
1015	  private resyncFromStorage = async () => {
1016	    const { roomId, roomKey, socket } = this.portal;
1017	    if (!roomId || !roomKey || !socket) {
1018	      return;
1019	    }
1020	
1021	    try {
1022	      const elements = await loadFromFirebase(roomId, roomKey, socket);
1023	      // the room may have been left while loading
1024	      if (!elements || this.portal.socket !== socket) {
1025	        return;
1026	      }
1027	      this.handleRemoteSceneUpdate(
1028	        this._reconcileElements(
1029	          toBrandedType<readonly RemoteExcalidrawElement[]>(elements),
1030	        ),
1031	      );
1032	      // what changed here while disconnected isn't in storage yet
1033	      this.queueSaveToFirebase();
1034	    } catch (error: any) {
1035	      // not fatal: the next save, or the next full scene update from a
1036	      // collaborator, brings this client up to date
1037	      console.error(error);
1038	    }
1039	  };
1040	
1041	  /**
1042	   * The elements patches make of the ones here. A patch that can't be
1043	   * applied, because the element isn't here in the revision it was made
1044	   * from, is left out, and `sender` asked for the element.
1045	   */
1046	  private applyPatches = (
1047	    patches: readonly unknown[],
1048	    sender: SocketId | undefined,
1049	  ) => {
1050	    const { elements, missing } = resolveElementPatches(
1051	      patches,
1052	      this.excalidrawAPI.getSceneElementsMapIncludingDeleted(),
1053	      this.excalidrawAPI.getAppState(),
1054	    );
1055	
1056	    if (missing.length && sender) {
1057	      this.portal.requestElements(missing, sender);
1058	    }
1059	    return elements;
1060	  };
1061	
1062	  private _reconcileElements = (
1063	    remoteElements: readonly RemoteExcalidrawElement[],
1064	    {
1065	      fromRoom = false,
1066	    }: {
1067	      /** sent by a member of the room, who sent it to everyone in it */
1068	      fromRoom?: boolean;
1069	    } = {},
1070	  ): ReconciledExcalidrawElement[] => {
1071	   
... [13885 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Portal.tsx"
}
````
<details><summary>result, 24627 chars</summary>

````
1	import {
2	  CaptureUpdateAction,
3	  COLLAB_PROTOCOL,
4	  ElementRequests,
5	  LegacyPeers,
6	  MessageOutbox,
7	  SentElements,
8	  ToldSelection,
9	  encodeMessages,
10	} from "@excalidraw/excalidraw";
11	import { trackEvent } from "@excalidraw/excalidraw/analytics";
12	import { encryptData } from "@excalidraw/excalidraw/data/encryption";
13	import { newElementWith } from "@excalidraw/element";
14	import throttle from "lodash.throttle";
15	
16	import type { UserIdleState } from "@excalidraw/common";
17	import type {
18	  ExcalidrawElement,
19	  OrderedExcalidrawElement,
20	} from "@excalidraw/element/types";
21	import type {
22	  OnUserFollowedPayload,
23	  SocketId,
24	} from "@excalidraw/excalidraw/types";
25	
26	import { WS_EVENTS, FILE_UPLOAD_TIMEOUT, WS_SUBTYPES } from "../app_constants";
27	
28	import { isSyncableElement } from "../data/syncable";
29	
30	import { JoinAnswers } from "./joinAnswers";
31	import { paceReconnects } from "./reconnectPacing";
32	
33	import type { SocketUpdateData, SocketUpdateDataSource } from "../data";
34	import type { TCollabClass } from "./Collab";
35	import type { Socket } from "socket.io-client";
36	import type { SyncableExcalidrawElement } from "../data/syncable";
37	
38	class Portal {
39	  collab: TCollabClass;
40	  socket: Socket | null = null;
41	  socketInitialized: boolean = false; // we don't want the socket to emit any updates until it is fully initialized
42	  roomId: string | null = null;
43	  roomKey: string | null = null;
44	  broadcastedElementVersions: Map<string, number> = new Map();
45	  /**
46	   * The newest message format the server relays that this client knows: the
47	   * second one (`collabMessageFormat.ts` in the editor) once the server said
48	   * so. A server that says nothing relays the first one only.
49	   */
50	  protocol: 1 | typeof COLLAB_PROTOCOL = 1;
51	  /** the members of the room that need every message in the first format */
52	  private legacyPeers = new LegacyPeers();
53	  /** what the room has of the elements sent to it in the second format */
54	  private sentElements = new SentElements();
55	  /** the selection the room was last sent in the second format */
56	  private toldSelection = new ToldSelection();
57	  /** the elements asked for a moment ago */
58	  private elementRequests = new ElementRequests();
59	  /** messages in the second format that leave together, as one frame */
60	  private outbox = new MessageOutbox<SocketUpdateData>((messages, volatile) => {
61	   
... [22127 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/joinAnswers.ts collab/reconnectPacing.ts collab/CollabError.tsx
````
<details><summary>result, 9036 chars</summary>

````
/**
 * How much longer each next member waits before it sends the scene to a user
 * that joined: long enough to hear that a member before it did.
 */
export const JOIN_ANSWER_STEP = 500;

/**
 * The longest a member waits. The user that joined loads the scene from
 * storage when nobody sent it within `INITIAL_SCENE_UPDATE_TIMEOUT`.
 */
export const JOIN_ANSWER_MAX_WAIT = 2500;

/**
 * How long it's remembered that a user needs no scene, and that a user who
 * was never listed joined. A user that has the scene tells the room just
 * before the room hears that it joined, and a list made before a join can
 * come a moment after the news of it.
 */
const TOLD_FOR = 60_000;

/**
 * Whose turn it is to send the scene to a user that joins a room.
 *
 * A new user takes the first scene it's sent, and every member has the same
 * one. Sent by all of them, each join is answered once per member, and a room
 * that comes back together answers as often as the square of its size. A
 * server doesn't pick a member, so the members take turns, and each works out
 * its own the same way:
 *
 * - The member that is in the room the longest sends the scene at once, and
 *   tells the room it did.
 * - Every next one waits `JOIN_ANSWER_STEP` longer, and sends it only when
 *   nobody told the room meanwhile: the members before it left, have no scene
 *   yet, or run a version that doesn't tell.
 *
 * A user that has the scene already, as one whose connection came back, tells
 * the room itself, and nobody sends it.
 *
 * The members don't have to agree: where two take the same turn, the new
 * user is sent the scene twice, and takes the first.
 */
export class JoinAnswers {
  /** the members the server last listed, once it did since this one joined */
  private members: readonly string[] | null = null;
  /** who joined after this member, when, and whether the server listed them since */
  private joinedLater = new Map<string, { at: number; wasListed: boolean }>();
  /** the timers of this member's turn, by the user that waits for the scene */
  private turns = new Map<string, number>();
  /** when the room was told that a user has the scene, or is sent it */
  private told = new Map<string, number>();

  /** The server listed the members of the room. */
  listed(members: readonly string[]) {
    this.members = members;
    const now = Date.now();
    for (const [member, joined] of this.joinedLater) {
      if (members.includes(member)) {
        joined.wasListed = true;
     
... [6536 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat App.tsx
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-excalidraw/0986d419-789a-4c0b-b201-ec2a16b10f74/tool-results/bh4030xs8.txt

Preview (start and end):
import {
  Excalidraw,
  LiveCollaborationTrigger,
  Region,
  TTDDialogTrigger,
  CaptureUpdateAction,
  reconcileElements,
  useEditorInterface,
  ExcalidrawAPIProvider,
  useExcalidrawAPI,
} from "@excalidraw/excalidraw";
import { trackEvent } from "@excalidraw/excalidraw/analytics";
import { getDefaultAppState } from "@excalidraw/excalidraw/appState";
import { CommandPalette } from "@excalidraw/excalidraw/components/CommandPalette/CommandPalette";
[… 39.4KB omitted …]
                    excalidrawAPI.getFiles(),
                    excalidrawAPI.getName(),
                  );
                }
              },
            },
            {
              label: t("labels.installPWA"),
              category: DEFAULT_CATEGORIES.app,
              predicate: () => !!pwaEvent,
              perform: () => {
                if (pwaEvent) {
                  pwaEvent.prompt();
                  pwaEvent.userChoice.then(() => {
                    // event cannot be reused, but we'll hopefully
                    // grab new one as the event should be fired again
                    pwaEvent = null;
                  });
                }
              },
            },
          ]}
        />
        {isVisualDebuggerEnabled() && excalidrawAPI && (
          <DebugCanvas
            appState={excalidrawAPI.getAppState()}
            scale={window.devicePixelRatio}
            ref={debugCanvasRef}
          />
        )}
      </Excalidraw>
    </div>
  );
};

const ExcalidrawApp = () => {
  const isCloudExportWindow =
    window.location.pathname === APP_ROUTES.excalidrawPlusExport;
  if (isCloudExportWindow) {
    return <ExcalidrawPlusIframeExport />;
  }

  return (
    <TopErrorBoundary>
      <Provider store={appJotaiStore}>
        <ExcalidrawAPIProvider>
          <ExcalidrawWrapper />
        </ExcalidrawAPIProvider>
      </Provider>
    </TopErrorBoundary>
  );
};

export default ExcalidrawApp;
</persisted-output>
````
</details>

**13. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/index.ts data/firebase.ts data/syncable.ts
````
<details><summary>result, 19644 chars</summary>

````
import {
  compressData,
  decompressData,
} from "@excalidraw/excalidraw/data/encode";
import {
  decryptData,
  generateEncryptionKey,
  IV_LENGTH_BYTES,
} from "@excalidraw/excalidraw/data/encryption";
import { serializeAsJSON } from "@excalidraw/excalidraw/data/json";
import { isInitializedImageElement } from "@excalidraw/element";
import { t } from "@excalidraw/excalidraw/i18n";
import { bytesToHexString } from "@excalidraw/common";

import type { UserIdleState } from "@excalidraw/common";
import type { ElementPatch } from "@excalidraw/excalidraw";
import type { ImportedDataState } from "@excalidraw/excalidraw/data/types";
import type { SceneBounds } from "@excalidraw/element";
import type {
  ExcalidrawElement,
  FileId,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";
import type {
  AppState,
  BinaryFileData,
  BinaryFiles,
  SocketId,
} from "@excalidraw/excalidraw/types";

import { FILE_UPLOAD_MAX_BYTES, ROOM_ID_BYTES } from "../app_constants";

import { encodeFilesForUpload } from "./FileManager";
import { saveFilesToFirebase } from "./firebase";

import type { WS_SUBTYPES } from "../app_constants";

const BACKEND_V2_GET = import.meta.env.VITE_APP_BACKEND_V2_GET_URL;
const BACKEND_V2_POST = import.meta.env.VITE_APP_BACKEND_V2_POST_URL;

const generateRoomId = async () => {
  const buffer = new Uint8Array(ROOM_ID_BYTES);
  window.crypto.getRandomValues(buffer);
  return bytesToHexString(buffer);
};

export type EncryptedData = {
  data: ArrayBuffer;
  iv: Uint8Array;
};

export type SocketUpdateDataSource = {
  INVALID_RESPONSE: {
    type: WS_SUBTYPES.INVALID_RESPONSE;
  };
  SCENE_INIT: {
    type: WS_SUBTYPES.INIT;
    payload: {
      elements: readonly OrderedExcalidrawElement[];
    };
  };
  SCENE_UPDATE: {
    type: WS_SUBTYPES.UPDATE;
    payload: {
      elements: readonly OrderedExcalidrawElement[];
      /** Second message format only. */
      patches?: readonly ElementPatch[];
      /** Sender of the transform and the peer to ask for missing patch bases. */
      socketId?: SocketId;
    };
  };
  MOUSE_LOCATION: {
    type: WS_SUBTYPES.MOUSE_LOCATION;
    payload: {
      socketId: SocketId;
      pointer: {
        x: number;
        y: number;
        tool: "pointer" | "laser";
        /** see `CollaboratorPointer["selectionBoxOrigin"]` */
        selectionBoxOrigin?: { x: number; y: number };
        /** see `CollaboratorPointer["lassoOrigin"]` */
        lassoOrigin?: { x: number; y: number };
      };
      but
... [17144 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat share/ShareDialog.tsx share/QRCode.tsx data/FileManager.ts
````
<details><summary>result, 16660 chars</summary>

````
import { trackEvent } from "@excalidraw/excalidraw/analytics";
import { copyTextToSystemClipboard } from "@excalidraw/excalidraw/clipboard";
import { Dialog } from "@excalidraw/excalidraw/components/Dialog";
import { FilledButton } from "@excalidraw/excalidraw/components/FilledButton";
import { TextField } from "@excalidraw/excalidraw/components/TextField";
import {
  copyIcon,
  LinkIcon,
  playerPlayIcon,
  playerStopFilledIcon,
  share,
  shareIOS,
  shareWindows,
} from "@excalidraw/excalidraw/components/icons";
import { useUIAppState } from "@excalidraw/excalidraw/context/ui-appState";
import { useCopyStatus } from "@excalidraw/excalidraw/hooks/useCopiedIndicator";
import { useI18n } from "@excalidraw/excalidraw/i18n";
import { KEYS, getFrame } from "@excalidraw/common";
import { useEffect, useRef } from "react";

import { atom, useAtom, useAtomValue } from "../app-jotai";
import { activeRoomLinkAtom } from "../collab/Collab";

import "./ShareDialog.scss";
import { QRCode } from "./QRCode";

import type { CollabAPI } from "../collab/Collab";

type OnExportToBackend = () => void;
type ShareDialogType = "share" | "collaborationOnly";

export const shareDialogStateAtom = atom<
  { isOpen: false } | { isOpen: true; type: ShareDialogType }
>({ isOpen: false });

const getShareIcon = () => {
  const navigator = window.navigator as any;
  const isAppleBrowser = /Apple/.test(navigator.vendor);
  const isWindowsBrowser = navigator.appVersion.indexOf("Win") !== -1;

  if (isAppleBrowser) {
    return shareIOS;
  } else if (isWindowsBrowser) {
    return shareWindows;
  }

  return share;
};

export type ShareDialogProps = {
  collabAPI: CollabAPI | null;
  handleClose: () => void;
  onExportToBackend: OnExportToBackend;
  type: ShareDialogType;
};

const ActiveRoomDialog = ({
  collabAPI,
  activeRoomLink,
  handleClose,
}: {
  collabAPI: CollabAPI;
  activeRoomLink: string;
  handleClose: () => void;
}) => {
  const { t } = useI18n();
  const ref = useRef<HTMLInputElement>(null);
  const isShareSupported = "share" in navigator;
  const { onCopy, copyStatus } = useCopyStatus();

  const copyRoomLink = async () => {
    try {
      await copyTextToSystemClipboard(activeRoomLink);
    } catch (e) {
      collabAPI.setCollabError(t("errors.copyToSystemClipboardFailed"));
    }
    ref.current?.select();
  };

  const shareRoomLink = async () => {
    try {
      await navigator.share({
        title: t("roomDialog.shareTitle"),
        text: t("roomDialog.shareTit
... [14160 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/; cat excalidraw-app/data/LocalData.ts excalidraw-app/data/tabSync.ts excalidraw-app/data/localStorage.ts; cat firebase-project/*.rules firebase-project/*.json; cat .env.development .env.production; cat excalidraw-app/app_routes.ts
````
<details><summary>result, 17117 chars</summary>

````
/**
 * This file deals with saving data state (appState, elements, images, ...)
 * locally to the browser.
 *
 * Notes:
 *
 * - DataState refers to full state of the app: appState, elements, images,
 *   though some state is saved separately (collab username, library) for one
 *   reason or another. We also save different data to different storage
 *   (localStorage, indexedDB).
 */

import { clearAppStateForLocalStorage } from "@excalidraw/excalidraw/appState";
import {
  CANVAS_SEARCH_TAB,
  DEFAULT_SIDEBAR,
  debounce,
} from "@excalidraw/common";
import {
  createStore,
  entries,
  del,
  getMany,
  set,
  setMany,
  get,
} from "idb-keyval";

import { getNonDeletedElements } from "@excalidraw/element";

import type { LibraryPersistedData } from "@excalidraw/excalidraw/data/library";
import type { ImportedDataState } from "@excalidraw/excalidraw/data/types";
import type { ExcalidrawElement, FileId } from "@excalidraw/element/types";
import type {
  AppState,
  BinaryFileData,
  BinaryFiles,
} from "@excalidraw/excalidraw/types";
import type { MaybePromise } from "@excalidraw/common/utility-types";

import { appJotaiStore, atom } from "../app-jotai";
import { SAVE_TO_LOCAL_STORAGE_TIMEOUT, STORAGE_KEYS } from "../app_constants";

import { FileManager } from "./FileManager";
import { FileStatusStore } from "./fileStatusStore";
import { Locker } from "./Locker";
import { updateBrowserStateVersion } from "./tabSync";

const filesStore = createStore("files-db", "files-store");

export const localStorageQuotaExceededAtom = atom(false);

class LocalFileManager extends FileManager {
  clearObsoleteFiles = async (opts: { currentFileIds: FileId[] }) => {
    await entries(filesStore).then((entries) => {
      for (const [id, imageData] of entries as [FileId, BinaryFileData][]) {
        // if image is unused (not on canvas) & is older than 1 day, delete it
        // from storage. We check `lastRetrieved` we care about the last time
        // the image was used (loaded on canvas), not when it was initially
        // created.
        if (
          (!imageData.lastRetrieved ||
            Date.now() - imageData.lastRetrieved > 24 * 3600 * 1000) &&
          !opts.currentFileIds.includes(id as FileId)
        ) {
          del(id, filesStore);
        }
      }
    });
  };
}

const saveDataStateToLocalStorage = (
  elements: readonly ExcalidrawElement[],
  appState: AppState,
) => {
  const localStorageQuotaExceeded = appJotaiStore.get(
    localStorageQuotaEx
... [14617 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "limit": 500
}
````
<details><summary>result, 17446 chars</summary>

````
1	import {
2	  Excalidraw,
3	  LiveCollaborationTrigger,
4	  Region,
5	  TTDDialogTrigger,
6	  CaptureUpdateAction,
7	  reconcileElements,
8	  useEditorInterface,
9	  ExcalidrawAPIProvider,
10	  useExcalidrawAPI,
11	} from "@excalidraw/excalidraw";
12	import { trackEvent } from "@excalidraw/excalidraw/analytics";
13	import { getDefaultAppState } from "@excalidraw/excalidraw/appState";
14	import { CommandPalette } from "@excalidraw/excalidraw/components/CommandPalette/CommandPalette";
15	import { DEFAULT_CATEGORIES } from "@excalidraw/excalidraw/components/CommandPalette/categories";
16	import { ErrorDialog } from "@excalidraw/excalidraw/components/ErrorDialog";
17	import { OverwriteConfirmDialog } from "@excalidraw/excalidraw/components/OverwriteConfirm/OverwriteConfirm";
18	import { openConfirmModal } from "@excalidraw/excalidraw/components/OverwriteConfirm/OverwriteConfirmState";
19	import { ShareableLinkDialog } from "@excalidraw/excalidraw/components/ShareableLinkDialog";
20	import Trans from "@excalidraw/excalidraw/components/Trans";
21	import {
22	  APP_NAME,
23	  EVENT,
24	  VERSION_TIMEOUT,
25	  debounce,
26	  getVersion,
27	  getFrame,
28	  isTestEnv,
29	  preventUnload,
30	  resolvablePromise,
31	  isRunningInIframe,
32	  isDevEnv,
33	} from "@excalidraw/common";
34	import polyfill from "@excalidraw/excalidraw/polyfill";
35	import { useCallback, useEffect, useMemo, useRef, useState } from "react";
36	import { loadFromBlob } from "@excalidraw/excalidraw/data/blob";
37	import { t } from "@excalidraw/excalidraw/i18n";
38	
39	import {
40	  GithubIcon,
41	  XBrandIcon,
42	  DiscordIcon,
43	  ExcalLogo,
44	  usersIcon,
45	  exportToPlus,
46	  share,
47	  youtubeIcon,
48	} from "@excalidraw/excalidraw/components/icons";
49	import { isElementLink } from "@excalidraw/element";
50	import {
51	  bumpElementVersions,
52	  restoreAppState,
53	  restoreElements,
54	} from "@excalidraw/excalidraw/data/restore";
55	import { newElementWith } from "@excalidraw/element";
56	import { isInitializedImageElement } from "@excalidraw/element";
57	import clsx from "clsx";
58	import {
59	  parseLibraryTokensFromUrl,
60	  useHandleLibrary,
61	} from "@excalidraw/excalidraw/data/library";
62	
63	import type { RemoteExcalidrawElement } from "@excalidraw/excalidraw/data/reconcile";
64	import type { RestoredDataState } from "@excalidraw/excalidraw/data/restore";
65	import type {
66	  FileId,
67	  NonDeletedExcalidrawElement,
68	  OrderedExcalidrawElement,
69	} from "@excalidraw
... [14946 more characters]
````
</details>

**17. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "offset": 500,
 "limit": 500
}
````
<details><summary>result, 17651 chars</summary>

````
500	        }
501	      } else {
502	        const fileIds =
503	          data.scene.elements?.reduce((acc, element) => {
504	            if (isInitializedImageElement(element)) {
505	              return acc.concat(element.fileId);
506	            }
507	            return acc;
508	          }, [] as FileId[]) || [];
509	
510	        if (data.isExternalScene) {
511	          if (fileIds.length) {
512	            // Direct Firebase call (not through FileManager), so track manually
513	            FileStatusStore.updateStatuses(
514	              fileIds.map((id) => [id, "loading"]),
515	            );
516	          }
517	          loadFilesFromFirebase(
518	            `${FIREBASE_STORAGE_PREFIXES.shareLinkFiles}/${data.id}`,
519	            data.key,
520	            fileIds,
521	          ).then(({ loadedFiles, erroredFiles }) => {
522	            excalidrawAPI.addFiles(loadedFiles);
523	            updateStaleImageStatuses({
524	              excalidrawAPI,
525	              erroredFiles,
526	              elements: excalidrawAPI.getSceneElementsIncludingDeleted(),
527	            });
528	            FileStatusStore.updateStatuses([
529	              ...loadedFiles.map((f) => [f.id, "loaded"] as [FileId, "loaded"]),
530	              ...[...erroredFiles.keys()].map(
531	                (id) => [id, "error"] as [FileId, "error"],
532	              ),
533	            ]);
534	          });
535	        } else if (isInitialLoad) {
536	          if (fileIds.length) {
537	            LocalData.fileStorage
538	              .getFiles(fileIds)
539	              .then(async ({ loadedFiles, erroredFiles }) => {
540	                if (loadedFiles.length) {
541	                  excalidrawAPI.addFiles(loadedFiles);
542	                }
543	                updateStaleImageStatuses({
544	                  excalidrawAPI,
545	                  erroredFiles,
546	                  elements: excalidrawAPI.getSceneElementsIncludingDeleted(),
547	                });
548	              });
549	          }
550	          // on fresh load, clear unused files from IDB (from previous
551	          // session)
552	          LocalData.fileStorage.clearObsoleteFiles({
553	            currentFileIds: fileIds,
554	          });
555	        }
556	      }
557	    },
558	    [collabAPI, excalidrawAPI],
559	  );
560	
561	  useEffect(() => {
562	    if (!excalidrawAPI || (!isCollabDisabled && !collabAPI)) {
563	      return;
564	    }
565	
566	    initializeScene({ collabAPI, excalidrawAPI 
... [15151 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw; grep -rnE "shareDialogStateAtom|exportToBackend|importFromBackend|LiveCollaborationTrigger|isCollaborat|startCollaboration|onExportToBackend|collabDisabled|isCollabEnabled" excalidraw-app --include=*.tsx --include=*.ts | grep -v tests | grep -vE "^excalidraw-app/(collab/Collab.tsx|share/ShareDialog.tsx)"; grep -nE '"(roomDialog|alerts|errors|exportDialog|shareDialog|labels)":' packages/excalidraw/locales/en.json; python3 -I -c 'import json;d=json.load(open("packages/excalidraw/locales/en.json"));print(d["roomDialog"],d["shareDialog"]);print({k:v for k,v in d["alerts"].items()});print({k:v for k,v in d["errors"].items() if "collab" in k or "fileTooBig" in k})'
````
<details><summary>result, 6773 chars</summary>

````
excalidraw-app/data/index.ts:147:export const isCollaborationLink = (link: string) => {
excalidraw-app/data/index.ts:216:export const importFromBackend = async (
excalidraw-app/data/index.ts:262:export const exportToBackend = async (
excalidraw-app/App.tsx:3:  LiveCollaborationTrigger,
excalidraw-app/App.tsx:98:  isCollaboratingAtom,
excalidraw-app/App.tsx:112:  exportToBackend,
excalidraw-app/App.tsx:114:  importFromBackend,
excalidraw-app/App.tsx:115:  isCollaborationLink,
excalidraw-app/App.tsx:133:import { ShareDialog, shareDialogStateAtom } from "./share/ShareDialog";
excalidraw-app/App.tsx:263:        const imported = await importFromBackend(
excalidraw-app/App.tsx:333:    const scene = await opts.collabAPI.startCollaboration(roomLinkData);
excalidraw-app/App.tsx:409:  const [, setShareDialogState] = useAtom(shareDialogStateAtom);
excalidraw-app/App.tsx:411:  const [isCollaborating] = useAtomWithInitialValue(isCollaboratingAtom, () => {
excalidraw-app/App.tsx:412:    return isCollaborationLink(window.location.href);
excalidraw-app/App.tsx:485:      if (collabAPI?.isCollaborating()) {
excalidraw-app/App.tsx:576:          collabAPI?.isCollaborating() &&
excalidraw-app/App.tsx:577:          !isCollaborationLink(window.location.href)
excalidraw-app/App.tsx:604:        ((collabAPI && !collabAPI.isCollaborating()) || isCollabDisabled)
excalidraw-app/App.tsx:728:    if (collabAPI?.isCollaborating()) {
excalidraw-app/App.tsx:779:  const onExportToBackend = async (
excalidraw-app/App.tsx:788:      const { url, errorMessage } = await exportToBackend(
excalidraw-app/App.tsx:834:    !isCollabDisabled && (!isOffline || isCollaborating);
excalidraw-app/App.tsx:961:        "is-collaborating": isCollaborating,
excalidraw-app/App.tsx:971:        isCollaborating={isCollaborating}
excalidraw-app/App.tsx:977:              onExportToBackend,
excalidraw-app/App.tsx:1027:            {!isCollaborating && (
excalidraw-app/App.tsx:1041:                <LiveCollaborationTrigger
excalidraw-app/App.tsx:1042:                  isCollaborating={isCollaborating}
excalidraw-app/App.tsx:1055:          isCollaborating={isCollaborating}
excalidraw-app/App.tsx:1056:          isCollabEnabled={isCollabAvailable}
excalidraw-app/App.tsx:1062:          isCollabEnabled={isCollabAvailable}
excalidraw-app/App.tsx:1088:        {isCollaborating && isOffline && (
excalidraw-app/App.tsx:1111:          onExportToBackend={async () => {
excalidraw-app/App.tsx:1114:                await onExportToBacken
... [4273 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/excalidraw-app/tests; grep -hE "^\s*(it|test|describe)(\.each.*)?\(" *.ts* -A0 | head -150; cd ../..; wc -l packages/excalidraw/data/reconcile.ts packages/excalidraw/data/collabMessageFormat.ts 2>/dev/null; cat packages/excalidraw/data/reconcile.ts; ls packages/excalidraw/data
````
<details><summary>result, 10120 chars</summary>

````
describe("Test LanguageList", () => {
  it("rerenders UI on language change", async () => {
--
describe("Test MobileMenu", () => {
--
  it("should set editor interface correctly", () => {
--
  it("should initialize with welcome screen and hide once user interacts", async () => {
--
describe("app routes", () => {
  it("should each have a rewrite to the app in vercel.json, and vice versa", () => {
--
describe("collaboration", () => {
  it("should emit two ephemeral increments even though updates get batched", async () => {
--
  it("should allow to undo / redo even on force-deleted elements", async () => {
--
describe("collaboration when someone joins", () => {
--
  it("sends the scene to them, not to the room", async () => {
--
  it("doesn't take what they got for what the room has", async () => {
--
  it("sends the scene to the room when the server doesn't say who joined", async () => {
--
describe("collaboration when someone joins a room of several members", () => {
--
  it("tells the room that it sends the scene, before it does", async () => {
--
  it("sends the scene at once when the others joined after it", async () => {
--
  it("waits for a member that was there before it, and sends the scene when that one doesn't", async () => {
--
  it("doesn't send the scene when a member before it says it did", async () => {
--
  it("doesn't send the scene to a user that said it has it", async () => {
--
  it("ignores an answer that names no user", async () => {
--
describe("collaboration when this client joins", () => {
--
  it("joins at once the first time, and tells the room nothing", async () => {
--
  it("tells the room it has the scene when its connection comes back, before it joins", async () => {
--
  it("is the newest member of the room once its connection came back", async () => {
--
describe("collaboration after leaving a room", () => {
--
  it("ignores a scene update it was still decrypting", async () => {
--
  it("ignores a pointer update it was still decrypting", async () => {
--
  it("sends nothing of it to the next room", async () => {
--
  it("still sends pointer updates to the room it is in", async () => {
--
describe("collaboration message formats", () => {
--
  describe("joining a room", () => {
    it("asks for the second format from a server that relays it", async () => {
--
    it("asks for the second format from a server that relays newer ones too", async () => {
--
    it.each([null, 1])(
--
    it("goes back to the first format on a server
... [7620 more characters]
````
</details>

I've read the live-collaboration code and most of the app. I'm now checking the share-link side and the remaining UI before writing the spec.


**20. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "offset": 1000
}
````
<details><summary>result, 12783 chars</summary>

````
1000	                  }
1001	                : undefined,
1002	            },
1003	          },
1004	        }}
1005	        langCode={langCode}
1006	        renderCustomStats={renderCustomStats}
1007	        detectScroll={false}
1008	        handleKeyboardGlobally={true}
1009	        autoFocus={true}
1010	        theme={editorTheme}
1011	        onThemeChange={setAppTheme}
1012	        onLinkOpen={(element, event) => {
1013	          if (element.link && isElementLink(element.link)) {
1014	            event.preventDefault();
1015	            excalidrawAPI?.setViewport({
1016	              target: element.link,
1017	              fit: "scale-down",
1018	              animation: true,
1019	            });
1020	          }
1021	        }}
1022	      >
1023	        {collabAPI && isCollabAvailable && (
1024	          <Region area="top-right">
1025	            {/* not while collaborating (the collaborator list needs the
1026	                room); first to go once it doesn't fit */}
1027	            {!isCollaborating && (
1028	              <Region.Item collapse="hide" priority={1} mobile="hide">
1029	                <ExcalidrawPlusPromoBanner
1030	                  isSignedIn={isExcalidrawPlusSignedUser}
1031	                />
1032	              </Region.Item>
1033	            )}
1034	            {collabError.message && (
1035	              <Region.Item mobile="hide">
1036	                <CollabError collabError={collabError} />
1037	              </Region.Item>
1038	            )}
1039	            <Region.Item collapse="render" priority={10} mobile="hide">
1040	              {({ collapsed }) => (
1041	                <LiveCollaborationTrigger
1042	                  isCollaborating={isCollaborating}
1043	                  onSelect={() =>
1044	                    setShareDialogState({ isOpen: true, type: "share" })
1045	                  }
1046	                  editorInterface={editorInterface}
1047	                  iconOnly={collapsed}
1048	                />
1049	              )}
1050	            </Region.Item>
1051	          </Region>
1052	        )}
1053	        <AppMainMenu
1054	          onCollabDialogOpen={onCollabDialogOpen}
1055	          isCollaborating={isCollaborating}
1056	          isCollabEnabled={isCollabAvailable}
1057	          theme={appTheme}
1058	          refresh={() => forceRefresh((prev) => !prev)}
1059	        />
1060	        <AppWelcomeScreen
1061	          onCollabDialogOpen={onCollabDialogOpen}
1062	          isCollabEnabled={isC
... [10283 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/components/AppMainMenu.tsx excalidraw-app/components/AppWelcomeScreen.tsx packages/excalidraw/components/ShareableLinkDialog.tsx; cat packages/excalidraw/data/encryption.ts packages/excalidraw/data/json.ts | head -130
````
<details><summary>result, 10726 chars</summary>

````
import {
  loginIcon,
  ExcalLogo,
  eyeIcon,
} from "@excalidraw/excalidraw/components/icons";
import { useI18n } from "@excalidraw/excalidraw/i18n";
import { MainMenu } from "@excalidraw/excalidraw/index";
import React from "react";

import { isDevEnv } from "@excalidraw/common";

import type { Theme } from "@excalidraw/element/types";

import { LanguageList } from "../app-language/LanguageList";
import { isExcalidrawPlusSignedUser } from "../app_constants";

import { saveDebugState } from "./DebugCanvas";

export const AppMainMenu: React.FC<{
  onCollabDialogOpen: () => any;
  isCollaborating: boolean;
  isCollabEnabled: boolean;
  theme: Theme | "system";
  refresh: () => void;
}> = React.memo((props) => {
  const { t } = useI18n();
  return (
    <MainMenu>
      <MainMenu.DefaultItems.LoadScene />
      <MainMenu.DefaultItems.SaveToActiveFile />
      <MainMenu.DefaultItems.Export />
      <MainMenu.DefaultItems.SaveAsImage />
      {props.isCollabEnabled && (
        <MainMenu.DefaultItems.LiveCollaborationTrigger
          isCollaborating={props.isCollaborating}
          onSelect={() => props.onCollabDialogOpen()}
        />
      )}
      <MainMenu.DefaultItems.CommandPalette className="highlighted" />
      <MainMenu.DefaultItems.SearchMenu />
      <MainMenu.DefaultItems.Help />
      <MainMenu.DefaultItems.ClearCanvas />
      <MainMenu.Separator />
      <MainMenu.ItemLink
        icon={ExcalLogo}
        href={`${
          import.meta.env.VITE_APP_PLUS_LP
        }/plus?utm_source=excalidraw&utm_medium=app&utm_content=hamburger`}
        className=""
      >
        Excalidraw+
      </MainMenu.ItemLink>
      <MainMenu.DefaultItems.Socials />
      <MainMenu.ItemLink
        icon={loginIcon}
        href={`${import.meta.env.VITE_APP_PLUS_APP}${
          isExcalidrawPlusSignedUser ? "" : "/sign-up"
        }?utm_source=signin&utm_medium=app&utm_content=hamburger`}
        className="highlighted"
      >
        {isExcalidrawPlusSignedUser ? t("labels.signIn") : t("labels.signUp")}
      </MainMenu.ItemLink>
      {isDevEnv() && (
        <MainMenu.Item
          icon={eyeIcon}
          onSelect={() => {
            if (window.visualDebug) {
              delete window.visualDebug;
              saveDebugState({ enabled: false });
            } else {
              window.visualDebug = { data: [] };
              saveDebugState({ enabled: true });
            }
            props?.refresh();
          }}
        >
          Visual Debug
   
... [8226 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw; grep -n "onExportToBackend" -B5 -A20 packages/excalidraw/components/JSONExportDialog.tsx; grep -n "clearAppStateForDatabase\|cleanAppStateForExport" -A8 packages/excalidraw/appState.ts | head -40; grep -nE "^\s+(name|viewBackgroundColor|gridSize|gridStep|gridModeEnabled|lockedMultiSelections):" packages/excalidraw/appState.ts; cat packages/common/src/constants.ts | grep -nE "IDLE_THRESHOLD|ACTIVE_THRESHOLD|COLLAB|idle"; grep -rn "throttleCollabUpdate\|class PointerBatcher" -A12 packages/excalidraw/*.ts packages/excalidraw/data/*.ts packages/excalidraw/collab* 2>/dev/null | head -60; grep -n "isInvisiblySmallElement = " -A20 packages/element/src/sizeHelpers.ts
````
<details><summary>result, 7348 chars</summary>

````
43-  actionManager: ActionManager;
44-  onCloseRequest: () => void;
45-  exportOpts: ExportOpts;
46-  canvas: HTMLCanvasElement;
47-}) => {
48:  const { onExportToBackend } = exportOpts;
49-  return (
50-    <div className="ExportDialog ExportDialog--json">
51-      <div className="ExportDialog-cards">
52-        {exportOpts.saveFileToDisk && (
53-          <Card color="lime">
54-            <div className="Card-icon">{exportToFileIcon}</div>
55-            <h2>{t("exportDialog.disk_title")}</h2>
56-            <div className="Card-details">
57-              {t("exportDialog.disk_details")}
58-              {!nativeFileSystemSupported &&
59-                actionManager.renderAction("changeProjectName")}
60-            </div>
61-            <IconButton
62-              className="Card-button"
63-              type="button"
64-              title={t("exportDialog.disk_button")}
65-              aria-label={t("exportDialog.disk_button")}
66-              showAriaLabel={true}
67-              onClick={() => {
68-                actionManager.executeAction(actionSaveFileToDisk, "ui");
69-              }}
70-            />
71-          </Card>
72-        )}
73:        {onExportToBackend && (
74-          <Card color="pink">
75-            <div className="Card-icon">{LinkIcon}</div>
76-            <h2>{t("exportDialog.link_title")}</h2>
77-            <div className="Card-details">{t("exportDialog.link_details")}</div>
78-            <IconButton
79-              className="Card-button"
80-              type="button"
81-              title={t("exportDialog.link_button")}
82-              aria-label={t("exportDialog.link_button")}
83-              showAriaLabel={true}
84-              onClick={async () => {
85-                try {
86-                  trackEvent("export", "link", `ui (${getFrame()})`);
87:                  await onExportToBackend(elements, appState, files);
88-                  onCloseRequest();
89-                } catch (error: any) {
90-                  setAppState({ errorMessage: error.message });
91-                }
92-              }}
93-            />
94-          </Card>
95-        )}
96-        {exportOpts.renderCustomUI &&
97-          exportOpts.renderCustomUI(elements, appState, files, canvas)}
98-      </div>
99-    </div>
100-  );
101-};
102-
103-export const JSONExportDialog = ({
104-  elements,
105-  appState,
106-  files,
107-  actionManager,
386:export const cleanAppStateForExport = (appState: Partial<AppState>) => {
387-  ret
... [4848 more characters]
````
</details>

**23. Bash** 
````
cd /work/excalidraw; grep -rn "userToFollow\|onUserFollow\|UNFOLLOW" packages/excalidraw/components/App.tsx packages/excalidraw/components/UserList.tsx packages/excalidraw/actions/actionNavigate.tsx | head -30; grep -rn "idleState\|IDLE\|AWAY" packages/excalidraw/renderer packages/excalidraw/clients.ts | head; grep -n "isCollaborating" packages/excalidraw/components/App.tsx packages/excalidraw/actions/*.tsx | head -30; grep -n "idle\|active" -i excalidraw-app/collab/Collab.tsx | head -5; grep -n "isCollaborating\|collab" -i excalidraw-app/components/AI.tsx excalidraw-app/components/AppFooter.tsx excalidraw-app/components/ExportToExcalidrawPlus.tsx excalidraw-app/CustomStats.tsx excalidraw-app/components/TopErrorBoundary.tsx | head
````
<details><summary>result, 2085 chars</summary>

````
packages/excalidraw/components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
packages/excalidraw/components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
packages/excalidraw/components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
packages/excalidraw/components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
packages/excalidraw/components/App.tsx:4871:    this.props.onUserFollow?.(payload);
packages/excalidraw/components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
packages/excalidraw/components/App.tsx:4878:    if (this.props.userToFollow) {
packages/excalidraw/components/App.tsx:4880:        userToFollow: this.props.userToFollow,
packages/excalidraw/components/App.tsx:4881:        action: "UNFOLLOW",
packages/excalidraw/components/UserList.tsx:122:  userToFollow: SocketId | null;
packages/excalidraw/components/UserList.tsx:144:    userToFollow,
packages/excalidraw/components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
packages/excalidraw/components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
packages/excalidraw/components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
packages/excalidraw/components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
packages/excalidraw/actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
packages/excalidraw/actions/actionNavigate.tsx:45:      userToFollow: {
packages/excalidraw/clients.ts:143:      userState === UserIdleState.IDLE ||
packages/excalidraw/clients.ts:144:      userState === UserIdleState.AWAY;
packages/excalidraw/components/App.tsx:2455:                            isCollaborating={this.props.isCollaborating}
17:  IDLE_THRESHOLD,
18:  ACTIVE_THRESHOLD,
19:  UserIdleState,
124:  activeRoomLink: string | null;
127:export const activeRoomLinkAtom = atom<string | null>(null);
````
</details>

**24. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/sentry.ts; grep -n -i -B3 -A12 "analytics\|sa_event\|simpleanalytics" excalidraw-app/index.html | head -60; grep -n -A8 "useAtomWithInitialValue = " excalidraw-app/app-jotai.ts; grep -rn -A10 "isRunningInIframe = \|ENCRYPTION_KEY_BITS =" packages/common/src; grep -n "maybeUnfollowRemoteUser()" -B4 packages/excalidraw/components/App.tsx | head -60; grep -n "UserToFollow = " -A6 packages/excalidraw/types.ts; grep -rn "exportBackground: " packages/excalidraw/appState.ts; grep -rn -A12 "preventUnload = " packages/common/src
````
<details><summary>result, 7232 chars</summary>

````
import { getFeatureFlag } from "@excalidraw/common";
import * as Sentry from "@sentry/browser";
import callsites from "callsites";

const SentryEnvHostnameMap: { [key: string]: string } = {
  "excalidraw.com": "production",
  "staging.excalidraw.com": "staging",
  "vercel.app": "staging",
};

const SENTRY_DISABLED = import.meta.env.VITE_APP_DISABLE_SENTRY === "true";

// Disable Sentry locally or inside the Docker to avoid noise/respect privacy
const onlineEnv =
  !SENTRY_DISABLED &&
  Object.keys(SentryEnvHostnameMap).find(
    (item) => window.location.hostname.indexOf(item) >= 0,
  );

Sentry.init({
  dsn: onlineEnv
    ? "https://7bfc596a5bf945eda6b660d3015a5460@sentry.io/5179260"
    : undefined,
  environment: onlineEnv ? SentryEnvHostnameMap[onlineEnv] : undefined,
  release: import.meta.env.VITE_APP_GIT_SHA,
  ignoreErrors: [
    "undefined is not an object (evaluating 'window.__pad.performLoop')", // Only happens on Safari, but spams our servers. Doesn't break anything
    "InvalidStateError: Failed to execute 'transaction' on 'IDBDatabase': The database connection is closing.", // Not much we can do about the IndexedDB closing error
    /(Failed to fetch|(fetch|loading) dynamically imported module)/i, // This is happening when a service worker tries to load an old asset
    /QuotaExceededError: (The quota has been exceeded|.*setItem.*Storage)/i, // localStorage quota exceeded
    "Internal error opening backing store for indexedDB.open", // Private mode and disabled indexedDB
  ],
  integrations: [
    Sentry.captureConsoleIntegration({
      levels: ["error"],
    }),
    Sentry.featureFlagsIntegration(),
  ],
  beforeSend(event) {
    if (event.request?.url) {
      event.request.url = event.request.url.replace(/#.*$/, "");
    }

    if (!event.exception) {
      event.exception = {
        values: [
          {
            type: "ConsoleError",
            value: event.message ?? "Unknown error",
            stacktrace: {
              frames: callsites()
                .slice(1)
                .filter(
                  (frame) =>
                    frame.getFileName() &&
                    !frame.getFileName()?.includes("@sentry_browser.js"),
                )
                .map((frame) => ({
                  filename: frame.getFileName() ?? undefined,
                  function: frame.getFunctionName() ?? undefined,
                  in_app: !(
                    frame.getFileName()?.includes("node_modules") ?? false
              
... [4732 more characters]
````
</details>

**25. Bash** 
````
cd /work/excalidraw; sed -n 4866,4890p packages/excalidraw/components/App.tsx; grep -rn "UnfollowRemoteUser\|unfollow" -i packages/excalidraw/components/App.tsx packages/excalidraw/actions/*.ts* | head -30; sed -n 24,40p excalidraw-app/app-jotai.ts
````
<details><summary>result, 2157 chars</summary>

````
  /** emits a follow/unfollow intent to the host (which owns the
   *  `userToFollow` state) via both the `onUserFollow` prop and the
   *  imperative API emitter */
  public emitUserFollowIntent = (payload: OnUserFollowedPayload) => {
    this.onUserFollowEmitter.trigger(payload);
    this.props.onUserFollow?.(payload);
  };

  /** emits an UNFOLLOW intent if currently following someone — use on
   *  viewport changes that take the view over from the followed user (user
   *  pans and zooms, `setViewport` navigation) */
  public requestUnfollow = () => {
    if (this.props.userToFollow) {
      this.emitUserFollowIntent({
        userToFollow: this.props.userToFollow,
        action: "UNFOLLOW",
      });
    }
  };

  setToast = (toast: AppState["toast"]) => {
    this.setState({ toast });
  };

  private showSceneReplacedToast() {
packages/excalidraw/components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
packages/excalidraw/components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
packages/excalidraw/components/App.tsx:4877:  public requestUnfollow = () => {
packages/excalidraw/components/App.tsx:4881:        action: "UNFOLLOW",
packages/excalidraw/components/App.tsx:7710:      this.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:154:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:207:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:260:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:336:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:379:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:418:    app.requestUnfollow();
packages/excalidraw/actions/actionNavigate.tsx:37:      app.requestUnfollow();
  const [value, setValue] = useAtom(atom);

  useLayoutEffect(() => {
    if (typeof initialValue === "function") {
      // @ts-ignore
      setValue(initialValue());
    } else {
      setValue(initialValue);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return [value, setValue] as const;
};
````
</details>

**26. Bash** 
````
cd /work/excalidraw; grep -rn "MAX_ALLOWED_FILE_BYTES\|maxWidthOrHeight\|resizeImageFile" packages/excalidraw/components/App.tsx packages/common/src/constants.ts packages/excalidraw/data/blob.ts; grep -n -B4 -A40 "private initializeImage = async\|private async initializeImage\|initializeImage = async" packages/excalidraw/components/App.tsx | grep -n "size\|resize\|SVG\|svg\|MAX" 
````
<details><summary>result, 947 chars</summary>

````
packages/excalidraw/components/App.tsx:296:  resizeImageFile,
packages/excalidraw/components/App.tsx:10562:      const { maxWidthOrHeight, maxFileSizeBytes } = this.props.imageOptions;
packages/excalidraw/components/App.tsx:10565:        imageFile = await resizeImageFile(imageFile, {
packages/excalidraw/components/App.tsx:10566:          maxWidthOrHeight,
packages/excalidraw/data/blob.ts:361:export const resizeImageFile = async (
packages/excalidraw/data/blob.ts:366:    maxWidthOrHeight: number;
packages/excalidraw/data/blob.ts:382:      Math.max(dimensions.width, dimensions.height) <= opts.maxWidthOrHeight
packages/excalidraw/data/blob.ts:412:    [await reduce.toBlob(file, { max: opts.maxWidthOrHeight, alpha: true })],
18:10535-    if (mimeType === MIME_TYPES.svg) {
20:10537-        imageFile = SVGStringToFile(
21:10538-          normalizeSVG(await imageFile.text()),
26:10543-        throw new Error(t("errors.svgImageInsertError"));
````
</details>

**27. Bash** 
````
cd /work/excalidraw; sed -n 10525,10610p packages/excalidraw/components/App.tsx; grep -rn "maxFileSizeBytes\|maxWidthOrHeight" packages/common/src packages/excalidraw/components/App.tsx packages/excalidraw/index.tsx
````
<details><summary>result, 3908 chars</summary>

````
  ) => {
    // at this point this should be guaranteed image file, but we do this check
    // to satisfy TS down the line
    if (!isSupportedImageFile(imageFile)) {
      throw new Error(t("errors.unsupportedFileType"));
    }
    const mimeType = imageFile.type;

    this.cursor.set("wait");

    if (mimeType === MIME_TYPES.svg) {
      try {
        imageFile = SVGStringToFile(
          normalizeSVG(await imageFile.text()),
          imageFile.name,
        );
      } catch (error: any) {
        console.warn(error);
        throw new Error(t("errors.svgImageInsertError"));
      }
    }

    // generate image id (by default the file digest) before any
    // resizing/compression takes place to keep it more portable
    const fileId = await ((this.props.generateIdForFile?.(
      imageFile,
    ) as Promise<FileId>) || generateIdFromFile(imageFile));

    if (!fileId) {
      console.warn(
        "Couldn't generate file id or the supplied `generateIdForFile` didn't resolve to one.",
      );
      throw new Error(t("errors.imageInsertError"));
    }

    const existingFileData = this.files[fileId];
    if (!existingFileData?.dataURL) {
      const { maxWidthOrHeight, maxFileSizeBytes } = this.props.imageOptions;

      try {
        imageFile = await resizeImageFile(imageFile, {
          maxWidthOrHeight,
        });
      } catch (error: any) {
        console.error(
          "Error trying to resizing image file on insertion",
          error,
        );
      }

      if (imageFile.size > maxFileSizeBytes) {
        throw new Error(
          t("errors.fileTooBig", {
            maxSize: `${Math.trunc(maxFileSizeBytes / 1024 / 1024)}MB`,
          }),
        );
      }
    }

    const dataURL =
      this.files[fileId]?.dataURL || (await getDataURL(imageFile));

    return new Promise<NonDeleted<InitializedExcalidrawImageElement>>(
      async (resolve, reject) => {
        try {
          let initializedImageElement = this.getLatestInitializedImageElement(
            placeholderImageElement,
            fileId,
          );

          this.addMissingFiles([
            {
              mimeType,
              id: fileId,
              dataURL,
              created: Date.now(),
              lastRetrieved: Date.now(),
            },
          ]);

          if (!this.imageCache.get(fileId)) {
            this.addNewImagesToImageCache();

            const { erroredFiles } = await this.updateImageCache([
              initializedImageElement,

... [1408 more characters]
````
</details>

**28. Bash** 
````
cd /work/excalidraw; grep -n "server: true" packages/excalidraw/appState.ts; grep -n -A5 "DEFAULT_IMAGE_OPTIONS\b.*=\|const DEFAULT_IMAGE_OPTIONS" packages/common/src/constants.ts; command -v lychee markdownlint-cli2; git log -1 --format='%an %ae'
````
<details><summary>result, 420 chars</summary>

````
284:  gridSize: { browser: true, export: true, server: true },
285:  gridStep: { browser: true, export: true, server: true },
286:  gridModeEnabled: { browser: true, export: true, server: true },
338:  viewBackgroundColor: { browser: true, export: true, server: true },
351:  lockedMultiSelections: { browser: true, export: true, server: true },
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
Dev dev@localhost
````
</details>

I'm drafting the spec files now on branch `spec`. I've also found several likely faults, which will go into `open.md` as questions instead of being written down as rules.


**29. Bash** 
````
cd /work/excalidraw; grep -rn -A4 "DEFAULT_IMAGE_OPTIONS" packages/common/src packages/excalidraw/index.tsx | head -12; git checkout -b spec && mkdir -p docs/spec/product/live-collaboration docs/spec/product/share-links docs/spec/technical ci .github/workflows && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/check-spec.sh /work/ursus/template/ci/spec.markdownlint.json ci/ && cp /work/ursus/template/ci/github-workflow.yml .github/workflows/spec.yml && cp /work/ursus/template/ci/github-workflow.yml ci/ && git status --short

cat > docs/spec/product/general.md <<'EOF'
# Sharing a drawing

This spec so far covers live collaboration and share links in the web app, not the rest of the product.

## Rules

### Nobody needs an account, the link is the permission

Whoever has a link can open what it leads to.
Whoever has the link of a live session can also change its drawing.
There are no passwords or roles.

### The servers can't read what is drawn

Drawings and images are encrypted in the browser before they are sent or stored.
So are the pointers and selections that a live session shows.
The key is the part of the link after the `#`, and the app doesn't send it to the servers that pass on or store the drawing.
EOF

cat > docs/spec/product/live-collaboration/general.md <<'EOF'
# Live collaboration

## Goals

- As somebody who draws with others, I want all of us to work on one drawing at the same time and see each other doing it, so that we can think something through together while apart.
EOF

cat > docs/spec/product/live-collaboration/sessions.md <<'EOF'
# Starting, joining and leaving a session

## Rules

### Starting a session shares the drawing on the canvas

The drawing becomes the drawing of a new room, and the address becomes the link that invites others.
What was deleted before the start is not sent along.
The link can be copied, passed to the device's share function where the browser has one, or scanned as a QR code.

### A room link opens the room's drawing, not mixed with yours

Opening a room link while you are in no session joins that room without asking.
The canvas then shows the room's drawing, and nothing of your own drawing is added to it.

### Your own drawing is kept while you are in a session

What happens in a session does not overwrite the drawing that the browser has kept for you.
Closing the tab and opening the app without the link brings that drawing back.

### Stopping a session asks before the room's drawing replaces yours

Stopping asks for confirmation, because the room's drawing then takes the place of your own kept drawing.
If you confirm, you keep the room's drawing on your own and the others carry on without you.
If you don't, you stay in the session.

### Going to another drawing in the same tab leaves the session without asking

This happens when the address changes to one that is no room link, such as a share link.
Your own kept drawing is not replaced by the room's.

### The room
... [5991 more characters]
````
<details><summary>result, 812 chars</summary>

````
packages/excalidraw/index.tsx:38:import { DEFAULT_IMAGE_OPTIONS, DEFAULT_UI_OPTIONS } from "./appState";
packages/excalidraw/index.tsx-39-
packages/excalidraw/index.tsx-40-import type {
packages/excalidraw/index.tsx-41-  AppProps,
packages/excalidraw/index.tsx-42-  AppState,
--
packages/excalidraw/index.tsx:158:      imageOptions?.maxFileSizeBytes ?? DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes,
packages/excalidraw/index.tsx-159-    maxWidthOrHeight:
packages/excalidraw/index.tsx:160:      imageOptions?.maxWidthOrHeight ?? DEFAULT_IMAGE_OPTIONS.maxWidthOrHeight,
packages/excalidraw/index.tsx-161-  };
packages/excalidraw/index.tsx-162-
packages/excalidraw/index.tsx-163-  const setExcalidrawAPI = useContext(ExcalidrawAPISetContext);
Switched to a new branch 'spec'
?? .github/workflows/spec.yml
?? ci/
?? docs/
````
</details>

**30. Bash** 
````
cd /work/excalidraw; grep -n -A5 "DEFAULT_IMAGE_OPTIONS" packages/excalidraw/appState.ts; grep -rn "imageOptions" excalidraw-app --include=*.tsx
````
<details><summary>result, 223 chars</summary>

````
437:export const DEFAULT_IMAGE_OPTIONS: AppProps["imageOptions"] = {
438-  maxWidthOrHeight: 1440,
439-  maxFileSizeBytes: 4 * 1024 * 1024,
440-};
441-
442-export const isSelectionLikeTool = (type: ToolType | "custom") => {
````
</details>

**31. Bash** 
````
cd /work/excalidraw; grep -rn -A10 "alert--warning\|\.alert {\|\.alert--\|&--warning" excalidraw-app/index.scss; grep -n "{children}" packages/excalidraw/components/LayerUI.tsx packages/excalidraw/components/App.tsx
````
<details><summary>result, 626 chars</summary>

````
57:  .alert {
58-    pointer-events: none;
59-    position: absolute;
60-    top: 6.5rem;
61-    left: 50%;
62-    transform: translateX(-50%);
63-    padding: 0.5rem 1rem;
64-    font-size: 0.875rem;
65-    text-align: center;
66-    line-height: 1.5;
67-    border-radius: var(--border-radius-md);
--
71:    &--warning {
72-      background-color: var(--color-warning);
73-      color: var(--color-text-warning);
74-    }
75-
76-    &--danger {
77-      background-color: var(--color-danger-dark);
78-      color: var(--color-danger-text);
79-    }
80-  }
81-}
packages/excalidraw/components/LayerUI.tsx:791:      {children}
````
</details>

**32. Bash** 
````
cd /work/excalidraw/docs/spec; python3 -I - <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, "w").write(s.replace(old, new))
g = "product/general.md"
sub(g, "This spec so far covers live collaboration and share links in the web app, not the rest of the product.\n\n", "")
sub(g, "before they are sent or stored.", "before they leave it.")
s = "product/live-collaboration/sessions.md"
sub(s, "The drawing becomes the drawing of a new room", "The shapes on the canvas become the drawing of a new room")
sub(s, "Opening a room link while you are in no session", "Opening an intact room link while you are in no session")
sub(s, "### Going to another drawing in the same tab leaves", "### Going from a session to another drawing in the same tab leaves")
sub(s, "This happens when the address changes to one that is no room link, such as a share link.", "This happens when the address changes to that of another drawing that is no live session, such as a share link.")
c = "product/live-collaboration/changes.md"
sub(c, "Your changes are saved to the room's storage about every 20 seconds", "Your changes to shapes are saved to the room's storage about every 20 seconds")
sub(c, "while something is not saved yet, or an image", "while changes to shapes are not saved yet, or an image")
sub(c, "A message says that saving failed, and says so if", "A message says that saving the shapes failed, and says so if")
sub(c, "Without network, a warning tells you that your changes are not being saved.\nOnce connected again, you get what the room saved meanwhile, and what you changed offline", "Once connected again, you get the shapes the room saved meanwhile, and the shapes you changed offline")
p = "product/live-collaboration/people.md"
sub(p, "when you have been idle for a minute", "when your pointer has rested for a minute")
l = "product/share-links/snapshots.md"
sub(l, "### A share link is a copy of the drawing at that moment", "### A share link does not change after it is made")
sub(l, "Later changes don't reach the copy", "It holds a copy of that moment: later changes don't reach it")
sub(l, "The loaded drawing is then your own to change, with your own settings such as the theme.", "The loaded drawing is then your own to change.")
sub(l, "which is opened like a shared drawing.", "which the app then opens.")
EOF
cat > open.md <<'EOF'
# Open questions

Each answer says which sentence then stands in the spec.

## Opening a link asks before it replaces your drawing: a link that can't be loaded

If a share link fails to load (deleted, server error), the app says so and shows an empty canvas, which the browser then keeps in place of your drawing.
An address that names a drawing file does this without even asking first.

- Fault: "A link that can't be loaded leaves your drawing as it was."
- Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."

## A room link opens the room's drawing: a second r
... [4336 more characters]
````
<details><summary>result, 1038 chars</summary>

````
diff --git a/AGENTS.md b/AGENTS.md
index e7c8de1..736d936 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -1,5 +1,7 @@
 # Guidelines
 
+Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
+
 - For new DOM/browser API usage, use `app.ownerDocument` and `app.ownerWindow` instead of globals; without `app`, derive them from the mounted node's `ownerDocument` and its `defaultView`.
 - When overriding properties of an existing type, prefer `Merge<Base, Overrides>` from `@excalidraw/common/utility-types` over `Omit<Base, keyof Overrides> & Overrides`.
 
diff --git a/CLAUDE.md b/CLAUDE.md
index e5f2283..0183c29 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -1,5 +1,7 @@
 # CLAUDE.md
 
+Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
+
 ## Project Structure
 
 Excalidraw is a **monorepo** with a clear separation between the core library and the application:
/opt/node22/bin/prettier
````
</details>

**33. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 7698,7715p components/App.tsx; grep -n "translateCanvas\b\|private handleWheel\|const handleWheel\|handleWheel = \|requestUnfollow" components/App.tsx | head -30; grep -n -A14 "translateCanvas: React.Component\|private translateCanvas\|translateCanvas = " components/App.tsx | head -40; grep -n "ExportDialog\b\|JSONExportDialog\b" -A4 components/LayerUI.tsx | head -30
````
<details><summary>result, 1626 chars</summary>

````
    const target = event.target as HTMLElement;
    // capture subsequent pointer events to the canvas
    // this makes other elements non-interactive until pointer up
    if (target.setPointerCapture) {
      target.setPointerCapture(event.pointerId);
    }

    this.maybeCleanupAfterMissingPointerUp(event.nativeEvent);
    // laser pointer is a presentation aid, not an edit — using it while
    // following someone shouldn't break follow
    if (this.state.activeTool.type !== "laser") {
      this.requestUnfollow();
    }

    if (this.state.searchMatches) {
      this.setState((state) => {
        return {
4877:  public requestUnfollow = () => {
7710:      this.requestUnfollow();
75:import { ImageExportDialog } from "./ImageExportDialog";
76-import { PngExportProvider } from "./PngExportButton";
77-import { Island } from "./Island";
78:import { JSONExportDialog } from "./JSONExportDialog";
79-import { LaserPointerButton } from "./LaserPointerButton";
80-import { Toast } from "./Toast";
81-import { Toolbar } from "./Toolbar";
82-import {
--
230:  const renderJSONExportDialog = () => {
231-    if (!UIOptions.canvasActions.export) {
232-      return null;
233-    }
234-
--
236:      <JSONExportDialog
237-        elements={elements}
238-        appState={appState}
239-        files={files}
240-        actionManager={actionManager}
--
248:  const renderImageExportDialog = () => {
249-    if (
250-      !UIOptions.canvasActions.saveAsImage ||
251-      appState.openDialog?.name !== "imageExport"
252-    ) {
--
257:      <ImageExportDialog
258-        elements={elements}
259-        appState={appState}
````
</details>

**34. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rn "handleWheel\|onWheel\|userToFollow\|shouldUnfollow" components/App.tsx wheel* hooks/*heel* viewport* 2>/dev/null | head -40; grep -n -B5 -A20 "const elements = \|elements={" components/LayerUI.tsx | grep -n "getNonDeleted\|elements" | head
````
<details><summary>result, 328 chars</summary>

````
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
6:237:        elements={elements}
27:258:        elements={elements}
54:932:          elements={elements}
````
</details>

I'm re-checking a sample of the spec sentences against the code, currently when following someone's view ends.


**35. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rniE "addEventListener\(\s*EVENT\.WHEEL|EVENT\.WHEEL|handleCanvasPanUsing|onWheel|handleWheel" --include=*.ts* . | grep -v test | head; grep -rn "private translateCanvas\|translateCanvas\b.*=" components/App.tsx | head; grep -rn "userToFollow" --include=*.ts* viewport* components/App*.ts* scene 2>/dev/null | head; grep -rln "requestUnfollow\|userToFollow" --include=*.ts* . | grep -v test
````
<details><summary>result, 975 chars</summary>

````
./components/App.tsx:4081:            EVENT.WHEEL,
./components/App.tsx:4132:              EVENT.WHEEL,
./components/App.tsx:4189:        EVENT.WHEEL,
./components/App.tsx:4257:        EVENT.WHEEL,
./components/Minimap/minimap-controller.chunk.ts:211:    container.addEventListener("wheel", this.onWheel, { passive: false });
./components/Minimap/minimap-controller.chunk.ts:213:      container.removeEventListener("wheel", this.onWheel);
./components/Minimap/minimap-controller.chunk.ts:659:  private onWheel = (event: WheelEvent) => {
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
./actions/actionNavigate.tsx
./actions/actionCanvas.tsx
./types.ts
./index.tsx
./components/LayerUI.tsx
./components/App.tsx
./components/UserList.tsx
./components/main-menu/MainMenu.tsx
./components/App.viewport.ts
````
</details>

**36. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "requestUnfollow\|userToFollow\|translate(\|setViewport\|private handleWheel\|^  [a-zA-Z]*[Ww]heel" components/App.viewport.ts | head -30; grep -n "WHEEL" -A2 components/App.tsx | head -20; grep -n -A50 "handleWheel = \|private handleWheel(\|onWheel = withBatched\|handleWheel = withBatched" components/App.tsx | grep -n "translate\|Unfollow\|viewport\|setState" | head
````
<details><summary>result, 822 chars</summary>

````
118:/** Resolves a `setViewport` target to a scene-coordinate box. */
170:      "supplied element target(s) for setViewport contain deleted or non-existent elements which have been filtered out",
747:  setViewport = (opts: SetViewportOptions | null) => {
782:    this.app.requestUnfollow();
866:    // a user gesture interrupting an animated `setViewport` takes over from
880:    this.app.requestUnfollow();
4081:            EVENT.WHEEL,
4082-            this.wheel.handle,
4083-            { passive: false },
--
4132:              EVENT.WHEEL,
4133-              this.wheel.preventBrowserZoom,
4134-              { passive: false },
--
4189:        EVENT.WHEEL,
4190-        this.wheel.handle,
4191-        { passive: false },
--
4257:        EVENT.WHEEL,
4258-        this.wheel.handle,
4259-        { passive: false },
````
</details>

**37. Bash** 
````
cd /work/excalidraw; python3 -I - <<'EOF'
def sub(f, old, new):
    f="docs/spec/"+f
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, "w").write(s.replace(old, new))
l="product/share-links/snapshots.md"
sub(l,"It holds a copy of that moment: later changes don't reach it, and","Later changes don't reach it, and")
sub(l,"### A share link carries the drawing, not your settings","### A share link leaves your settings with you")
s="product/live-collaboration/sessions.md"
sub(s,"### Starting a session shares the drawing on the canvas","### Starting a session makes a room from what is on the canvas")
sub(s,"The canvas then shows the room's drawing, and","The canvas then shows the room's shapes, and")
sub("open.md","## Images that fail to upload","## A share link does not change after it is made: images that fail to upload")
sub("open.md","## Images that are accepted but too large to share","## Starting a session makes a room from the canvas: images too large to share")
EOF
git add docs/spec/README.md ci .github/workflows/spec.yml CLAUDE.md AGENTS.md
git commit -qm "chore: set up the product spec and its check

Spec: none (setup)
git add docs/spec
git commit -qm "docs: first spec for live collaboration and share links

Code: none (first spec)
sh ci/check-spec.sh main; echo "exit $?"; prettier --check docs/spec/**/*.md docs/spec/*.md docs/spec/*/*/*.md ci/*.json ci/*.yml .github/workflows/spec.yml CLAUDE.md AGENTS.md 2>&1; git status --short; git log --oneline | head -3
````
<details><summary>result, 679 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 1 issue in 1 file
technical/share-links.md:5 error MD003/heading-style Heading style [Expected: atx; Actual: atx_closed]
docs/spec/open.md has questions that the owner has to answer first
exit 1
Checking formatting...
[error] Invalid configuration for file "/work/excalidraw/docs/spec/product/general.md":
[error] Cannot find package '@excalidraw/prettier-config' imported from /work/excalidraw/package.json
3847933 docs: first spec for live collaboration and share links
22a4ec0 chore: set up the product spec and its check
efabb3b Start
````
</details>

**38. Bash** 
````
cd /work/excalidraw; python3 -I - <<'EOF'
p="docs/spec/technical/share-links.md"
s=open(p).read().replace("### The key and the id stand in the part of the link after the #","### The key and the id stand after the `#` of the link")
open(p,"w").write(s)
EOF
git commit -qa --amend --no-edit; sh ci/check-spec.sh main; echo "exit $?"; prettier --no-config --check "docs/**/*.md" "ci/*.{json,yml}" .github/workflows/spec.yml CLAUDE.md AGENTS.md; git status --short; git diff main --stat
````
<details><summary>result, 1489 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
Checking formatting...
[warn] ci/spec.markdownlint.json
[warn] Code style issues found in the above file. Run Prettier with --write to fix.
 .github/workflows/spec.yml                       | 15 +++++
 AGENTS.md                                        |  2 +
 CLAUDE.md                                        |  2 +
 ci/check-spec.sh                                 | 50 +++++++++++++++
 ci/github-workflow.yml                           | 15 +++++
 ci/spec.markdownlint.json                        |  1 +
 docs/spec/README.md                              | 51 +++++++++++++++
 docs/spec/open.md                                | 81 ++++++++++++++++++++++++
 docs/spec/product/general.md                     | 15 +++++
 docs/spec/product/live-collaboration/changes.md  | 35 ++++++++++
 docs/spec/product/live-collaboration/general.md  |  5 ++
 docs/spec/product/live-collaboration/people.md   | 19 ++++++
 docs/spec/product/live-collaboration/sessions.md | 40 ++++++++++++
 docs/spec/product/share-links/snapshots.md       | 38 +++++++++++
 docs/spec/technical/collaboration.md             | 22 +++++++
 docs/spec/technical/general.md                   | 12 ++++
 docs/spec/technical/share-links.md               |  7 ++
 17 files changed, 410 insertions(+)
````
</details>

**39. Bash** 
````
cd /work/excalidraw; spec=$(git rev-parse HEAD); prettier --no-config --write ci/spec.markdownlint.json && git reset -q --soft HEAD~1 && git stash push -q --staged && git add ci/spec.markdownlint.json && git commit -q --amend --no-edit && git stash pop -q && git add docs/spec && git commit -qC $spec; cat ci/spec.markdownlint.json; git log --stat --format='--- %h %B' main..HEAD; git status --short; sh ci/check-spec.sh main; echo "exit $?"
````
<details><summary>result, 1702 chars</summary>

````
ci/spec.markdownlint.json 13ms
{ "MD013": false, "MD033": false, "MD034": false, "MD060": false }
--- 3d8b287 docs: first spec for live collaboration and share links

Code: none (first spec)


 docs/spec/open.md                                | 81 ++++++++++++++++++++++++
 docs/spec/product/general.md                     | 15 +++++
 docs/spec/product/live-collaboration/changes.md  | 35 ++++++++++
 docs/spec/product/live-collaboration/general.md  |  5 ++
 docs/spec/product/live-collaboration/people.md   | 19 ++++++
 docs/spec/product/live-collaboration/sessions.md | 40 ++++++++++++
 docs/spec/product/share-links/snapshots.md       | 38 +++++++++++
 docs/spec/technical/collaboration.md             | 22 +++++++
 docs/spec/technical/general.md                   | 12 ++++
 docs/spec/technical/share-links.md               |  7 ++
 10 files changed, 274 insertions(+)
--- 8619448 chore: set up the product spec and its check

Spec: none (setup)


 .github/workflows/spec.yml | 15 ++++++++++++++
 AGENTS.md                  |  2 ++
 CLAUDE.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 136 insertions(+)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
````
</details>

On branch `spec` (two commits, not pushed): live collaboration and share links are described in `docs/spec/`; the editor, local saving, libraries, export, AI features and Excalidraw+ aren't yet.
Answer first, in `docs/spec/open.md`: a link that fails to load can replace your own drawing with an empty one, and a second room link during a session leaves you drawing in the old room.
Also there: keys possibly reaching error reports, a damaged share link loading forever, silent or oversized image uploads, unencrypted names when following, an invisible offline warning and a damaged room link.
The last question asks you to confirm the goals, constraints and one reason, which I inferred.
I checked over twenty sentences, partly against code already read rather than reopened; 4 were wrong and are fixed (what's encrypted, when someone counts as idle, settings on opened links, the offline warning).
Not in the spec or `open.md`: a wrong room key raises an alert for every incoming message, and images in a drawing opened from a file address may not show.
`ci/check-spec.sh` fails only on the open questions; nothing in the app was run and no product code changed.
Setup also added `.github/workflows/spec.yml` (actions not pinned to commits, unlike your lint workflow) and a pointer line in `CLAUDE.md` and `AGENTS.md`.
