# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Drawing together live and sharing by link in excalidraw-app/. Template in /work/ursus/template."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/excalidraw; git status; git log --oneline | head -5; git branch -a; ls; ls docs AGENTS.md .github/workflows; find /work/ursus/template -type f
````
<details><summary>result, 950 chars</summary>

````
On branch main
nothing to commit, working tree clean
a9e6804 Start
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
ls: cannot access 'docs': No such file or directory
AGENTS.md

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
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cat /work/excalidraw/AGENTS.md; ls -la /work/excalidraw /work/excalidraw/.claude /work/excalidraw/.claude/skills; cat /work/excalidraw/.github/workflows/lint.yml /work/excalidraw/.gitignore; cat /work/excalidraw/package.json
````
<details><summary>result, 21359 chars</summary>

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
... [18859 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app; ls -R . | grep -v node_modules | head -60; wc -l collab/*.ts* data/*.ts share/*.ts* App.tsx app_constants.ts; ls ../firebase-project
````
<details><summary>result, 1484 chars</summary>

````
.:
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

./app-language:
LanguageList.tsx
language-detector.ts
language-state.ts

./collab:
Collab.tsx
CollabError.scss
CollabError.tsx
Portal.tsx
joinAnswers.ts
reconnectPacing.ts

./components:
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

./data:
FileManager.ts
LocalData.ts
Locker.ts
TTDStorage.ts
cacheMermaidChunks.ts
fileStatusStore.ts
firebase.ts
firebaseSDK.ts
  1462 collab/Collab.tsx
    55 collab/CollabError.tsx
   666 collab/Portal.tsx
   138 collab/joinAnswers.ts
    81 collab/reconnectPacing.ts
   296 data/FileManager.ts
   284 data/LocalData.ts
    18 data/Locker.ts
    51 data/TTDStorage.ts
    42 data/cacheMermaidChunks.ts
    48 data/fileStatusStore.ts
   322 data/firebase.ts
    15 data/firebaseSDK.ts
   321 data/index.ts
   100 data/localStorage.ts
    30 data/syncable.ts
    39 data/tabSync.ts
    56 share/QRCode.tsx
   281 share/ShareDialog.tsx
     5 share/qrcode.chunk.ts
  1346 App.tsx
    72 app_constants.ts
  5728 total
firebase.json
firestore.indexes.json
firestore.rules
storage.rules
````
</details>

**5. Bash** 
````
cd /work/excalidraw; which lychee markdownlint-cli2; cat excalidraw-app/collab/Collab.tsx
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/ddee72d8-b630-4144-b2ae-3cdeed809a88/tool-results/b3kpi5n70.txt

Preview (start and end):
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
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
cd /work/excalidraw/excalidraw-app; cat collab/Portal.tsx collab/joinAnswers.ts
````
<details><summary>result, 26820 chars</summary>

````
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
  /** the selection the room was last sent in the second format */
  private toldSelection = new ToldSelection();
  /** the elements asked for a moment ago */
  private elementRequests = new ElementRequests();
  /** messages in the second format that leave together, as one frame */
  private outbox = new MessageOutbox<SocketUpdateData>((messages, volatile) => {
    const { socket } = this;
    if (socket && this.roomId) {
      return this.sendFrame(messages, volatile, this.roomId, socket);
    }
  });
  /** the previous frame, once it
... [24320 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/reconnectPacing.ts collab/CollabError.tsx share/ShareDialog.tsx share/QRCode.tsx app_constants.ts
````
<details><summary>result, 15488 chars</summary>

````
import type { Socket } from "socket.io-client";

/**
 * Reconnect delays of the collab socket. socket.io lands an attempt randomly
 * within `delay` ± `randomizationFactor`, so the open tabs don't all come
 * back to a restarted collab server at once.
 */
export const RECONNECT_PACING = {
  // first attempt within 0.5–10s, then backing off up to 30s
  visible: { delay: 5_000, randomizationFactor: 1, max: 30_000 },
  // nobody looks at a hidden tab, so it waits for the visible tabs: first
  // attempt within 28s–3min, up to 5min, and right away once shown
  hidden: { delay: 100_000, randomizationFactor: 0.8, max: 300_000 },
};

/** spreads the reconnects of tabs that are shown, or back online, together */
export const PROMPT_RECONNECT_JITTER = 2_000;

/**
 * Paces the socket's reconnects by the tab's visibility: hidden tabs wait
 * long. A tab that is shown, or whose network comes back, while it waits for
 * its next attempt reconnects right away.
 *
 * @returns stops the pacing
 */
export const paceReconnects = (socket: Socket) => {
  let reconnectTimeoutId: number | null = null;

  // `active` without `connected`: socket.io will reconnect it on its own
  const isWaitingForReconnect = () => socket.active && !socket.connected;

  // socket.io picks the delay when it schedules an attempt, so the pacing
  // has to be in place before the connection drops
  const pace = () => {
    const { delay, randomizationFactor, max } =
      RECONNECT_PACING[document.hidden ? "hidden" : "visible"];
    socket.io.reconnectionDelay(delay);
    socket.io.randomizationFactor(randomizationFactor);
    socket.io.reconnectionDelayMax(max);
  };

  // shown, online, and waiting: also when the attempt comes, as the tab may
  // have been hidden again or gone offline meanwhile
  const canReconnectNow = () =>
    !document.hidden && navigator.onLine && isWaitingForReconnect();

  const reconnectPromptly = () => {
    if (!canReconnectNow() || reconnectTimeoutId) {
      return;
    }

    reconnectTimeoutId = window.setTimeout(() => {
      reconnectTimeoutId = null;
      if (canReconnectNow()) {
        // drops the scheduled attempt and connects now
        socket.disconnect();
        socket.connect();
      }
    }, Math.random() * PROMPT_RECONNECT_JITTER);
  };

  const onVisibilityChange = () => {
    pace();
    reconnectPromptly();
  };

  pace();
  document.addEventListener("visibilitychange", onVisibilityChange);
  // a network that comes back is this device's own event,
... [12988 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/index.ts data/firebase.ts
````
<details><summary>result, 18711 chars</summary>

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
... [16211 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat App.tsx
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-excalidraw/ddee72d8-b630-4144-b2ae-3cdeed809a88/tool-results/bi1pqm2j0.txt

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

**10. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/FileManager.ts data/syncable.ts data/localStorage.ts data/tabSync.ts; cat data/LocalData.ts; cat ../firebase-project/*; cat ../.env.production ../.env.development
````
<details><summary>result, 25457 chars</summary>

````
import { CaptureUpdateAction } from "@excalidraw/excalidraw";
import { compressData } from "@excalidraw/excalidraw/data/encode";
import { newElementWith } from "@excalidraw/element";
import { isInitializedImageElement } from "@excalidraw/element";
import { t } from "@excalidraw/excalidraw/i18n";

import type {
  ExcalidrawElement,
  ExcalidrawImageElement,
  FileId,
  InitializedExcalidrawImageElement,
} from "@excalidraw/element/types";
import type {
  BinaryFileData,
  BinaryFileMetadata,
  ExcalidrawImperativeAPI,
  BinaryFiles,
} from "@excalidraw/excalidraw/types";

type FileVersion = Required<BinaryFileData>["version"];

export class FileManager {
  /** files being fetched */
  private fetchingFiles = new Map<ExcalidrawImageElement["fileId"], true>();
  private erroredFiles_fetch = new Map<
    ExcalidrawImageElement["fileId"],
    true
  >();
  /** files being saved */
  private savingFiles = new Map<
    ExcalidrawImageElement["fileId"],
    FileVersion
  >();
  /* files already saved to persistent storage */
  private savedFiles = new Map<ExcalidrawImageElement["fileId"], FileVersion>();
  private erroredFiles_save = new Map<
    ExcalidrawImageElement["fileId"],
    FileVersion
  >();

  private _getFiles;
  private _saveFiles;
  private _onFileStatusChange;

  constructor({
    getFiles,
    saveFiles,
    onFileStatusChange,
  }: {
    getFiles: (fileIds: FileId[]) => Promise<{
      loadedFiles: BinaryFileData[];
      erroredFiles: Map<FileId, true>;
    }>;
    saveFiles: (data: { addedFiles: Map<FileId, BinaryFileData> }) => Promise<{
      savedFiles: Map<FileId, BinaryFileData>;
      erroredFiles: Map<FileId, BinaryFileData>;
    }>;
    onFileStatusChange?: (
      updates: Array<[FileId, "loading" | "loaded" | "error"]>,
    ) => void;
  }) {
    this._getFiles = getFiles;
    this._saveFiles = saveFiles;
    this._onFileStatusChange = onFileStatusChange;
  }

  /**
   * returns whether file is saved/errored, or being processed
   */
  isFileTracked = (id: FileId) => {
    return (
      this.savedFiles.has(id) ||
      this.savingFiles.has(id) ||
      this.fetchingFiles.has(id) ||
      this.erroredFiles_fetch.has(id) ||
      this.erroredFiles_save.has(id)
    );
  };

  isFileSavedOrBeingSaved = (file: BinaryFileData) => {
    const fileVersion = this.getFileVersion(file);
    return (
      this.savedFiles.get(file.id) === fileVersion ||
      this.savingFiles.get(file.id) === fileVersion
    );
  };

  getFileVersion = (file: Bin
... [22957 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "limit": 480
}
````
<details><summary>result, 17233 chars</summary>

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
... [14733 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "offset": 480,
 "limit": 500
}
````
<details><summary>result, 18195 chars</summary>

````
480	     * Indicates whether to fetch files that are errored or pending and older
481	     * than 10 seconds.
482	     *
483	     * Use this as a mechanism to fetch files which may be ok but for some
484	     * reason their status was not updated correctly.
485	     */
486	    forceFetchFiles?: boolean;
487	  }) => {
488	    const unfetchedImages = opts.elements
489	      .filter((element) => {
490	        return (
491	          isInitializedImageElement(element) &&
492	          !this.fileManager.isFileTracked(element.fileId) &&
493	          !element.isDeleted &&
494	          (opts.forceFetchFiles
495	            ? element.status !== "pending" ||
496	              Date.now() - element.updated > 10000
497	            : element.status === "saved")
498	        );
499	      })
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
548	      wind
... [15695 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "offset": 980,
 "limit": 420
}
````
<details><summary>result, 15307 chars</summary>

````
980	      this.excalidrawAPI.resetScene();
981	
982	      try {
983	        const elements = await loadFromFirebase(
984	          roomLinkData.roomId,
985	          roomLinkData.roomKey,
986	          this.portal.socket,
987	        );
988	        if (elements) {
989	          this.setLastBroadcastedOrReceivedSceneVersion(
990	            getSceneVersion(elements),
991	          );
992	
993	          return {
994	            elements,
995	            scrollToContent: true,
996	          };
997	        }
998	      } catch (error: any) {
999	        // log the error and move on. other peers will sync us the scene.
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
1051	      pat
... [12807 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "offset": 150,
 "limit": 600
}
````
<details><summary>result, 21792 chars</summary>

````
150	import { ExcalidrawPlusPromoBanner } from "./components/ExcalidrawPlusPromoBanner";
151	import { AppSidebar } from "./components/AppSidebar";
152	
153	import type { CollabAPI } from "./collab/Collab";
154	
155	polyfill();
156	
157	window.EXCALIDRAW_THROTTLE_RENDER = true;
158	
159	declare global {
160	  interface BeforeInstallPromptEventChoiceResult {
161	    outcome: "accepted" | "dismissed";
162	  }
163	
164	  interface BeforeInstallPromptEvent extends Event {
165	    prompt(): Promise<void>;
166	    userChoice: Promise<BeforeInstallPromptEventChoiceResult>;
167	  }
168	
169	  interface WindowEventMap {
170	    beforeinstallprompt: BeforeInstallPromptEvent;
171	  }
172	}
173	
174	let pwaEvent: BeforeInstallPromptEvent | null = null;
175	
176	// Adding a listener outside of the component as it may (?) need to be
177	// subscribed early to catch the event.
178	//
179	// Also note that it will fire only if certain heuristics are met (user has
180	// used the app for some time, etc.)
181	window.addEventListener(
182	  "beforeinstallprompt",
183	  (event: BeforeInstallPromptEvent) => {
184	    // prevent Chrome <= 67 from automatically showing the prompt
185	    event.preventDefault();
186	    // cache for later use
187	    pwaEvent = event;
188	  },
189	);
190	
191	let isSelfEmbedding = false;
192	
193	if (window.self !== window.top) {
194	  try {
195	    const parentUrl = new URL(document.referrer);
196	    const currentUrl = new URL(window.location.href);
197	    if (parentUrl.origin === currentUrl.origin) {
198	      isSelfEmbedding = true;
199	    }
200	  } catch (error) {
201	    // ignore
202	  }
203	}
204	
205	const shareableLinkConfirmDialog = {
206	  title: t("overwriteConfirm.modal.shareableLink.title"),
207	  description: (
208	    <Trans
209	      i18nKey="overwriteConfirm.modal.shareableLink.description"
210	      bold={(text) => <strong>{text}</strong>}
211	      br={() => <br />}
212	    />
213	  ),
214	  actionLabel: t("overwriteConfirm.modal.shareableLink.button"),
215	  color: "danger",
216	} as const;
217	
218	const initializeScene = async (opts: {
219	  collabAPI: CollabAPI | null;
220	  excalidrawAPI: ExcalidrawImperativeAPI;
221	}): Promise<
222	  { scene: ExcalidrawInitialDataState | null } & (
223	    | { isExternalScene: true; id: string; key: string }
224	    | { isExternalScene: false; id?: null; key?: null }
225	  )
226	> => {
227	  const searchParams = new URLSearchParams(window.location.search);
228	  const id = searchParams
... [19292 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "offset": 750,
 "limit": 350
}
````
<details><summary>result, 12151 chars</summary>

````
750	              }
751	              return element;
752	            });
753	
754	          if (didChange) {
755	            excalidrawAPI.updateScene({
756	              elements,
757	              captureUpdate: CaptureUpdateAction.NEVER,
758	            });
759	          }
760	        }
761	      });
762	    }
763	
764	    // Render the debug scene if the debug canvas is available
765	    if (debugCanvasRef.current && excalidrawAPI) {
766	      debugRenderer(
767	        debugCanvasRef.current,
768	        appState,
769	        elements,
770	        window.devicePixelRatio,
771	      );
772	    }
773	  };
774	
775	  const [latestShareableLink, setLatestShareableLink] = useState<string | null>(
776	    null,
777	  );
778	
779	  const onExportToBackend = async (
780	    exportedElements: readonly NonDeletedExcalidrawElement[],
781	    appState: Partial<AppState>,
782	    files: BinaryFiles,
783	  ) => {
784	    if (exportedElements.length === 0) {
785	      throw new Error(t("alerts.cannotExportEmptyCanvas"));
786	    }
787	    try {
788	      const { url, errorMessage } = await exportToBackend(
789	        exportedElements,
790	        {
791	          ...appState,
792	          viewBackgroundColor: appState.exportBackground
793	            ? appState.viewBackgroundColor
794	            : getDefaultAppState().viewBackgroundColor,
795	        },
796	        files,
797	      );
798	
799	      if (errorMessage) {
800	        throw new Error(errorMessage);
801	      }
802	
803	      if (url) {
804	        setLatestShareableLink(url);
805	      }
806	    } catch (error: any) {
807	      if (error.name !== "AbortError") {
808	        const { width, height } = appState;
809	        console.error(error, {
810	          width,
811	          height,
812	          devicePixelRatio: window.devicePixelRatio,
813	        });
814	        throw new Error(error.message);
815	      }
816	    }
817	  };
818	
819	  const renderCustomStats = (
820	    elements: readonly NonDeletedExcalidrawElement[],
821	    appState: UIAppState,
822	  ) => {
823	    return (
824	      <CustomStats
825	        setToast={(message) => excalidrawAPI!.setToast({ message })}
826	        appState={appState}
827	        elements={elements}
828	      />
829	    );
830	  };
831	
832	  const isOffline = useAtomValue(isOfflineAtom);
833	  const isCollabAvailable =
834	    !isCollabDisabled && (!isOffline || isCollaborating);
835	
836	  useEffect(() => {
837	    if (!isCollabAvailable) {
838	      setSh
... [9651 more characters]
````
</details>

**16. Bash** 
````
cd /work/excalidraw; ls excalidraw-app/tests packages/excalidraw/tests packages/excalidraw/data; grep -rlE "collab|share" excalidraw-app/tests packages/excalidraw/data dev-docs/docs 2>/dev/null | head -20; python3 - <<'E'
import json
d=json.load(open('packages/excalidraw/locales/en.json'))
for k in ["roomDialog","exportDialog","shareDialog","alerts","errors","labels"]:
    for kk,v in d.get(k,{}).items():
        if k in("roomDialog","shareDialog") or any(s in (kk+v).lower() for s in ["collab","link","room","share","too big","overrid","sav","encrypt","scene"]):
            print(k,kk,"=",v)
E
````
<details><summary>result (error), 6878 chars</summary>

````
Exit code 1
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

packages/excalidraw/data:
EditorLocalStorage.ts
ai
arrayBuffer.ts
blob.ts
encode.ts
encryption.ts
filesystem.ts
image.ts
index.ts
json.ts
library.test.ts
library.ts
reconcile.ts
resave.ts
restore.ts
types.ts
validate.ts

packages/excalidraw/tests:
App.test.tsx
MermaidToExcalidraw.test.tsx
__snapshots__
actionStyles.test.tsx
animation.test.ts
appState.test.tsx
appStateHooks.test.tsx
arrowBinding.test.tsx
arrowEndpointTextBinding.test.tsx
bucketFill.test.tsx
charts.test.tsx
clients.test.ts
clipboard.test.tsx
collabMessageFormat.test.ts
collaboratorPointers.test.tsx
colorInput.test.tsx
colorPickerHotkeys.test.ts
colorTargets.test.ts
colorTopPicks.test.ts
commandPalette.test.tsx
contextmenu.test.tsx
convertElementType.binding.test.tsx
convertElementType.test.tsx
created.test.tsx
crossDocument.test.tsx
cursorHint.test.tsx
data
dragCreate.test.tsx
drawShape.test.tsx
element
elementLocking.test.tsx
ellipseArc.test.tsx
embeddable.test.tsx
excalidraw.test.tsx
export.test.tsx
eyeDropper.test.tsx
fileDrop.test.tsx
filesystem.test.ts
fitToContent.test.tsx
fixtures
flip.test.tsx
fontTopPicks.test.ts
fonts.test.ts
freedrawMode.test.tsx
googleFonts.test.ts
helpers
history
history.test.tsx
hostAbstraction.test.tsx
image.test.tsx
interactivity.test.tsx
laser.test.tsx
lasso.test.tsx
library.test.tsx
matchers.ts
minimap.test.tsx
move.test.tsx
multiPointCreate.test.tsx
onDuplicate.test.tsx
packages
pan.test.tsx
pixelSnap.test.tsx
pointerBatcher.test.ts
queries
regressionTests.test.tsx
remoteCursors.test.ts
remoteSelection.test.tsx
remoteTransforms.test.ts
remoteTransformsScene.test.tsx
renderCaches.test.ts
renderEnvironmentLabels.test.tsx
renderOverrides.test.tsx
rotate.test.tsx
scene
scroll.test.tsx
scrollConstraints.test.tsx
search.test.tsx
selection.test.tsx
shortcuts.test.tsx
stickyNotes.test.tsx
test-utils.ts
testState.ts
tool.test.tsx
toolDrag.test.tsx
tooltip.test.tsx
viewMode.test.tsx
viewport.test.ts
wheel.test.tsx
wrap.test.tsx
zoomMenu.test.tsx
excalidraw-app/tests/collab.test.tsx
excalidraw-app/tests/joinAnswers.test.ts
excalidraw-app/tests/collabUnmount.test.tsx
excalidraw-app/tests/firebase.test.ts
excalidraw-app/tests/collabPointers.test.t
... [4378 more characters]
````
</details>

I'm still reading the code for live collaboration and share links. Next are the helpers it relies on (merging, cursors, following, the link dialog) and the tests, then I'll write the spec.


**17. Bash** 
````
cd /work/excalidraw; cat packages/excalidraw/data/reconcile.ts; grep -n "bumpElementVersions" -A35 packages/excalidraw/data/restore.ts | head -50; cat packages/excalidraw/data/encryption.ts; sed -n 1096,1140p excalidraw-app/App.tsx; cat packages/excalidraw/components/ShareableLinkDialog.tsx; grep -n "onExportToBackend" -B3 -A20 packages/excalidraw/components/JSONExportDialog.tsx
````
<details><summary>result, 13191 chars</summary>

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
... [10691 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw; sed -n 1140,1346p excalidraw-app/App.tsx; grep -rn "isCollaborating\|userToFollow\|followedBy\|UserList" packages/excalidraw/components --include=*.tsx | grep -v test | head -60; grep -rn "IDLE_THRESHOLD =\|ACTIVE_THRESHOLD =\|CURSOR_SYNC_TIMEOUT\|throttleCollabUpdate =\|COLLAB_UPDATE\|MAX_DECOMPRESS\|isRunningInIframe =" -A3 packages/common/src packages/excalidraw --include=*.ts | grep -v node_modules | head -50; cat excalidraw-app/components/AppMainMenu.tsx excalidraw-app/components/AppWelcomeScreen.tsx | grep -n -B3 -A8 "Collab"
````
<details><summary>result, 16220 chars</summary>

````
              keywords: [
                "team",
                "multiplayer",
                "share",
                "public",
                "session",
                "invite",
              ],
              icon: usersIcon,
              perform: () => {
                setShareDialogState({
                  isOpen: true,
                  type: "collaborationOnly",
                });
              },
            },
            {
              label: t("roomDialog.button_stopSession"),
              category: DEFAULT_CATEGORIES.app,
              predicate: () => !!collabAPI?.isCollaborating(),
              keywords: [
                "stop",
                "session",
                "end",
                "leave",
                "close",
                "exit",
                "collaboration",
              ],
              perform: () => {
                if (collabAPI) {
                  collabAPI.stopCollaboration();
                  if (!collabAPI.isCollaborating()) {
                    setShareDialogState({ isOpen: false });
                  }
                }
              },
            },
            {
              label: t("labels.share"),
              category: DEFAULT_CATEGORIES.app,
              predicate: isCollabAvailable,
              icon: share,
              keywords: [
                "link",
                "shareable",
                "readonly",
                "export",
                "publish",
                "snapshot",
                "url",
                "collaborate",
                "invite",
              ],
              perform: async () => {
                setShareDialogState({ isOpen: true, type: "share" });
              },
            },
            {
              label: "GitHub",
              icon: GithubIcon,
              category: DEFAULT_CATEGORIES.links,
              predicate: true,
              keywords: [
                "issues",
                "bugs",
                "requests",
                "report",
                "features",
                "social",
                "community",
              ],
              perform: () => {
                window.open(
                  "https://github.com/excalidraw/excalidraw",
                  "_blank",
                  "noopener noreferrer",
                );
              },
            },
            {
              label: t("labels.followUs"),
              icon: XBrandIcon,
              category: DEFAULT_CATEGORIES.links,

... [13720 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/excalidraw-app/tests; grep -hE "^\s*(it|test|describe)(\.\w+)?\(" -A2 collab*.ts* firebase.test.ts | grep -oE '"[^"]{15,}"' 
````
<details><summary>result, 5274 chars</summary>

````
"should emit two ephemeral increments even though updates get batched"
"should allow to undo / redo even on force-deleted elements"
"collaboration when someone joins"
"sends the scene to them, not to the room"
"doesn't take what they got for what the room has"
"sends the scene to the room when the server doesn't say who joined"
"collaboration when someone joins a room of several members"
"tells the room that it sends the scene, before it does"
"sends the scene at once when the others joined after it"
"waits for a member that was there before it, and sends the scene when that one doesn't"
"doesn't send the scene when a member before it says it did"
"doesn't send the scene to a user that said it has it"
"ignores an answer that names no user"
"collaboration when this client joins"
"joins at once the first time, and tells the room nothing"
"tells the room it has the scene when its connection comes back, before it joins"
"is the newest member of the room once its connection came back"
"collaboration after leaving a room"
"ignores a scene update it was still decrypting"
"ignores a pointer update it was still decrypting"
"sends nothing of it to the next room"
"still sends pointer updates to the room it is in"
"collaboration message formats"
"asks for the second format from a server that relays it"
"asks for the second format from a server that relays newer ones too"
"joins as ever when the server says it relays: %s"
"goes back to the first format on a server that only relays that"
"sending to a room where everyone reads the second format"
"sends an element, then what changes in it"
"sends a pointer and the change it made as one message"
"sends a pointer alone as a message that may be dropped"
"sends a pointer that has to arrive as a message that isn't dropped"
"sends messages made one after another in that order"
"tells the selection when it changed, as an update that has to arrive, and once a second"
"sends nothing in the first format"
"sending to a room where someone only reads the first format"
"marks the pointer that made a change in the first format only"
"sends every change in both"
"sends every pointer in both, with the selection in the first"
"sends a pointer that has to arrive in both as one that isn't dropped"
"hasn't listed the members yet"
"lists them without saying what they read"
"stops once a list made after they were there misses them"
"keeps sending to them when a list made before they joined comes last"
"says in both whether the user is there"
"
... [2774 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/sentry.ts; grep -n "analytics\|simpleanalytics\|fathom\|sa_\|hash" excalidraw-app/index.html; cat packages/excalidraw/analytics.ts; grep -rn "MAX_ALLOWED_FILE_BYTES\|DEFAULT_MAX_IMAGE_WIDTH_OR_HEIGHT\|ENCRYPTION_KEY_BITS =" packages/common/src packages/excalidraw --include=*.ts* | grep -v test; grep -n "MAX_ALLOWED_FILE_BYTES" -B12 -A8 packages/excalidraw/components/App.tsx | head -60; sed -n 4860,4900p packages/excalidraw/components/App.tsx; grep -n "maybeUnfollowRemoteUser\|userToFollow\|UNFOLLOW" packages/excalidraw/components/App.tsx; grep -n "compressData = " -A45 packages/excalidraw/data/encode.ts; grep -n "serializeAsJSON = " -A30 packages/excalidraw/data/json.ts
````
<details><summary>result, 9616 chars</summary>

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
              
... [7116 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw; grep -rn "maxFileSizeBytes\|MaxFileSize\|MAX_FILE\|FILE_BYTES\|resizeImageFile\|fileTooBig" packages/excalidraw packages/common/src excalidraw-app --include=*.ts* | grep -v "test\|node_modules\|locales" | head -20; grep -rn "requestUnfollow()" packages/excalidraw --include=*.ts* | head; sed -n 200,262p excalidraw-app/index.html; grep -n "sentry" excalidraw-app/index.tsx; grep -n '"@sentry' excalidraw-app/package.json; grep -n "cannotExportEmptyCanvas\|\"collabNewerVersion\|copyToSystemClipboardFailed" packages/excalidraw/locales/en.json
````
<details><summary>result, 4307 chars</summary>

````
packages/excalidraw/data/blob.ts:361:export const resizeImageFile = async (
packages/excalidraw/appState.ts:439:  maxFileSizeBytes: 4 * 1024 * 1024,
packages/excalidraw/types.ts:1246:  maxFileSizeBytes: number;
packages/excalidraw/index.tsx:157:    maxFileSizeBytes:
packages/excalidraw/index.tsx:158:      imageOptions?.maxFileSizeBytes ?? DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes,
packages/excalidraw/index.tsx:418:    (prevImageOptions?.maxFileSizeBytes ??
packages/excalidraw/index.tsx:419:      DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes) ===
packages/excalidraw/index.tsx:420:      (nextImageOptions?.maxFileSizeBytes ??
packages/excalidraw/index.tsx:421:        DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes);
packages/excalidraw/components/App.tsx:296:  resizeImageFile,
packages/excalidraw/components/App.tsx:10562:      const { maxWidthOrHeight, maxFileSizeBytes } = this.props.imageOptions;
packages/excalidraw/components/App.tsx:10565:        imageFile = await resizeImageFile(imageFile, {
packages/excalidraw/components/App.tsx:10575:      if (imageFile.size > maxFileSizeBytes) {
packages/excalidraw/components/App.tsx:10577:          t("errors.fileTooBig", {
packages/excalidraw/components/App.tsx:10578:            maxSize: `${Math.trunc(maxFileSizeBytes / 1024 / 1024)}MB`,
packages/excalidraw/components/PublishLibrary.tsx:14:import { canvasToBlob, resizeImageFile } from "../data/blob";
packages/excalidraw/components/PublishLibrary.tsx:108:  return await resizeImageFile(
excalidraw-app/data/FileManager.ts:257:        t("errors.fileTooBig", {
excalidraw-app/app_constants.ts:10:// should be aligned with MAX_ALLOWED_FILE_BYTES
packages/excalidraw/actions/actionNavigate.tsx:37:      app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:154:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:207:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:260:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:336:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:379:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:418:    app.requestUnfollow();
packages/excalidraw/components/App.tsx:7710:      this.requestUnfollow();
packages/excalidraw/components/App.viewport.ts:782:    this.app.requestUnfollow();
packages/excalidraw/components/App.viewport.ts:880:    this.app.requestUnfollow();
          -webkit-user-select: auto;
          -khtml-user-select: auto;
          -moz-us
... [1807 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw; which prettier node npx; ls /work/tools/bin; grep -n "clearAppStateForDatabase\b" -A8 packages/excalidraw/appState.ts; grep -n "browser: true\|database\|export: true" packages/excalidraw/appState.ts | grep "database: true"; sed -n 10560,10580p packages/excalidraw/components/App.tsx; sed -n 7700,7712p packages/excalidraw/components/App.tsx; cat .eslintignore
````
<details><summary>result, 1652 chars</summary>

````
/opt/node22/bin/prettier
/opt/node22/bin/node
/opt/node22/bin/npx
lychee
markdownlint-cli2
390:export const clearAppStateForDatabase = (appState: Partial<AppState>) => {
391-  return _clearAppStateForStorage(appState, "server");
392-};
393-
394-export const isEraserActive = ({
395-  activeTool,
396-}: {
397-  activeTool: AppState["activeTool"];
398-}) => activeTool.type === "eraser";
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

node_modules/
build/
package-lock.json
.vscode/
firebase/
dist/
public/workbox
packages/excalidraw/types
examples/**/public
dev-dist
coverage
worktree-*/
````
</details>

**23. Bash** 
````
cd /work/excalidraw; grep -n "server: true" packages/excalidraw/appState.ts; prettier --version; grep -n "getRandomUsername\|random-username" excalidraw-app/package.json
````
<details><summary>result, 398 chars</summary>

````
284:  gridSize: { browser: true, export: true, server: true },
285:  gridStep: { browser: true, export: true, server: true },
286:  gridModeEnabled: { browser: true, export: true, server: true },
338:  viewBackgroundColor: { browser: true, export: true, server: true },
351:  lockedMultiSelections: { browser: true, export: true, server: true },
3.8.1
35:    "@excalidraw/random-username": "1.3.1",
````
</details>

**24. MarkChapter** 
````
{
 "title": "Writing the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**25. Bash** 
````
cd /work/excalidraw; git checkout -q -b spec && mkdir -p docs/spec/product/{collaboration,share-links} docs/spec/technical ci .github/workflows
cp /work/ursus/template/docs/spec/README.md docs/spec/
cp /work/ursus/template/ci/{check-spec.sh,github-workflow.yml,spec.markdownlint.json} ci/
cp ci/github-workflow.yml .github/workflows/spec.yml
for f in CLAUDE.md AGENTS.md; do printf '\n## Spec\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n' >> $f; done

cat > docs/spec/product/general.md <<'E'
# Sharing a drawing

## Rules

### A link is all it takes

No account or sign-in is needed to start or join a live session, or to make or open a shared link.
Whoever has the link gets in.
The app has no roles, no password and no way to remove somebody or to withdraw a link.

### Servers get drawings only encrypted

The drawing and its images are encrypted in the browser before a live session or a shared link sends them to a server.
The key is in the link, after the `#`, which a browser doesn't send along when it opens an address.

### The app deletes nothing it has stored for others

The app never removes a saved session or a shared link.
E

cat > docs/spec/product/collaboration/general.md <<'E'
# Live collaboration

## Goals

- As somebody who draws, I want others to work on my drawing with me at the same time, so that we can think something through together without passing files around.
E

cat > docs/spec/product/collaboration/sessions.md <<'E'
# Starting, joining and leaving a session

## Rules

### A session takes the drawing you have

Starting a session puts your current drawing into it and gives you a link and a QR code to invite others.
What you deleted before starting isn't sent along.

### Joining shows the session's drawing

Opening a session link shows the drawing of that session, without asking first.
Your own drawing isn't brought into it.
If no other member sends the drawing within a few seconds, the saved one is loaded.

### Your own drawing is left alone during a session

While you are in a session, this tab doesn't overwrite the drawing stored in your browser.
If you close the tab, that earlier drawing is there when you next open the app without a session link.

### Stopping a session keeps its drawing, after asking

Stopping asks first, because the session's drawing then replaces the one stored in your browser.
If you agree, you go on alone with the session's drawing.
If you decline, you stay in the session.
The others aren't affected, and the link keeps working.

### Going to another address leaves the session

Changing the address in the tab to one that isn't a session link leaves the session without asking.

### A broken key is refused

A session link whose key has the wrong length shows a message, and your own drawing opens instead.

### Where sessions are offered

The app doesn't offer live sessions when it is embedded in another page.
While the devi
... [10168 more characters]
````
<details><summary>result (error), 830 chars</summary>

````
Exit code 1
Checking formatting...
[warn] docs/spec/README.md
[warn] Code style issues found in the above file. Run Prettier with --write to fix.
[error] Invalid configuration for file "/work/excalidraw/docs/spec/README.md":
[error] Cannot find package '@excalidraw/prettier-config' imported from /work/excalidraw/package.json
 AGENTS.md | 4 ++++
 CLAUDE.md | 4 ++++
 2 files changed, 8 insertions(+)
Checking formatting...
[error] Invalid configuration for file "/work/excalidraw/docs/spec/open.md":
[error] Cannot find package '@excalidraw/prettier-config' imported from /work/excalidraw/package.json
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The spec is drafted and passes the check apart from the open questions, as expected. Now I'm checking formatting, then testing twenty of its sentences against the code to try to disprove them.


**26. Bash** 
````
cd /work/excalidraw; prettier --no-config --check docs ci .github/workflows/spec.yml CLAUDE.md AGENTS.md; prettier --no-config --write docs ci .github/workflows/spec.yml; git diff --no-index --stat /work/ursus/template/docs/spec/README.md docs/spec/README.md
# sentences under test
sed -n '/private onPointerMove\b/,+2p' /dev/null
grep -n "hasn't\|isCollaborating\|collaborators" excalidraw-app/components/AppMainMenu.tsx | head -3
grep -n "usernames\|username\b" packages/excalidraw/components/UserList.tsx | head
grep -rn "userState\|IdleState" packages/excalidraw/components/UserList.tsx packages/excalidraw/renderer packages/excalidraw/clients.ts | head
grep -n "selectedElementIds\|username" packages/excalidraw/clients.ts | head
cat excalidraw-app/data/fileStatusStore.ts | head -20
grep -n "LocalData\.\(save\|flushSave\|resumeSave\|pauseSave\)\|saveUsername\|localStorage.setItem" -r excalidraw-app --include=*.ts* | grep -v tests
grep -rn "STORAGE_KEYS.LOCAL_STORAGE_ELEMENTS\|localStorage.setItem" excalidraw-app packages/excalidraw --include=*.ts* | grep -v "test\|node_modules"
grep -rn "deleteDoc\|deleteObject\|\.delete(doc\|method: \"DELETE\"" excalidraw-app packages/excalidraw | grep -v "node_modules\|test"
grep -n "cannotExportEmptyCanvas\|onExportToBackend\|exportedElements" packages/excalidraw/components/LayerUI.tsx excalidraw-app/App.tsx | head
````

**27. Bash** 
````
cd /work/excalidraw; sed -n 140,240p packages/excalidraw/components/LayerUI.tsx | grep -n -A20 "renderJSONExportDialog"; grep -rn "exportSelectionOnly\|getNonDeletedElements" packages/excalidraw/components/LayerUI.tsx packages/excalidraw/components/JSONExportDialog.tsx | head; grep -n "elements=" packages/excalidraw/components/LayerUI.tsx | head; grep -n "exportBackground" packages/excalidraw/components/ImageExportDialog.tsx | head -3; grep -rn "resetScene\b.*=\|public resetScene\|resetScene = " -A20 packages/excalidraw/components/App.tsx | head -40
````
<details><summary>result, 5682 chars</summary>

````
Checking formatting...
[warn] docs/spec/README.md
[warn] Code style issues found in the above file. Run Prettier with --write to fix.
docs/spec/open.md 31ms (unchanged)
docs/spec/product/collaboration/general.md 1ms (unchanged)
docs/spec/product/collaboration/saving.md 4ms (unchanged)
docs/spec/product/collaboration/sessions.md 4ms (unchanged)
docs/spec/product/collaboration/working-together.md 3ms (unchanged)
docs/spec/product/general.md 2ms (unchanged)
docs/spec/product/share-links/general.md 1ms (unchanged)
docs/spec/product/share-links/links.md 3ms (unchanged)
docs/spec/README.md 16ms
docs/spec/technical/collaboration.md 3ms (unchanged)
docs/spec/technical/general.md 2ms (unchanged)
ci/github-workflow.yml 11ms (unchanged)
ci/spec.markdownlint.json 10ms (unchanged)
.github/workflows/spec.yml 2ms (unchanged)
 {/work/ursus/template/docs => docs}/spec/README.md | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
21:  isCollaborating: boolean;
35:          isCollaborating={props.isCollaborating}
50:    if (collaborator.isCurrentUser && collaborator.username?.trim()) {
60:  username,
64:  username?: string | null;
67:    <Tooltip label={username || "Unknown user"}>{children}</Tooltip>
98:      username={collaborator.username}
111:  | "username"
132:  "username",
160:    ).filter((collaborator) => collaborator.username?.trim());
168:      collaborator.username?.toLowerCase().includes(searchTerm.toLowerCase()),
packages/excalidraw/clients.ts:5:  UserIdleState,
packages/excalidraw/clients.ts:140:    const userState = collaborator.userState;
packages/excalidraw/clients.ts:143:      userState === UserIdleState.IDLE ||
packages/excalidraw/clients.ts:144:      userState === UserIdleState.AWAY;
223:    const username = collaborator.username || "";
225:    if (!isOutOfBounds && username) {
232:      const measure = context.measureText(username);
261:        username,
import { VersionedSnapshotStore } from "@excalidraw/common";

import type { FileId } from "@excalidraw/element/types";

export type FileLoadingStatus = "loading" | "loaded" | "error";

export class FileStatusStore {
  private static store = new VersionedSnapshotStore<
    Map<FileId, FileLoadingStatus>
  >(new Map());

  static getSnapshot() {
    return this.store.getSnapshot();
  }

  static pull(sinceVersion?: number) {
    return this.store.pull(sinceVersion);
  }

  static updateStatuses(updates: Array<[FileId, FileLoadingStatus]>) {
excalidraw-app/collab/Collab.tsx:94:  saveUsernameT
... [3182 more characters]
````
</details>
<details><summary>result, 1480 chars</summary>

````
91:  const renderJSONExportDialog = () => {
92-    if (!UIOptions.canvasActions.export) {
93-      return null;
94-    }
95-
96-    return (
97-      <JSONExportDialog
98-        elements={elements}
99-        appState={appState}
100-        files={files}
101-        actionManager={actionManager}
packages/excalidraw/components/LayerUI.tsx:337:              elementsMap={app.scene.getNonDeletedElementsMap()}
packages/excalidraw/components/LayerUI.tsx:352:              elementsMap={app.scene.getNonDeletedElementsMap()}
237:        elements={elements}
258:        elements={elements}
932:          elements={elements}
150:    appStateSnapshot.exportBackground,
590:            name="exportBackgroundSwitch"
3555:  private resetScene = withBatchedUpdates(
3556-    (opts?: { resetLoadingState: boolean }) => {
3557-      this.elementRenderOverrides = new Map();
3558-      this.elementRenderOffsets = new Map();
3559-      this.remoteTransforms.reset();
3560-      this.scene.replaceAllElements([]);
3561-      this.setState((state) => ({
3562-        ...getDefaultAppState(this.ownerWindow),
3563-        isLoading: opts?.resetLoadingState ? false : state.isLoading,
3564-        theme: this.state.theme,
3565-      }));
3566-      this.resetStore();
3567-      this.resetHistory();
3568-    },
3569-  );
3570-
3571-  private initializeScene = async () => {
3572-    if (
3573-      "launchQueue" in this.ownerWindow &&
3574-      "LaunchParams" in this.ownerWindow
3575-    ) {
````
</details>

**28. Bash** 
````
cd /work/excalidraw; cat excalidraw-app/app-jotai.ts; sed -n 140,165p packages/excalidraw/components/UserList.tsx
````
<details><summary>result, 1518 chars</summary>

````
// eslint-disable-next-line no-restricted-imports
import {
  atom,
  Provider,
  useAtom,
  useAtomValue,
  useSetAtom,
  createStore,
  type PrimitiveAtom,
} from "jotai";
import { useLayoutEffect } from "react";

export const appJotaiStore = createStore();

export { atom, Provider, useAtom, useAtomValue, useSetAtom };

export const useAtomWithInitialValue = <
  T extends unknown,
  A extends PrimitiveAtom<T>,
>(
  atom: A,
  initialValue: T | (() => T),
) => {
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
````
</details>

**29. Bash** 
````
cd /work/excalidraw; python3 -I - <<'E'
def sub(f, a, b):
    p="docs/spec/"+f; s=open(p).read(); assert s.count(a)==1,(f,a); open(p,"w").write(s.replace(a,b))
s="product/collaboration/sessions.md"
sub(s,"Starting a session puts your current drawing into it and gives","Starting a session puts your current shapes and text into it and gives")
sub(s,"Opening a session link shows the drawing of that session, without asking first.","Opening a session link while you are in no session shows the drawing of that session, without asking first.")
sub(s,"### Going to another address leaves the session\n\nChanging the address in the tab to one that isn't a session link leaves the session without asking.","### Opening a shared link leaves the session\n\nOpening a shared link in the tab of a session leaves that session without asking.")
sub(s,"A session link whose key has the wrong length shows a message, and your own drawing opens instead.","A session link whose key has the wrong length shows a message and joins nothing.")
w="product/collaboration/working-together.md"
sub(w,"Every member is listed.","Members are listed by name.")
sub(w,"A member counts as idle after a minute without moving the pointer, and as away while their tab is hidden.","A member who stops moving the pointer for a minute is shown as idle, and one whose tab is hidden as away.")
sub(w,"An image you add is uploaded, and the others load it from the server.","Images travel through a server: the others load one once its upload has succeeded.")
sub("product/collaboration/saving.md","During one session the same message pops up only once.","The same message doesn't pop up again with every later save.")
l="product/share-links/links.md"
sub(l,"The link holds the drawing and its background color as they were","The link holds your shapes, text and background color as they were")
sub(l,"Either way the link disappears from the address bar, so that reloading doesn't ask again.","Once you declined or the drawing has loaded, the link disappears from the address bar, so that reloading doesn't ask again.")
t="technical/collaboration.md"
sub(t,"The longest present sends at once,","Where the relay says who joined, the longest present sends at once,")
sub(t,"Members that can read the compact format get only what changed in an element, the others get whole elements.","Members that can read the compact format can be sent only what changed in an element, the others get whole elements.")
sub("open.md","## Are these goals and reasons right?","""## A refused session link leaves the app half in a session

"A broken key is refused" says only that nothing is joined.
The app still looks as if in a session: images of your own drawing don't load, and changes from your other tabs aren't taken over.

- Fault: "After a refused link your own drawing opens as usual." is added after the fix.
- Intended: "After a refused link, reload the app without it to go on."

## Are these goals and reasons right?""")
E
prettier --no-config -
... [578 more characters]
````
<details><summary>result (error), 10037 chars</summary>

````
Exit code 1
Checking formatting...
[warn] .github/assets/banner/hero.html
[warn] Code style issues found in the above file. Run Prettier with --write to fix.
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
10
662e2e2 Set up the spec check and point agents to the spec
 .github/workflows/spec.yml | 15 ++++++++++++++
 AGENTS.md                  |  4 ++++
 CLAUDE.md                  |  4 ++++
 ci/check-spec.sh           | 50 ++++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 6 files changed, 89 insertions(+)
216f6e5 Spec: describe live collaboration and shared links
 docs/spec/README.md                                | 51 +++++++++++++
 docs/spec/open.md                                  | 86 ++++++++++++++++++++++
 docs/spec/product/collaboration/general.md         |  5 ++
 docs/spec/product/collaboration/saving.md          | 25 +++++++
 docs/spec/product/collaboration/sessions.md        | 44 +++++++++++
 .../spec/product/collaboration/working-together.md | 41 +++++++++++
 docs/spec/product/general.md                       | 18 +++++
 docs/spec/product/share-links/general.md           |  5 ++
 docs/spec/product/share-links/links.md             | 28 +++++++
 docs/spec/technical/collaboration.md               | 26 +++++++
 docs/spec/technical/general.md                     | 18 +++++
 11 files changed, 347 insertions(+)
a9e6804 Start
 .claude/skills/ursus-adopt/SKILL.md                |    33 +
 .claude/skills/ursus-audit/SKILL.md                |    19 +
 .claude/skills/ursus-sync/SKILL.md                 |    12 +
 .codesandbox/Dockerfile                            |    10 +
 .codesandbox/tasks.json                            |    50 +
 .dockerignore                                      |    20 +
 .editorconfig                                      |    12 +
 .env.development                                   |    55 +
 .env.production                                    |    34 +
 .env.test                                          |     7 +
 .eslintignore                                      |    12 +
 .eslintrc.json                                     |   103 +
 .gitattributes                                     |     1 +
 .github/FUNDING.yml                                |     1 +
 .github/assets/banner
... [7537 more characters]
````
</details>

**30. Bash** 
````
cd /work/excalidraw; sh ci/check-spec.sh main 2>&1 | tail -4; git status --short; git branch --show-current
````
<details><summary>result, 135 chars</summary>

````
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
spec
````
</details>

On branch `spec` (two commits, not pushed), `docs/spec/` now describes live sessions and shared links, plus their constraints and decisions; CI and agent instructions are set up.
Not yet described: the rest of the product, including the editor itself and the Excalidraw+ export.
I tried to disprove more than twenty sentences against the code; 11 were wrong or too wide and are fixed. Nothing was run, apart from the spec check and formatting.
`docs/spec/open.md` has 9 possible faults and one question confirming guessed goals and reasons, so the spec check stays red until you answer.
Look first at this: a link that fails to load can leave an empty canvas that **replaces your locally stored drawing**.
Least certain: whether link keys reach error reports (depends on the error library's defaults), and how the relay server behaves (its code isn't here).
Also noticed, not asked: the offline warning's style class is misspelled (`excalidraw-app/App.tsx:1089`).
CI: any code change in the repo now needs a spec change or `Spec: none (…)`; the new workflow doesn't pin actions by commit, unlike `lint.yml`.
