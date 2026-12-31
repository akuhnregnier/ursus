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
cd /work/excalidraw; git status; git log --oneline | head -5; git branch -a; ls; ls -a /work/ursus/template /work/ursus/template/*  /work/ursus/template/docs/spec; ls docs .github/workflows .claude/skills; ls excalidraw-app excalidraw-app/collab excalidraw-app/data excalidraw-app/share excalidraw-app/components excalidraw-app/tests
````
<details><summary>result, 2233 chars</summary>

````
On branch main
nothing to commit, working tree clean
4595b4a Start
* main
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
/work/ursus/template:
.
..
ci
docs
skills

/work/ursus/template/ci:
.
..
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
.
..
spec

/work/ursus/template/docs/spec:
.
..
README.md

/work/ursus/template/skills:
.
..
ursus-adopt
ursus-audit
ursus-sync
ls: cannot access 'docs': No such file or directory
.claude/skills:
ursus-adopt
ursus-audit
ursus-sync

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
excalidraw-app:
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

excalidraw-app/collab:
Collab.tsx
CollabError.scss
CollabError.tsx
Portal.tsx
joinAnswers.ts
reconnectPacing.ts

excalidraw-app/components:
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

excalidraw-app/data:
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

excalidraw-app/share:
QRCode.tsx
ShareDialog.scss
ShareDialog.tsx
qrcode.chunk.ts

excalidraw-app/tests:
LanguageList.test.tsx
MobileMenu.test.tsx
__snapshots__
appRoutes.test.ts
collab.test.tsx
collabJoin.test.tsx
collabLeave.test.tsx
collabMessageFormat.test.tsx
collabPointers.test.tsx
collabReconnect.test.tsx
collabUnmount.test.tsx
firebase.test.ts
joinAnswers.test.ts
reconnectPacing.test.ts
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cat /work/excalidraw/AGENTS.md; diff -rq skills /work/excalidraw/.claude/skills; cat /work/excalidraw/.gitignore; cd /work/excalidraw; ls -la .claude; cat .prettierignore .lintstagedrc.js; ls .husky; cat .husky/*
````
<details><summary>result, 13820 chars</summary>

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
... [11320 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Collab.tsx
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/b52z3zimg.txt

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

**5. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Portal.tsx collab/joinAnswers.ts collab/reconnectPacing.ts data/index.ts
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/bop0secjz.txt

Preview (start and end):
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
[… 36.1KB omitted …]
    ),
    { encryptionKey },
  );

  try {
    const filesMap = new Map<FileId, BinaryFileData>();
    for (const element of elements) {
      if (isInitializedImageElement(element) && files[element.fileId]) {
        filesMap.set(element.fileId, files[element.fileId]);
      }
    }

    const filesToUpload = await encodeFilesForUpload({
      files: filesMap,
      encryptionKey,
      maxBytes: FILE_UPLOAD_MAX_BYTES,
    });

    const response = await fetch(BACKEND_V2_POST, {
      method: "POST",
      body: payload.buffer,
    });
    const json = await response.json();
    if (json.id) {
      const url = new URL(window.location.href);
      // We need to store the key (and less importantly the id) as hash instead
      // of queryParam in order to never send it to the server
      url.hash = `json=${json.id},${encryptionKey}`;
      const urlString = url.toString();

      await saveFilesToFirebase({
        prefix: `/files/shareLinks/${json.id}`,
        files: filesToUpload,
      });

      return { url: urlString, errorMessage: null };
    } else if (json.error_class === "RequestTooLargeError") {
      return {
        url: null,
        errorMessage: t("alerts.couldNotCreateShareableLinkTooBig"),
      };
    }

    return { url: null, errorMessage: t("alerts.couldNotCreateShareableLink") };
  } catch (error: any) {
    console.error(error);

    return { url: null, errorMessage: t("alerts.couldNotCreateShareableLink") };
  }
};
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/firebase.ts data/firebaseSDK.ts data/syncable.ts data/FileManager.ts app_constants.ts; cat ../firebase-project/*.rules
````
<details><summary>result, 21827 chars</summary>

````
import { reconcileElements } from "@excalidraw/excalidraw";
import { MIME_TYPES, toBrandedType } from "@excalidraw/common";
import { decompressData } from "@excalidraw/excalidraw/data/encode";
import {
  encryptData,
  decryptData,
} from "@excalidraw/excalidraw/data/encryption";
import { restoreElements } from "@excalidraw/excalidraw/data/restore";
import { getSceneVersion } from "@excalidraw/element";

import type { RemoteExcalidrawElement } from "@excalidraw/excalidraw/data/reconcile";
import type {
  ExcalidrawElement,
  FileId,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";
import type {
  AppState,
  BinaryFileData,
  BinaryFileMetadata,
  DataURL,
} from "@excalidraw/excalidraw/types";

import { FILE_CACHE_MAX_AGE_SEC } from "../app_constants";

import { getSyncableElements } from "./syncable";

import type Portal from "../collab/Portal";
import type { Socket } from "socket.io-client";
import type { Bytes } from "firebase/firestore";
import type { UploadMetadata } from "firebase/storage";
import type { SyncableExcalidrawElement } from "./syncable";

// private
// -----------------------------------------------------------------------------

let FIREBASE_CONFIG: Record<string, any>;
try {
  FIREBASE_CONFIG = JSON.parse(import.meta.env.VITE_APP_FIREBASE_CONFIG);
} catch (error: any) {
  console.warn(
    `Error JSON parsing firebase config. Supplied value: ${
      import.meta.env.VITE_APP_FIREBASE_CONFIG
    }`,
  );
  FIREBASE_CONFIG = {};
}

const lazy = <T>(load: () => Promise<T>) => {
  let promise: Promise<T> | null = null;
  return () =>
    (promise ??= load().catch((error) => {
      promise = null;
      throw error;
    }));
};

const _initializeFirebase = lazy(async () => {
  const sdk = await import("./firebaseSDK");
  return { sdk, app: sdk.initializeApp(FIREBASE_CONFIG) };
});

const _loadFirestore = lazy(async () => {
  const { sdk, app } = await _initializeFirebase();
  const { getFirestore, doc, getDoc, runTransaction, Bytes } = sdk;
  return { firestore: getFirestore(app), doc, getDoc, runTransaction, Bytes };
});

const _loadStorage = lazy(async () => {
  const { sdk, app } = await _initializeFirebase();
  const { getStorage, ref, uploadBytes } = sdk;
  return { storage: getStorage(app), ref, uploadBytes };
});

// -----------------------------------------------------------------------------

export const uploadBytesToFirebase = async (
  path: string,
  data: Blob | Uint8Array,
  metadata?: UploadMetadata,
) => {

... [19327 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat App.tsx
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/b37rh12n2.txt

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

**8. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat share/ShareDialog.tsx collab/CollabError.tsx components/AppMainMenu.tsx components/AppWelcomeScreen.tsx app_routes.ts
````
<details><summary>result, 14935 chars</summary>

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
... [12435 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/b52z3zimg.txt",
 "allow_large": true
}
````
<details><summary>result, 52354 chars</summary>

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
... [49854 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/bop0secjz.txt",
 "allow_large": true
}
````
<details><summary>result, 43855 chars</summary>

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
... [41355 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-excalidraw/9d8b87f0-c9ee-4ed1-99c5-4da2806fd27b/tool-results/b37rh12n2.txt",
 "allow_large": true
}
````
<details><summary>result, 47868 chars</summary>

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
... [45368 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw; cat $P/data/reconcile.ts; sed -n '/const _clearElements\|export const serializeAsJSON/,+40p' $P/data/json.ts; grep -n -A6 "viewBackgroundColor: {\|gridSize: {\|gridStep: {\|gridModeEnabled: {\|lockedMultiSelections: {\|name: {" $P/appState.ts | head -60; grep -rn "IDLE_THRESHOLD =\|ACTIVE_THRESHOLD =\|MAX_ALLOWED_FILE_BYTES\b.*=\|DEFAULT_MAX_IMAGE\|maxWidthOrHeight:" packages/common/src/constants.ts; cat excalidraw-app/data/localStorage.ts | sed -n 1,60p
````
<details><summary>result, 8692 chars</summary>

````
import throttle from "lodash.throttle";

import { arrayToMap, isDevEnv, isTestEnv } from "@excalidraw/common";

import {
  orderByFractionalIndex,
  syncInvalidIndices,
  validateFractionalIndices,
} from "@excalidraw/element";

import type { OrderedExcalidrawElement } from "@excalidraw/element/types";

import type { MakeBrand } from "@excalidraw/common/utility-types";

import type { AppState } from "../types";

export type ReconciledExcalidrawElement = OrderedExcalidrawElement &
  MakeBrand<"ReconciledElement">;

export type RemoteExcalidrawElement = OrderedExcalidrawElement &
  MakeBrand<"RemoteExcalidrawElement">;

export const shouldDiscardRemoteElement = (
  localAppState: AppState,
  local: OrderedExcalidrawElement | undefined,
  remote: RemoteExcalidrawElement,
): boolean => {
  if (
    local &&
    // local element is being edited. (Not a text in its editor: the editor
    // holds the draft, and writes it on top of whatever the scene has by
    // then, so the newest write wins on every client. Discarded, a remote
    // copy isn't sent again, and the clients end up on different texts.)
    (local.id === localAppState.resizingElement?.id ||
      local.id === localAppState.newElement?.id ||
      // local element is newer
      local.version > remote.version ||
      // resolve conflicting edits deterministically by taking the one with
      // the lowest versionNonce
      (local.version === remote.version &&
        local.versionNonce <= remote.versionNonce))
  ) {
    return true;
  }
  return false;
};

const validateIndicesThrottled = throttle(
  (
    orderedElements: readonly OrderedExcalidrawElement[],
    localElements: readonly OrderedExcalidrawElement[],
    remoteElements: readonly RemoteExcalidrawElement[],
  ) => {
    if (isDevEnv() || isTestEnv() || window?.DEBUG_FRACTIONAL_INDICES) {
      // create new instances due to the mutation
      const elements = syncInvalidIndices(
        orderedElements.map((x) => ({ ...x })),
      );

      validateFractionalIndices(elements, {
        // throw in dev & test only, to remain functional on `DEBUG_FRACTIONAL_INDICES`
        shouldThrow: isTestEnv() || isDevEnv(),
        includeBoundTextValidation: true,
        reconciliationContext: {
          localElements,
          remoteElements,
        },
      });
    }
  },
  1000 * 60,
  { leading: true, trailing: false },
);

export const reconcileElements = (
  localElements: readonly OrderedExcalidrawElement[],
  remoteElements: readonl
... [6192 more characters]
````
</details>

**13. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/data/LocalData.ts | sed -n 90,200p; cat excalidraw-app/data/tabSync.ts; cat .env.development; grep -n "" vercel.json | head -90; python3 -I - <<'E'
import json
d=json.load(open('packages/excalidraw/locales/en.json'))
for s in ['alerts','errors','roomDialog','shareDialog','exportDialog','overwriteConfirm']:
  for k,v in d[s].items():
    if any(w in k.lower() for w in ['collab','room','link','share','desc','import','url','encrypt','decrypt','button','title','filetoobig','clipboard','shareable','empty']): print(s,k,v if isinstance(v,str) else v)
E
````
<details><summary>result, 11384 chars</summary>

````
    localStorage.setItem(
      STORAGE_KEYS.LOCAL_STORAGE_ELEMENTS,
      JSON.stringify(getNonDeletedElements(elements)),
    );
    localStorage.setItem(
      STORAGE_KEYS.LOCAL_STORAGE_APP_STATE,
      JSON.stringify(_appState),
    );
    updateBrowserStateVersion(STORAGE_KEYS.VERSION_DATA_STATE);
    if (localStorageQuotaExceeded) {
      appJotaiStore.set(localStorageQuotaExceededAtom, false);
    }
  } catch (error: any) {
    // Unable to access window.localStorage
    console.error(error);
    if (isQuotaExceededError(error) && !localStorageQuotaExceeded) {
      appJotaiStore.set(localStorageQuotaExceededAtom, true);
    }
  }
};

const isQuotaExceededError = (error: any) => {
  return (
    error instanceof DOMException &&
    (error.name === "QuotaExceededError" ||
      error.name === "NS_ERROR_DOM_QUOTA_REACHED" ||
      error.name === "QUOTA_EXCEEDED_ERR" ||
      error.code === 22 ||
      error.code === 1014)
  );
};

type SavingLockTypes = "collaboration";

export class LocalData {
  private static _save = debounce(
    async (
      elements: readonly ExcalidrawElement[],
      appState: AppState,
      files: BinaryFiles,
      onFilesSaved: () => void,
    ) => {
      saveDataStateToLocalStorage(elements, appState);

      await this.fileStorage.saveFiles({
        elements,
        files,
      });
      onFilesSaved();
    },
    SAVE_TO_LOCAL_STORAGE_TIMEOUT,
  );

  /** Saves DataState, including files. Bails if saving is paused */
  static save = (
    elements: readonly ExcalidrawElement[],
    appState: AppState,
    files: BinaryFiles,
    onFilesSaved: () => void,
  ) => {
    // we need to make the `isSavePaused` check synchronously (undebounced)
    if (!this.isSavePaused()) {
      this._save(elements, appState, files, onFilesSaved);
    }
  };

  static flushSave = () => {
    this._save.flush();
  };

  private static locker = new Locker<SavingLockTypes>();

  static pauseSave = (lockType: SavingLockTypes) => {
    this.locker.lock(lockType);
  };

  static resumeSave = (lockType: SavingLockTypes) => {
    this.locker.unlock(lockType);
  };

  static isSavePaused = () => {
    return document.hidden || this.locker.isLocked();
  };

  // ---------------------------------------------------------------------------

  static fileStorage = new LocalFileManager({
    onFileStatusChange: FileStatusStore.updateStatuses.bind(FileStatusStore),
    getFiles(ids) {
      return getMany(ids, filesStore).then(
        async (filesDa
... [8884 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw; grep -rn "onExportToBackend" $P/components/*.tsx | head; cat $P/components/JSONExportDialog.tsx | sed -n 40,200p; cat $P/components/ShareableLinkDialog.tsx | sed -n 20,120p; cat $P/components/live-collaboration/LiveCollaborationTrigger.tsx
````
<details><summary>result, 6455 chars</summary>

````
packages/excalidraw/components/JSONExportDialog.tsx:48:  const { onExportToBackend } = exportOpts;
packages/excalidraw/components/JSONExportDialog.tsx:73:        {onExportToBackend && (
packages/excalidraw/components/JSONExportDialog.tsx:87:                  await onExportToBackend(elements, appState, files);
  setAppState: React.Component<any, UIAppState>["setState"];
  files: BinaryFiles;
  elements: readonly NonDeletedExcalidrawElement[];
  actionManager: ActionManager;
  onCloseRequest: () => void;
  exportOpts: ExportOpts;
  canvas: HTMLCanvasElement;
}) => {
  const { onExportToBackend } = exportOpts;
  return (
    <div className="ExportDialog ExportDialog--json">
      <div className="ExportDialog-cards">
        {exportOpts.saveFileToDisk && (
          <Card color="lime">
            <div className="Card-icon">{exportToFileIcon}</div>
            <h2>{t("exportDialog.disk_title")}</h2>
            <div className="Card-details">
              {t("exportDialog.disk_details")}
              {!nativeFileSystemSupported &&
                actionManager.renderAction("changeProjectName")}
            </div>
            <IconButton
              className="Card-button"
              type="button"
              title={t("exportDialog.disk_button")}
              aria-label={t("exportDialog.disk_button")}
              showAriaLabel={true}
              onClick={() => {
                actionManager.executeAction(actionSaveFileToDisk, "ui");
              }}
            />
          </Card>
        )}
        {onExportToBackend && (
          <Card color="pink">
            <div className="Card-icon">{LinkIcon}</div>
            <h2>{t("exportDialog.link_title")}</h2>
            <div className="Card-details">{t("exportDialog.link_details")}</div>
            <IconButton
              className="Card-button"
              type="button"
              title={t("exportDialog.link_button")}
              aria-label={t("exportDialog.link_button")}
              showAriaLabel={true}
              onClick={async () => {
                try {
                  trackEvent("export", "link", `ui (${getFrame()})`);
                  await onExportToBackend(elements, appState, files);
                  onCloseRequest();
                } catch (error: any) {
                  setAppState({ errorMessage: error.message });
                }
              }}
            />
          </Card>
        )}
        {exportOpts.renderCustomUI &&
          exportOpts.renderCustom
... [3955 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/excalidraw-app/tests; grep -hn "^\s*\(it\|test\|describe\)(" *.ts* | sed 's/^\([0-9]*\):\s*/\1 /' | head -150
````
<details><summary>result, 9846 chars</summary>

````
31 describe("Test LanguageList", () => {
32 it("rerenders UI on language change", async () => {
9 describe("Test MobileMenu", () => {
30 it("should set editor interface correctly", () => {
34 it("should initialize with welcome screen and hide once user interacts", async () => {
6 describe("app routes", () => {
7 it("should each have a rewrite to the app in vercel.json, and vice versa", () => {
79 describe("collaboration", () => {
80 it("should emit two ephemeral increments even though updates get batched", async () => {
153 it("should allow to undo / redo even on force-deleted elements", async () => {
143 describe("collaboration when someone joins", () => {
149 it("sends the scene to them, not to the room", async () => {
173 it("doesn't take what they got for what the room has", async () => {
211 it("sends the scene to the room when the server doesn't say who joined", async () => {
233 describe("collaboration when someone joins a room of several members", () => {
239 it("tells the room that it sends the scene, before it does", async () => {
255 it("sends the scene at once when the others joined after it", async () => {
278 it("waits for a member that was there before it, and sends the scene when that one doesn't", async () => {
296 it("doesn't send the scene when a member before it says it did", async () => {
311 it("doesn't send the scene to a user that said it has it", async () => {
327 it("ignores an answer that names no user", async () => {
342 describe("collaboration when this client joins", () => {
348 it("joins at once the first time, and tells the room nothing", async () => {
364 it("tells the room it has the scene when its connection comes back, before it joins", async () => {
384 it("is the newest member of the room once its connection came back", async () => {
136 describe("collaboration after leaving a room", () => {
145 it("ignores a scene update it was still decrypting", async () => {
172 it("ignores a pointer update it was still decrypting", async () => {
209 it("sends nothing of it to the next room", async () => {
241 it("still sends pointer updates to the room it is in", async () => {
302 describe("collaboration message formats", () => {
312 describe("joining a room", () => {
313 it("asks for the second format from a server that relays it", async () => {
319 it("asks for the second format from a server that relays newer ones too", async () => {
366 it("goes back to the first format on a server that only relays that", async () => {
388 desc
... [7346 more characters]
````
</details>

**16. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rn "userToFollow\|followedBy\|onUserFollow" components/UserList.tsx components/App.tsx actions/actionNavigate.tsx | head -40; sed -n 1,200p components/UserList.tsx | grep -n "isBeingFollowed\|FIRST_N\|MAX\|slice\|filter\|search\|SHOW" ; grep -rn "isCurrentUser\|userState\|username\|IDLE\|AWAY\|selectedElementIds" renderer/interactiveScene.ts clients.ts | head -40; grep -rn "isCollaborating" components/App.tsx actions/*.ts* | head -30; grep -rn "FOLLOW\|unfollow\|UNFOLLOW\|maybeUnfollow" components/App.tsx | head
````
<details><summary>result, 2374 chars</summary>

````
components/UserList.tsx:122:  userToFollow: SocketId | null;
components/UserList.tsx:144:    userToFollow,
components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
components/App.tsx:4871:    this.props.onUserFollow?.(payload);
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
actions/actionNavigate.tsx:45:      userToFollow: {
26:  isBeingFollowed: boolean;
29:const DEFAULT_MAX_AVATARS = 4;
30:const SHOW_COLLABORATORS_FILTER_AT = 8;
78:  isBeingFollowed,
85:  isBeingFollowed: boolean;
91:    isBeingFollowed,
160:    ).filter((collaborator) => collaborator.username?.trim());
162:    const otherCollaborators = collaboratorsArray.filter(
166:    const [searchTerm, setSearchTerm] = React.useState("");
167:    const filteredCollaborators = collaboratorsArray.filter((collaborator) =>
168:      collaborator.username?.toLowerCase().includes(searchTerm.toLowerCase()),
clients.ts:140:    const userState = collaborator.userState;
clients.ts:143:      userState === UserIdleState.IDLE ||
clients.ts:144:      userState === UserIdleState.AWAY;
clients.ts:223:    const username = collaborator.username || "";
clients.ts:225:    if (!isOutOfBounds && username) {
clients.ts:232:      const measure = context.measureText(username);
clients.ts:261:        username,
components/App.tsx:2455:                            isCollaborating={this.props.isCollaborating}
4866:  /** emits a follow/unfollow intent to the host (which owns the
4874:  /** emits an UNFOLLOW intent if currently following someone — use on
4881:        action: "UNFOLLOW",
````
</details>

I'm still reading the sharing and live-collaboration code. Next are the collaborator list, follow mode and the remaining helpers, then I write the spec.


**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 125,200p components/UserList.tsx; sed -n 25,80p actions/actionNavigate.tsx; sed -n 135,275p clients.ts; sed -n 4860,4890p components/App.tsx; grep -n "maybeUnfollowRemoteUser" components/App.tsx | head; grep -rn "collaborators" components/laserTrails* laserTrails.ts animatedTrail.ts 2>/dev/null | head -5; grep -rn "isCollaborating\b" --include=*.ts* . ../element/src | grep -v test | grep -v "components/App.tsx\|LiveColl\|types.ts" | head -20
````
<details><summary>result, 10210 chars</summary>

````
    | ((isMobile: boolean) => React.ReactNode);
};

const collaboratorComparatorKeys = [
  "avatarUrl",
  "id",
  "socketId",
  "username",
  "isInCall",
  "isSpeaking",
  "isMuted",
  "isCurrentUser",
] as const;

export const UserList = React.memo(
  ({
    className,
    mobile,
    collaborators,
    userToFollow,
    currentUserControls,
  }: UserListProps) => {
    const actionManager = useExcalidrawActionManager();

    const resolvedCurrentUserControls =
      typeof currentUserControls === "function"
        ? currentUserControls(!!mobile)
        : currentUserControls;

    const collaboratorsArray = Array.from(
      collaborators,
      ([socketId, collaborator]) => ({
        ...collaborator,
        socketId,
      }),
    ).filter((collaborator) => collaborator.username?.trim());
    const currentUser = collaboratorsArray.find((c) => c.isCurrentUser);
    const otherCollaborators = collaboratorsArray.filter(
      (c) => !c.isCurrentUser,
    );

    const [searchTerm, setSearchTerm] = React.useState("");
    const filteredCollaborators = collaboratorsArray.filter((collaborator) =>
      collaborator.username?.toLowerCase().includes(searchTerm.toLowerCase()),
    );

    const userListWrapper = React.useRef<HTMLDivElement | null>(null);

    useLayoutEffect(() => {
      if (userListWrapper.current) {
        const ownerWindow = userListWrapper.current.ownerDocument.defaultView;
        const updateWrapperWidth = (width: number) => {
          setWrapperWidth(width);
        };

        updateWrapperWidth(userListWrapper.current.clientWidth);

        if (!ownerWindow || typeof ownerWindow.ResizeObserver !== "function") {
          return;
        }

        const resizeObserver = new ownerWindow.ResizeObserver((entries) => {
          // rendered right away (the observer runs before the frame is
          // painted) — otherwise the list is painted with the avatars that
          // fit its previous width, for a frame
          flushSync(() => {
            for (const entry of entries) {
              const { width } = entry.contentRect;
              updateWrapperWidth(width);
            }
          });
        });

        resizeObserver.observe(userListWrapper.current);

        return () => {
  trackEvent: { category: "collab" },
  perform: (_elements, appState, collaborator, app) => {
    invariant(
      collaborator,
      "actionGoToCollaborator: collaborator should be defined when actionGoToCollaborator is called",
    );

    if 
... [7710 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw/excalidraw-app; grep -n "" ../packages/excalidraw/appState.ts | sed -n '/clearAppStateForDatabase\|_clearAppStateForStorage/,+25p' | head -50; sed -n 1,80p data/LocalData.ts; sed -n 200,290p data/LocalData.ts; grep -n "throttleCollabUpdate" -r ../packages/excalidraw --include=*.ts | head -3; grep -rn "json=\|#room\|room=" App.tsx index.tsx vite.config.mts components | head; grep -n "compressData = \|encryptData\b\|deflate" ../packages/excalidraw/data/encode.ts | head; grep -n "AES\|length: \|ENCRYPTION_KEY_BITS" -r ../packages/excalidraw/data/encryption.ts ../packages/common/src/constants.ts | head
````
<details><summary>result, 8157 chars</summary>

````
358:const _clearAppStateForStorage = <
359:  ExportType extends "export" | "browser" | "server",
360:>(
361:  appState: Partial<AppState>,
362:  exportType: ExportType,
363:) => {
364:  type ExportableKeys = {
365:    [K in keyof typeof APP_STATE_STORAGE_CONF]: typeof APP_STATE_STORAGE_CONF[K][ExportType] extends true
366:      ? K
367:      : never;
368:  }[keyof typeof APP_STATE_STORAGE_CONF];
369:  const stateForExport = {} as { [K in ExportableKeys]?: typeof appState[K] };
370:  for (const key of Object.keys(appState) as (keyof typeof appState)[]) {
371:    const propConfig = APP_STATE_STORAGE_CONF[key];
372:    if (propConfig?.[exportType]) {
373:      const nextValue = appState[key];
374:
375:      // https://github.com/microsoft/TypeScript/issues/31445
376:      (stateForExport as any)[key] = nextValue;
377:    }
378:  }
379:  return stateForExport;
380:};
381:
382:export const clearAppStateForLocalStorage = (appState: Partial<AppState>) => {
383:  return _clearAppStateForStorage(appState, "browser");
387:  return _clearAppStateForStorage(appState, "export");
388:};
389:
390:export const clearAppStateForDatabase = (appState: Partial<AppState>) => {
391:  return _clearAppStateForStorage(appState, "server");
392:};
393:
394:export const isEraserActive = ({
395:  activeTool,
396:}: {
397:  activeTool: AppState["activeTool"];
398:}) => activeTool.type === "eraser";
399:
400:export const isHandToolActive = ({
401:  activeTool,
402:}: {
403:  activeTool: AppState["activeTool"];
404:}) => {
405:  return activeTool.type === "hand";
406:};
407:
408:/**
409: * The device the wheel mappings follow for the given preference.
410: *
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
import type { ImportedDataState } from "@excal
... [5657 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/sentry.ts; grep -n "requestUnfollow" packages/excalidraw/components/*.tsx packages/excalidraw/actions/*.tsx | head -20; grep -n "alert--warning\|\.alert\b\|&--warning\|alertalert" -r excalidraw-app/*.scss excalidraw-app/*.tsx packages/excalidraw/css/*.scss | head; grep -n -B3 -A8 "<JSONExportDialog" packages/excalidraw/components/LayerUI.tsx; grep -n "trackEvent = \|location\|hash" packages/excalidraw/analytics.ts; grep -n "location.hash\|script\|simpleanalytics\|fathom" excalidraw-app/index.html excalidraw-app/index.tsx excalidraw-app/components/TopErrorBoundary.tsx | head -20
````
<details><summary>result, 5597 chars</summary>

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
              
... [3097 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw; sed -n 225,235p packages/excalidraw/components/LayerUI.tsx; sed -n 7700,7715p packages/excalidraw/components/App.tsx; sed -n 12,60p packages/excalidraw/analytics.ts; sed -n 101,135p excalidraw-app/index.html; sed -n 219,245p excalidraw-app/index.html; sed -n 50,90p excalidraw-app/index.scss; which lychee markdownlint-cli2; ls ~/.gitconfig; git config user.name; git config user.email
````
<details><summary>result, 4420 chars</summary>

````
  const TunnelsJotaiProvider = tunnels.tunnelsJotai.Provider;

  const [eyeDropperState, setEyeDropperState] = useAtom(activeEyeDropperAtom);

  const renderJSONExportDialog = () => {
    if (!UIOptions.canvasActions.export) {
      return null;
    }

    return (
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
export const trackEvent = (
  category: string,
  action: string,
  label?: string,
  value?: number,
) => {
  try {
    if (
      typeof window === "undefined" ||
      import.meta.env.VITE_WORKER_ID ||
      import.meta.env.VITE_APP_ENABLE_TRACKING !== "true"
    ) {
      return;
    }

    if (!ALLOWED_CATEGORIES_TO_TRACK.has(category)) {
      return;
    }

    if (isDevEnv()) {
      // comment out to debug in dev
      return;
    }

    if (!import.meta.env.PROD) {
      console.info("trackEvent", { category, action, label, value });
    }

    if (window.sa_event) {
      window.sa_event(action, {
        category,
        label,
        value,
      });
    }
  } catch (error) {
    console.error("error during analytics", error);
  }
};
    <script>
      // Redirect Excalidraw+ users which have auto-redirect enabled.
      //
      // Redirect only the bare root path, so link/room/library urls are not
      // redirected.
      //
      // Putting into index.html for best performance (can't redirect on server
      // due to location.hash checks).
      if (
        window.location.pathname === "/" &&
        !window.location.hash &&
        !window.location.search &&
        // if its present redirect
        document.cookie.includes("excplus-autoredirect=true")
      ) {
        window.location.href = "https://app.excalidraw.com";
      }
    </script>

    <!-- Following placeholder is replaced during the build step -->
    <!-- PLACEHOLDER:EXCALIDRAW_APP_FONTS -->

    <!-- Register Assistant as the UI font, before the scene inits -->
    <link
      rel="stylesheet"
      href="../packages/excalidraw/fonts/fonts.css"
 
... [1920 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "actionClearCanvas\|actionLoadScene\|clearCanvas\|isCollaborating" components/CommandPalette/CommandPalette.tsx components/main-menu/DefaultItems.tsx actions/actionCanvas.tsx | head -20; sed -n 370,420p components/main-menu/DefaultItems.tsx; grep -n "actionLoadScene = \|perform\b" actions/actionExport.tsx | tail -8
````
<details><summary>result, 3181 chars</summary>

````
components/CommandPalette/CommandPalette.tsx:19:  actionClearCanvas,
components/CommandPalette/CommandPalette.tsx:450:          id: actionClearCanvas.name,
components/CommandPalette/CommandPalette.tsx:451:          label: getActionLabel(actionClearCanvas),
components/CommandPalette/CommandPalette.tsx:452:          icon: getActionIcon(actionClearCanvas),
components/CommandPalette/CommandPalette.tsx:454:            actionClearCanvas.name as ShortcutName,
components/CommandPalette/CommandPalette.tsx:460:            editorJotaiStore.set(activeConfirmDialogAtom, "clearCanvas");
components/main-menu/DefaultItems.tsx:8:  actionClearCanvas,
components/main-menu/DefaultItems.tsx:9:  actionLoadScene,
components/main-menu/DefaultItems.tsx:73:  if (!actionManager.isActionEnabled(actionLoadScene)) {
components/main-menu/DefaultItems.tsx:80:      onSelect={() => actionManager.executeAction(actionLoadScene)}
components/main-menu/DefaultItems.tsx:196:  if (!actionManager.isActionEnabled(actionClearCanvas)) {
components/main-menu/DefaultItems.tsx:203:      onSelect={() => setActiveConfirmDialog("clearCanvas")}
components/main-menu/DefaultItems.tsx:384:  isCollaborating,
components/main-menu/DefaultItems.tsx:387:  isCollaborating: boolean;
components/main-menu/DefaultItems.tsx:395:        "active-collab": isCollaborating,
actions/actionCanvas.tsx:84:export const actionClearCanvas = register({
actions/actionCanvas.tsx:85:  name: "clearCanvas",
actions/actionCanvas.tsx:86:  label: "labels.clearCanvas",
actions/actionCanvas.tsx:91:      !!app.props.UIOptions.canvasActions.clearCanvas &&
      <DropdownMenuItemLink
        icon={DiscordIcon}
        href="https://discord.gg/UexuTaE"
        aria-label="Discord"
      >
        {t("labels.discordChat")}
      </DropdownMenuItemLink>
    </>
  );
};
Socials.displayName = "Socials";

export const LiveCollaborationTrigger = ({
  onSelect,
  isCollaborating,
}: {
  onSelect: () => void;
  isCollaborating: boolean;
}) => {
  const { t } = useI18n();
  return (
    <DropdownMenuItem
      data-testid="collab-button"
      icon={usersIcon}
      className={clsx({
        "active-collab": isCollaborating,
      })}
      onSelect={onSelect}
    >
      {t("labels.liveCollaboration")}
    </DropdownMenuItem>
  );
};

LiveCollaborationTrigger.displayName = "LiveCollaborationTrigger";

const PreferencesToggleToolLockItem = () => {
  const { t } = useI18n();
  const app = useApp();
  const appState = useUIAppState();

  return (
    <Dropdo
... [681 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 84,115p actions/actionCanvas.tsx; grep -n "onboarding\|ClearCanvas" components/ActiveConfirmDialog.tsx | head
````
<details><summary>result, 1230 chars</summary>

````
export const actionClearCanvas = register({
  name: "clearCanvas",
  label: "labels.clearCanvas",
  icon: TrashIcon,
  trackEvent: { category: "canvas" },
  predicate: (elements, appState, props, app) => {
    return (
      !!app.props.UIOptions.canvasActions.clearCanvas &&
      !appState.viewModeEnabled &&
      appState.openDialog?.name !== "elementLinkSelector"
    );
  },
  perform: (elements, appState, _, app) => {
    app.imageCache.clear();
    return {
      elements: elements.map((element) =>
        newElementWith(element, { isDeleted: true }),
      ),
      appState: {
        ...getDefaultAppState(app.ownerWindow),
        files: {},
        theme: appState.theme,
        penMode: appState.penMode,
        penDetected: appState.penDetected,
        exportBackground: appState.exportBackground,
        exportEmbedScene: appState.exportEmbedScene,
        gridSize: appState.gridSize,
        gridStep: appState.gridStep,
        gridModeEnabled: appState.gridModeEnabled,
        stats: appState.stats,
        colorTopPicks: appState.colorTopPicks,
        fontTopPicks: appState.fontTopPicks,
1:import { actionClearCanvas } from "../actions";
24:          actionManager.executeAction(actionClearCanvas);
````
</details>

**23. Bash** 
````
cd /work/excalidraw; grep -rn "cannotResolveCollabServer" --include=*.ts* excalidraw-app packages | head; git checkout -q -b spec; mkdir -p docs/spec ci .github/workflows
cp /work/ursus/template/docs/spec/README.md docs/spec/; cp /work/ursus/template/ci/check-spec.sh /work/ursus/template/ci/spec.markdownlint.json /work/ursus/template/ci/github-workflow.yml ci/; cp ci/github-workflow.yml .github/workflows/spec.yml
line='Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.'
for f in CLAUDE.md AGENTS.md; do printf '\n%s\n' "$line" >> $f; done
git add docs/spec/README.md ci .github/workflows/spec.yml CLAUDE.md AGENTS.md
git commit -qm "Set up ursus: spec instructions and spec check

Spec: none (setup)
mkdir -p docs/spec/product/{collaboration,share-links} docs/spec/technical

cat > docs/spec/product/general.md <<'E'
# Sharing a drawing

This covers the web app: live sessions and shareable links.

## Rules

### What is shared can only be read with its link

Drawings and images are encrypted in the browser before they are sent or stored.
The key is part of the link and is never sent to a server, so the servers can't read what is shared.
Anyone who has the whole link can read it.
There are no accounts and no further access control.

### What was shared stays stored

The app offers no way to delete a shared link or the stored drawing of a session, and sets no date on which they expire.
Ending a session doesn't delete anything.

### An image can be shared up to 4 MiB

A larger image is not uploaded, neither in a session nor for a link.
E

cat > docs/spec/product/collaboration/session.md <<'E'
# Live session

## Goals

- As somebody who is drawing, I want others to work on the same drawing at the same time by sending them a link, so that we can think it through together without setting anything up.

## Rules

### Anyone can start a session from their current drawing

Starting a session makes a new room and a link to it, shown also as a QR code, and puts the link into the address bar.
The drawing on the canvas becomes the drawing of the room.
What was deleted before the session started is not sent.

### There is no live collaboration inside another site's frame

Without a network connection it isn't offered either, except to somebody who is already in a session.

### Opening a room link joins the room

Nothing is asked, also if the person has a drawing of their own in this browser.
The canvas shows the room's drawing instead, and their own drawing stays stored untouched.
The room's drawing comes from somebody in the room, or from the server if nobody is there or nobody sends it.

### Everyone in a room has the same rights

Everyone can change and delete everything, and pass the link on.
There is no owner, nobody can be removed, and a link can't be withdrawn.

### Elements and images are shared, the rest stays each person
... [9915 more characters]
````
<details><summary>result (error), 239 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The spec is drafted and the check reports only the open questions. Now I'm testing twenty of its most specific sentences against the code, trying to disprove them.


**24. Bash** 
````
cd /work/excalidraw; A=excalidraw-app; P=packages/excalidraw
echo ---resize; grep -n "MAX_ALLOWED_FILE_BYTES\|resizeImageFile\|DEFAULT_MAX_IMAGE_WIDTH" $P/components/App.tsx packages/common/src/constants.ts
echo ---bg; grep -n "exportBackground" $P/appState.ts $A/App.tsx $A/data/index.ts
echo ---laser; grep -n "isCollaborating" -B4 -A4 $P/components/Toolbar.tsx | head -30
echo ---selection; grep -n "selectedElementIds\|remoteSelectedElementIds" $P/renderer/interactiveScene.ts $P/components/canvases/InteractiveCanvas.tsx | head
echo ---userlist; sed -n 200,260p $P/components/UserList.tsx; grep -n "UserList" -B3 $P/components/LayerUI.tsx $P/components/MobileMenu.tsx | head -30
echo ---close; grep -n "userToFollow\|onClose" $P/components/ViewportStatusFrame.tsx 2>/dev/null | head; grep -rn "viewportStatusFrame" $P/components/LayerUI.tsx $P/components/App.tsx | head -4
echo ---url; grep -n "url=" $A/App.tsx; grep -n "invalidSceneUrl" $A/App.tsx
echo ---quota; grep -n "maxAge\|expire\|ttl\|delete" $A/data/firebase.ts firebase-project/*.json
````
<details><summary>result, 6382 chars</summary>

````
---resize
packages/excalidraw/components/App.tsx:296:  resizeImageFile,
packages/excalidraw/components/App.tsx:10565:        imageFile = await resizeImageFile(imageFile, {
---bg
packages/excalidraw/appState.ts:128:    exportBackground: true,
packages/excalidraw/appState.ts:278:  exportBackground: { browser: true, export: false, server: false },
excalidraw-app/App.tsx:792:          viewBackgroundColor: appState.exportBackground
---laser
103-            bucketFillToolSelected ||
104-            // in collab we're already highlighting the laser button
105-            // outside toolbar, so let's not highlight extra-tools button
106-            // on top of it
107:            (laserToolSelected && !app.props.isCollaborating),
108-        })}
109-        onToggle={() => {
110-          setIsExtraToolsMenuOpen(!isExtraToolsMenuOpen);
111-          setAppState({ openMenu: null, openPopup: null });
--
121-          : embeddableToolSelected
122-          ? EmbedIcon
123-          : isFullStylesPanel && drawShapeToolSelected
124-          ? drawShapeToolIcon
125:          : laserToolSelected && !app.props.isCollaborating
126-          ? laserPointerToolIcon
127-          : lassoToolSelected
128-          ? LassoIcon
129-          : bucketFillToolSelected
---selection
packages/excalidraw/renderer/interactiveScene.ts:1917:        const remoteClients = renderConfig.remoteSelectedElementIds.get(
packages/excalidraw/renderer/interactiveScene.ts:2189:        renderConfig.remoteSelectedElementIds.size > 0) &&
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:161:    const remoteSelectedElementIds: InteractiveCanvasRenderConfig["remoteSelectedElementIds"] =
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:165:      if (user.selectedElementIds) {
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:166:        for (const id of Object.keys(user.selectedElementIds)) {
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:167:          if (!remoteSelectedElementIds.has(id)) {
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:168:            remoteSelectedElementIds.set(id, []);
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:170:          remoteSelectedElementIds.get(id)!.push(socketId);
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:187:        remoteSelectedElementIds,
packages/excalidraw/components/canvases/InteractiveCanvas.tsx:249:  selectedElementIds: appState.selectedElementIds,
---userlis
... [3882 more characters]
````
</details>

**25. Bash** 
````
cd /work/excalidraw; P=packages/excalidraw; grep -n "maxFileSizeBytes\|fileTooBig\|MAX_ALLOWED\|imageOptions" $P/components/App.tsx | head; grep -n "DEFAULT_UI_OPTIONS\|maxFileSizeBytes\|MAX_ALLOWED_FILE" -r packages/common/src/constants.ts $P/data/blob.ts | head; grep -n "newElement\b\|editingTextElement" $P/data/reconcile.ts; grep -n "laser" $P/components/Toolbar.tsx | head -5; grep -n "requestUnfollow" -B5 $P/actions/actionCanvas.tsx | grep -n "name:\|perform" | head; grep -n "onWheel\|handleWheel\|translateCanvas\b" $P/components/App.tsx | head -20; grep -rn "requestUnfollow\|userToFollow" $P/components/*.ts* $P/actions $P/scroll* 2>/dev/null | grep -i "scroll\|zoom\|wheel\|viewport" | head
````
<details><summary>result, 1095 chars</summary>

````
10562:      const { maxWidthOrHeight, maxFileSizeBytes } = this.props.imageOptions;
10575:      if (imageFile.size > maxFileSizeBytes) {
10577:          t("errors.fileTooBig", {
10578:            maxSize: `${Math.trunc(maxFileSizeBytes / 1024 / 1024)}MB`,
35:      local.id === localAppState.newElement?.id ||
24:  laserPointerToolIcon,
81:  const laserToolSelected = activeTool.type === "laser";
104:            // in collab we're already highlighting the laser button
107:            (laserToolSelected && !app.props.isCollaborating),
125:          : laserToolSelected && !app.props.isCollaborating
5:153-  perform: (_elements, appState, anchor, app) => {
12:206-  perform: (_elements, appState, anchor, app) => {
19:259-  perform: (_elements, appState, anchor, app) => {
26:335-  perform: (elements, appState, _, app) => {
33:378-  perform: (elements, appState, _, app) => {
40:417-  perform: (elements, appState, _, app) => {
packages/excalidraw/components/App.viewport.ts:782:    this.app.requestUnfollow();
packages/excalidraw/components/App.viewport.ts:880:    this.app.requestUnfollow();
````
</details>

**26. Bash** 
````
cd /work/excalidraw; cat > /tmp/fix.py <<'E'
import re
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b))
g='docs/spec/product/general.md'
s=open(g).read(); open(g,'w').write(s[:s.index("\n### An image can be shared")])
sub('docs/spec/product/collaboration/presence.md',"Each person's pointer is shown with their name, and so is what they have selected.\n","Each person's pointer is shown with their name, and so is what they have selected.\nA pointer outside one's view is shown faded at the edge, without the name.\n")
sub('docs/spec/product/collaboration/saving.md',"Somebody whose link has the wrong key can't overwrite","In the app, somebody whose link has the wrong key can't overwrite")
sub('docs/spec/product/collaboration/session.md',"If the new address is not a room link,","If the new address is neither a room link nor one that adds to the library,")
sub('docs/spec/product/share-links/links.md',"The canvas background is included only if the drawing is set to be exported with its background.","The canvas background is included if the drawing is set to be exported with its background, and is the default one otherwise.")
o='docs/spec/open.md'
sub(o,"# Open questions\n\n## A shareable link that can't be fetched empties the canvas","""# Open questions

## The key of a room or link may reach the error reporting

The rule says that the key is never sent to a server.
The app cuts it from the page address in error reports, but the reporting library by default also records address changes, which would include it.
This was not verified by running it.
Is the rule meant to cover error reports (then the code is to be checked and fixed)?

## A link that can't be fetched empties the canvas""")
sub(o,"""The app says that importing failed, then shows an empty canvas, which is saved over their drawing.
""","""The app says that importing failed, then shows an empty canvas, which is saved over their drawing.
A link to a drawing file elsewhere that fails does the same, even without asking first.
""")
sub(o,"## An image that fails to upload in a session","""## Images just under the size limit can't be shared

The canvas accepts images up to 4 MiB, but sharing measures them in an encoded form about a third larger.
An image of roughly 3 to 4 MiB can be added and then fails to upload; a link with it fails with only a general message.
Should every accepted image be shareable, or what limit is meant?

## An image that fails to upload in a session""")
s=open(o).read()
a=s.index("## A room link with a key of the wrong length"); b=s.index("## The offline warning")
s=s[:a]+s[b:]
a=s.index("## An emptied name"); b=s.index("## Guesses to confirm")
s=s[:a]+s[b:]
open(o,'w').write(s)
E
python3 -I /tmp/fix.py && rm /tmp/fix.py && grep -c '^## ' docs/spec/open.md && git add docs/spec && git commit -qm "Spec: first description of live sessions and shareable links

Code: none (first spec)
... [95 more characters]
````
<details><summary>result, 1534 chars</summary>

````
11
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
b91338f Spec: first description of live sessions and shareable links

Code: none (first spec)


 docs/spec/open.md                           | 70 +++++++++++++++++++++++++++++
 docs/spec/product/collaboration/changes.md  | 27 +++++++++++
 docs/spec/product/collaboration/presence.md | 23 ++++++++++
 docs/spec/product/collaboration/saving.md   | 23 ++++++++++
 docs/spec/product/collaboration/session.md  | 48 ++++++++++++++++++++
 docs/spec/product/general.md                | 17 +++++++
 docs/spec/product/share-links/links.md      | 37 +++++++++++++++
 docs/spec/technical/collaboration.md        | 31 +++++++++++++
 docs/spec/technical/general.md              | 11 +++++
 9 files changed, 287 insertions(+)
c80deca Set up ursus: spec instructions and spec check

Spec: none (setup)


 .github/workflows/spec.yml | 15 ++++++++++++++
 AGENTS.md                  |  2 ++
 CLAUDE.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 136 insertions(+)
````
</details>

The first spec is committed on `spec` in two commits (setup, then spec), not pushed; the spec check fails only because `docs/spec/open.md` has questions for you.
**Described:** live sessions and shareable links in `excalidraw-app/`, under `docs/spec/`. **Not yet:** the editor and the rest of the product.
**Look first:** by the look of the code, a link that can't be fetched leaves an empty canvas that is saved over the user's drawing.
**Also urgent:** the room key may reach error reporting (Sentry); I couldn't check the library, since dependencies aren't installed.
**Sentence check:** 5 of 20 were wrong or incomplete (image limit, off-screen pointers, wrong-key overwrite, link background, leaving by address); I fixed them or turned them into questions.
**Unsure:** the goals, some "meant or just not built" rules and some reasons are my guesses, gathered in the last question; all behaviour comes from reading code, not running the app.
**Also seen, not asked:** a wrong-length room key still looks like a running session, and clearing your name hides you from the others' list.
