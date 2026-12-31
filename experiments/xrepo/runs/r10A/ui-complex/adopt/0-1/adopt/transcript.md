# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Drawing together live and sharing by link in excalidraw-app/. Template is in /work/ursus/template. Other parts follow later."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status && git log --oneline | head -5 && git branch -a && ls && ls docs docs/spec .github/workflows 2>&1; ls -R /work/ursus/template; ls excalidraw-app excalidraw-app/collab excalidraw-app/data excalidraw-app/share excalidraw-app/tests
````
<details><summary>result, 2136 chars</summary>

````
On branch main
nothing to commit, working tree clean
c0736de Start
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
ls: cannot access 'docs/spec': No such file or directory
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
/work/ursus/template:
ci
docs
skills

/work/ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
spec

/work/ursus/template/docs/spec:
README.md

/work/ursus/template/skills:
ursus-adopt
ursus-audit
ursus-sync

/work/ursus/template/skills/ursus-adopt:
SKILL.md

/work/ursus/template/skills/ursus-audit:
SKILL.md

/work/ursus/template/skills/ursus-sync:
SKILL.md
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
cd /work/ursus/template && cat docs/spec/README.md ci/*; ls -a /work/excalidraw/.claude /work/excalidraw/.claude/skills/*; diff -r skills /work/excalidraw/.claude/skills; cd /work/excalidraw; cat AGENTS.md; cat .github/workflows/lint.yml; ls .husky* .lintstagedrc* 2>/dev/null; cat .prettierignore .gitignore
````
<details><summary>result, 14084 chars</summary>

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
... [11584 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app && wc -l App.tsx collab/* share/* data/* app_constants.ts app_routes.ts tests/*.ts* components/*; ls ../firebase-project; 
````
<details><summary>result, 1611 chars</summary>

````
  1346 App.tsx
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
    72 app_constants.ts
    11 app_routes.ts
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
   186 components/AI.tsx
    26 components/AppFooter.tsx
    89 components/AppMainMenu.tsx
    92 components/AppSidebar.scss
   131 components/AppSidebar.tsx
    82 components/AppWelcomeScreen.tsx
   566 components/DebugCanvas.tsx
    21 components/EncryptedIcon.tsx
    36 components/ExcalidrawPlusPromoBanner.tsx
   131 components/ExportToExcalidrawPlus.tsx
   146 components/TopErrorBoundary.tsx
 11480 total
firebase.json
firestore.indexes.json
firestore.rules
storage.rules
````
</details>

**5. Bash** 
````
cat collab/Collab.tsx | sed -n 1,480p
````
<details><summary>result, 15421 chars</summary>

````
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
  assertNever,
  debounce,
  isDevEnv,
  isShallowEqual,
  isTestEnv,
  preventUnload,
  resolvablePromise,
  throttleRAF,
} from "@excalidraw/common";
import {
  decryptData,
  IV_LENGTH_BYTES,
} from "@excalidraw/excalidraw/data/encryption";
import { shouldDiscardRemoteElement } from "@excalidraw/excalidraw/data/reconcile";
import { getVisibleSceneBounds } from "@excalidraw/element";
import { newElementWith } from "@excalidraw/element";
import { isImageElement, isInitializedImageElement } from "@excalidraw/element";
import { AbortError } from "@excalidraw/excalidraw/errors";
import { t } from "@excalidraw/excalidraw/i18n";
import { withBatchedUpdates } from "@excalidraw/excalidraw/reactUtils";

import throttle from "lodash.throttle";
import { PureComponent } from "react";

import { bumpElementVersions } from "@excalidraw/excalidraw/data/restore";

import type {
  ReconciledExcalidrawElement,
  RemoteExcalidrawElement,
} from "@excalidraw/excalidraw/data/reconcile";
import type { ImportedDataState } from "@excalidraw/excalidraw/data/types";
import type {
  ExcalidrawElement,
  FileId,
  InitializedExcalidrawImageElement,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";
import type {
  BinaryFileData,
  ExcalidrawImperativeAPI,
  SocketId,
  Collaborator,
  Gesture,
  UserToFollow,
} from "@excalidraw/excalidraw/types";
import type { Mutable, ValueOf } from "@excalidraw/common/utility-types";

import { appJotaiStore, atom } from "../app-jotai";
import {
  FILE_UPLOAD_MAX_BYTES,
  FIREBASE_STORAGE_PREFIXES,
  INITIAL_SCENE_UPDATE_TIMEOUT,
  LOAD_IMAGES_TIMEOUT,
  WS_SUBTYPES,
  SYNC_FULL_SCENE_INTERVAL_MS,
  WS_EVENTS,
} from "../app_constants";
import { generateCollaborationLinkData, getCollaborationLink } from "../data";
import {
  encodeFilesForUpload,
  FileManager,
  updateStaleImageStatuses,
} from "../data/FileManager";
import { FileStatusStore } from "../data/fileStatusStore";
import { LocalData } from "../data/LocalData";
import {
  isSavedToFirebase,
... [12921 more characters]
````
</details>

**6. Bash** 
````
sed -n 480,980p collab/Collab.tsx
````
<details><summary>result, 16234 chars</summary>

````
     * Indicates whether to fetch files that are errored or pending and older
     * than 10 seconds.
     *
     * Use this as a mechanism to fetch files which may be ok but for some
     * reason their status was not updated correctly.
     */
    forceFetchFiles?: boolean;
  }) => {
    const unfetchedImages = opts.elements
      .filter((element) => {
        return (
          isInitializedImageElement(element) &&
          !this.fileManager.isFileTracked(element.fileId) &&
          !element.isDeleted &&
          (opts.forceFetchFiles
            ? element.status !== "pending" ||
              Date.now() - element.updated > 10000
            : element.status === "saved")
        );
      })
      .map((element) => (element as InitializedExcalidrawImageElement).fileId);

    return await this.fileManager.getFiles(unfetchedImages);
  };

  private decryptPayload = async (
    iv: Uint8Array<ArrayBuffer>,
    encryptedData: ArrayBuffer,
    decryptionKey: string,
  ): Promise<ValueOf<SocketUpdateDataSource>> => {
    try {
      const decrypted = await decryptData(iv, encryptedData, decryptionKey);

      const decodedData = new TextDecoder("utf-8").decode(
        new Uint8Array(decrypted),
      );
      return JSON.parse(decodedData);
    } catch (error) {
      window.alert(t("alerts.decryptFailed"));
      console.error(error);
      return {
        type: WS_SUBTYPES.INVALID_RESPONSE,
      };
    }
  };

  /** The messages of a frame in the second format. */
  private decryptFrame = async (
    message: ArrayBuffer,
    decryptionKey: string,
  ): Promise<ValueOf<SocketUpdateDataSource>[]> => {
    try {
      const bytes = new Uint8Array(message);
      const decrypted = await decryptData(
        bytes.subarray(0, IV_LENGTH_BYTES),
        bytes.subarray(IV_LENGTH_BYTES),
        decryptionKey,
      );
      return decodeMessages(
        new Uint8Array(decrypted),
      ) as ValueOf<SocketUpdateDataSource>[];
    } catch (error) {
      if (error instanceof UnknownFrameFormatError) {
        // A collaborator on a newer version. Not an alert: every frame they
        // send would raise one.
        this.askToReloadForNewerVersion();
        return [];
      }
      window.alert(t("alerts.decryptFailed"));
      console.error(error);
      return [];
    }
  };

  /** asked already: once until the page is reloaded is enough */
  private askedToReload = false;

  private askToReloadForNewerVersion = () => {
    if (this.askedToReload) {
     
... [13734 more characters]
````
</details>

**7. Bash** 
````
sed -n 980,1462p collab/Collab.tsx
````
<details><summary>result, 14605 chars</summary>

````
      this.excalidrawAPI.resetScene();

      try {
        const elements = await loadFromFirebase(
          roomLinkData.roomId,
          roomLinkData.roomKey,
          this.portal.socket,
        );
        if (elements) {
          this.setLastBroadcastedOrReceivedSceneVersion(
            getSceneVersion(elements),
          );

          return {
            elements,
            scrollToContent: true,
          };
        }
      } catch (error: any) {
        // log the error and move on. other peers will sync us the scene.
        console.error(error);
      } finally {
        this.portal.socketInitialized = true;
      }
    } else {
      this.portal.socketInitialized = true;
    }
    return null;
  };

  /**
   * Brings the scene up to date with what the room has saved. Storage is the
   * source of truth for the scene: collaborators only relay changes as they
   * make them, and may have missed some themselves.
   */
  private resyncFromStorage = async () => {
    const { roomId, roomKey, socket } = this.portal;
    if (!roomId || !roomKey || !socket) {
      return;
    }

    try {
      const elements = await loadFromFirebase(roomId, roomKey, socket);
      // the room may have been left while loading
      if (!elements || this.portal.socket !== socket) {
        return;
      }
      this.handleRemoteSceneUpdate(
        this._reconcileElements(
          toBrandedType<readonly RemoteExcalidrawElement[]>(elements),
        ),
      );
      // what changed here while disconnected isn't in storage yet
      this.queueSaveToFirebase();
    } catch (error: any) {
      // not fatal: the next save, or the next full scene update from a
      // collaborator, brings this client up to date
      console.error(error);
    }
  };

  /**
   * The elements patches make of the ones here. A patch that can't be
   * applied, because the element isn't here in the revision it was made
   * from, is left out, and `sender` asked for the element.
   */
  private applyPatches = (
    patches: readonly unknown[],
    sender: SocketId | undefined,
  ) => {
    const { elements, missing } = resolveElementPatches(
      patches,
      this.excalidrawAPI.getSceneElementsMapIncludingDeleted(),
      this.excalidrawAPI.getAppState(),
    );

    if (missing.length && sender) {
      this.portal.requestElements(missing, sender);
    }
    return elements;
  };

  private _reconcileElements = (
    remoteElements: readonly RemoteExcalidrawElement[],
    {
      
... [12105 more characters]
````
</details>

**8. Bash** 
````
cat collab/Portal.tsx
````
<details><summary>result, 22066 chars</summary>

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
... [19566 more characters]
````
</details>

**9. Bash** 
````
cat collab/joinAnswers.ts collab/reconnectPacing.ts collab/CollabError.tsx app_constants.ts app_routes.ts data/syncable.ts
````
<details><summary>result, 12825 chars</summary>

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
     
... [10325 more characters]
````
</details>

**10. Bash** 
````
cat data/index.ts data/firebase.ts; cat ../firebase-project/*; cat ../.env.production ../.env.development
````
<details><summary>result, 23225 chars</summary>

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
... [20725 more characters]
````
</details>

**11. Bash** 
````
sed -n 1,560p App.tsx
````
<details><summary>result, 17624 chars</summary>

````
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
import { DEFAULT_CATEGORIES } from "@excalidraw/excalidraw/components/CommandPalette/categories";
import { ErrorDialog } from "@excalidraw/excalidraw/components/ErrorDialog";
import { OverwriteConfirmDialog } from "@excalidraw/excalidraw/components/OverwriteConfirm/OverwriteConfirm";
import { openConfirmModal } from "@excalidraw/excalidraw/components/OverwriteConfirm/OverwriteConfirmState";
import { ShareableLinkDialog } from "@excalidraw/excalidraw/components/ShareableLinkDialog";
import Trans from "@excalidraw/excalidraw/components/Trans";
import {
  APP_NAME,
  EVENT,
  VERSION_TIMEOUT,
  debounce,
  getVersion,
  getFrame,
  isTestEnv,
  preventUnload,
  resolvablePromise,
  isRunningInIframe,
  isDevEnv,
} from "@excalidraw/common";
import polyfill from "@excalidraw/excalidraw/polyfill";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { loadFromBlob } from "@excalidraw/excalidraw/data/blob";
import { t } from "@excalidraw/excalidraw/i18n";

import {
  GithubIcon,
  XBrandIcon,
  DiscordIcon,
  ExcalLogo,
  usersIcon,
  exportToPlus,
  share,
  youtubeIcon,
} from "@excalidraw/excalidraw/components/icons";
import { isElementLink } from "@excalidraw/element";
import {
  bumpElementVersions,
  restoreAppState,
  restoreElements,
} from "@excalidraw/excalidraw/data/restore";
import { newElementWith } from "@excalidraw/element";
import { isInitializedImageElement } from "@excalidraw/element";
import clsx from "clsx";
import {
  parseLibraryTokensFromUrl,
  useHandleLibrary,
} from "@excalidraw/excalidraw/data/library";

import type { RemoteExcalidrawElement } from "@excalidraw/excalidraw/data/reconcile";
import type { RestoredDataState } from "@excalidraw/excalidraw/data/restore";
import type {
  FileId,
  NonDeletedExcalidrawElement,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";
import type {
  AppState,
  ExcalidrawImperativeAPI,
  BinaryFiles,
  ExcalidrawInitialDataState,
  UIAppState,
  ExcalidrawProps,
} from "@excalidraw/excalidraw/types";
import type
... [15124 more characters]
````
</details>

**12. Bash** 
````
sed -n 560,1346p App.tsx
````
<details><summary>result, 24613 chars</summary>

````
  useEffect(() => {
    if (!excalidrawAPI || (!isCollabDisabled && !collabAPI)) {
      return;
    }

    initializeScene({ collabAPI, excalidrawAPI }).then(async (data) => {
      loadImages(data, /* isInitialLoad */ true);
      initialStatePromiseRef.current.promise.resolve(data.scene);
    });

    const onHashChange = async (event: HashChangeEvent) => {
      event.preventDefault();
      const libraryUrlTokens = parseLibraryTokensFromUrl();
      if (!libraryUrlTokens) {
        if (
          collabAPI?.isCollaborating() &&
          !isCollaborationLink(window.location.href)
        ) {
          collabAPI.stopCollaboration(false);
        }
        excalidrawAPI.updateScene({ appState: { isLoading: true } });

        initializeScene({ collabAPI, excalidrawAPI }).then((data) => {
          loadImages(data);
          if (data.scene) {
            excalidrawAPI.updateScene({
              elements: restoreElements(data.scene.elements, null, {
                repairBindings: true,
              }),
              appState: restoreAppState(data.scene.appState, null),
              captureUpdate: CaptureUpdateAction.IMMEDIATELY,
            });
          }
        });
      }
    };

    const syncData = debounce(() => {
      if (isTestEnv()) {
        return;
      }
      if (
        !document.hidden &&
        ((collabAPI && !collabAPI.isCollaborating()) || isCollabDisabled)
      ) {
        // don't sync if local state is newer or identical to browser state
        if (isBrowserStorageStateNewer(STORAGE_KEYS.VERSION_DATA_STATE)) {
          const localDataState = importFromLocalStorage();
          const username = importUsernameFromLocalStorage();
          setLangCode(getPreferredLanguage());
          excalidrawAPI.updateScene({
            ...localDataState,
            // a text edit goes on through the sync: its editor takes the
            // synced text, or closes if the text is gone
            appState: localDataState.appState && {
              ...localDataState.appState,
              editingTextElement:
                excalidrawAPI.getAppState().editingTextElement,
            },
            captureUpdate: CaptureUpdateAction.NEVER,
          });
          LibraryIndexedDBAdapter.load().then((data) => {
            if (data) {
              excalidrawAPI.updateLibrary({
                libraryItems: data.libraryItems,
              });
            }
          });
          collabAPI?.setUsername(username || "");
        }

      
... [22113 more characters]
````
</details>

**13. Bash** 
````
cat share/ShareDialog.tsx share/QRCode.tsx data/FileManager.ts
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

**14. Bash** 
````
cat data/LocalData.ts data/localStorage.ts data/tabSync.ts data/fileStatusStore.ts components/AppMainMenu.tsx components/AppWelcomeScreen.tsx components/TopErrorBoundary.tsx; grep -rnE "collab|share|room" components/AI.tsx components/AppSidebar.tsx components/ExportToExcalidrawPlus.tsx sentry.ts ExcalidrawPlusIframeExport.tsx index.tsx | head -40
````
<details><summary>result, 23026 chars</summary>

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
... [20526 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw && python3 -c "
import json;d=json.load(open('packages/excalidraw/locales/en.json'))
for k in ['roomDialog','shareDialog','alerts','errors','toast','overwriteConfirm','labels','buttons','exportDialog']:
  v=d.get(k,{})
  import re
  for a,b in v.items():
    if k in('roomDialog','shareDialog') or re.search('collab|share|link|room|session|backend|upload|import|too_?big|tooLarge|loadScene|load',a+str(b),re.I): print(k+'.'+a,'=',b)
"; grep -rn "isCollaborating\|reconcileElements" packages/excalidraw/data/reconcile.ts | head; cat packages/excalidraw/data/reconcile.ts; cat packages/excalidraw/data/encode.ts | grep -n "compressData\|AES" | head
````
<details><summary>result, 9353 chars</summary>

````
roomDialog.desc_intro = Invite people to collaborate on your drawing.
roomDialog.desc_privacy = Don't worry, the session is end-to-end encrypted, and fully private. Not even our server can see what you draw.
roomDialog.button_startSession = Start session
roomDialog.button_stopSession = Stop session
roomDialog.desc_inProgressIntro = Live-collaboration session is now in progress.
roomDialog.desc_shareLink = Share this link with anyone you want to collaborate with:
roomDialog.desc_exitSession = Stopping the session will disconnect you from the room, but you'll be able to continue working with the scene, locally. Note that this won't affect other people, and they'll still be able to collaborate on their version.
roomDialog.shareTitle = Join a live collaboration session on Excalidraw
shareDialog.or = Or
alerts.couldNotCreateShareableLink = Couldn't create shareable link.
alerts.couldNotCreateShareableLinkTooBig = Couldn't create shareable link: the scene is too big
alerts.couldNotLoadInvalidFile = Couldn't load invalid file
alerts.importBackendFailed = Importing from backend failed.
alerts.collabNewerVersion = A collaborator is on a newer version of Excalidraw. Reload the page to keep collaborating.
alerts.uploadedSecurly = The upload has been secured with end-to-end encryption, which means that Excalidraw server and third parties can't read the content.
alerts.loadSceneOverridePrompt = Loading external drawing will replace your existing content. Do you wish to continue?
alerts.collabStopOverridePrompt = Stopping the session will overwrite your previous, locally stored drawing. Are you sure?

(If you want to keep your local drawing, simply close the browser tab instead.)
alerts.invalidSceneUrl = Couldn't import scene from the supplied URL. It's either malformed, or doesn't contain valid Excalidraw JSON data.
alerts.invalidEncryptionKey = Encryption key must be of 22 characters. Live collaboration is disabled.
alerts.collabOfflineWarning = No internet connection available.
Your changes will not be saved!
errors.fileTooBig = File is too big. Maximum allowed size is {{maxSize}}.
errors.cannotResolveCollabServer = Couldn't connect to the collab server. Please reload the page and try again.
errors.importLibraryError = Couldn't load library
errors.collabSaveFailed = Couldn't save to the backend database. If problems persist, you should save your file locally to ensure you don't lose your work.
errors.collabSaveFailed_sizeExceeded = Couldn't save to the backend databa
... [6853 more characters]
````
</details>

**16. Bash** 
````
cd /work/excalidraw; grep -hE "^\s*(it|test|describe)(\.each[^(]*)?\(" excalidraw-app/tests/{collab*,firebase,joinAnswers,reconnectPacing}* | sed 's/^ *//' | head -120; grep -rn "IDLE_THRESHOLD =\|ACTIVE_THRESHOLD =\|MAX_ALLOWED_FILE_BYTES =\|DEFAULT_MAX_IMAGE_WIDTH_OR_HEIGHT =\|_THROTTLE\w* =\|BATCH\w*_MS =" packages/*/src packages/excalidraw --include=*.ts 2>/dev/null | grep -v node_modules | sort -u; grep -rn "OnUserFollowedPayload = \|type UserToFollow\|UserToFollow = " -A5 packages/excalidraw/types.ts; grep -n "alert--warning\|alertalert\|\.alert\b" -A3 excalidraw-app/index.scss packages/excalidraw/css/*.scss | head -30; cat excalidraw-app/sentry.ts; grep -n "analytics\|simpleanalytics\|sa_event\|location\|hash" excalidraw-app/index.html; grep -n "trackEvent = " -A30 packages/excalidraw/analytics.ts; grep -rln "collab\|room" dev-docs/docs | head
````
<details><summary>result, 14444 chars</summary>

````
describe("collaboration", () => {
it("should emit two ephemeral increments even though updates get batched", async () => {
it("should allow to undo / redo even on force-deleted elements", async () => {
describe("collaboration when someone joins", () => {
it("sends the scene to them, not to the room", async () => {
it("doesn't take what they got for what the room has", async () => {
it("sends the scene to the room when the server doesn't say who joined", async () => {
describe("collaboration when someone joins a room of several members", () => {
it("tells the room that it sends the scene, before it does", async () => {
it("sends the scene at once when the others joined after it", async () => {
it("waits for a member that was there before it, and sends the scene when that one doesn't", async () => {
it("doesn't send the scene when a member before it says it did", async () => {
it("doesn't send the scene to a user that said it has it", async () => {
it("ignores an answer that names no user", async () => {
describe("collaboration when this client joins", () => {
it("joins at once the first time, and tells the room nothing", async () => {
it("tells the room it has the scene when its connection comes back, before it joins", async () => {
it("is the newest member of the room once its connection came back", async () => {
describe("collaboration after leaving a room", () => {
it("ignores a scene update it was still decrypting", async () => {
it("ignores a pointer update it was still decrypting", async () => {
it("sends nothing of it to the next room", async () => {
it("still sends pointer updates to the room it is in", async () => {
describe("collaboration message formats", () => {
describe("joining a room", () => {
it("asks for the second format from a server that relays it", async () => {
it("asks for the second format from a server that relays newer ones too", async () => {
it.each([null, 1])(
it("goes back to the first format on a server that only relays that", async () => {
describe("sending to a room where everyone reads the second format", () => {
it("sends an element, then what changes in it", async () => {
it("sends a pointer and the change it made as one message", async () => {
it("sends a pointer alone as a message that may be dropped", async () => {
it("sends a pointer that has to arrive as a message that isn't dropped", async () => {
it("sends messages made one after another in that order", async () => {
it("tells the selection when it changed, as an u
... [11944 more characters]
````
</details>

**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "serializeAsJSON = " -A35 data/json.ts; grep -n "cleanAppStateForExport\|clearAppStateForDatabase\|_clearAppStateForStorage" -A3 appState.ts | head; grep -nE "server: (true|false)" appState.ts | grep "server: true"; grep -n "onExportToBackend" -B3 -A12 components/JSONExportDialog.tsx; cat components/ShareableLinkDialog.tsx | sed -n 20,70p; grep -n "resizeImageFile\|MAX_ALLOWED_FILE_BYTES\|maxWidthOrHeight" components/App.tsx | head; grep -n "generateEncryptionKey = " -A25 data/encryption.ts; grep -n "isCollaborating\|viewMode" components/LiveCollaboration/LiveCollaborationTrigger.tsx
````
<details><summary>result (error), 5982 chars</summary>

````
Exit code 2
47:export const serializeAsJSON = (
48-  elements: readonly ExcalidrawElement[],
49-  appState: Partial<AppState>,
50-  files: BinaryFiles,
51-  type: "local" | "database",
52-): string => {
53-  const data: ExportedDataState = {
54-    type: EXPORT_DATA_TYPES.excalidraw,
55-    version: VERSIONS.excalidraw,
56-    source: getExportSource(),
57-    elements,
58-    appState:
59-      type === "local"
60-        ? cleanAppStateForExport(appState)
61-        : clearAppStateForDatabase(appState),
62-    files:
63-      type === "local"
64-        ? filterOutDeletedFiles(elements, files)
65-        : // will be stripped from JSON
66-          undefined,
67-  };
68-
69-  return JSON.stringify(data, null, 2);
70-};
71-
72-export const saveAsJSON = async ({
73-  data,
74-  filename,
75-  fileHandle,
76-}: {
77-  data: MaybePromise<JSONExportData>;
78-  filename: string;
79-  fileHandle: AppState["fileHandle"];
80-}) => {
81-  const blob = Promise.resolve(data).then(({ elements, appState, files }) => {
82-    const serialized = serializeAsJSON(elements, appState, files, "local");
358:const _clearAppStateForStorage = <
359-  ExportType extends "export" | "browser" | "server",
360->(
361-  appState: Partial<AppState>,
--
383:  return _clearAppStateForStorage(appState, "browser");
384-};
385-
386:export const cleanAppStateForExport = (appState: Partial<AppState>) => {
387:  return _clearAppStateForStorage(appState, "export");
284:  gridSize: { browser: true, export: true, server: true },
285:  gridStep: { browser: true, export: true, server: true },
286:  gridModeEnabled: { browser: true, export: true, server: true },
338:  viewBackgroundColor: { browser: true, export: true, server: true },
351:  lockedMultiSelections: { browser: true, export: true, server: true },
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
--
70-            />
71-          <
... [3482 more characters]
````
</details>

I've read the session and link-sharing code. Now I'm checking the smaller helpers (image limits, analytics, joining from another link) before I write the spec.


**18. Bash** 
````
cd /work/excalidraw; sed -n 210,260p excalidraw-app/index.html; sed -n 36,80p packages/excalidraw/analytics.ts; grep -rn "DEFAULT_MAX_IMAGE\|maxFileSizeBytes\|MAX_ALLOWED_FILE\|DEFAULT_IMAGE_OPTIONS" packages/common/src/constants.ts packages/excalidraw/components/App.tsx | head; sed -n 10555,10600p packages/excalidraw/components/App.tsx; sed -n 355,382p packages/excalidraw/appState.ts; sed -n 55,80p excalidraw-app/index.scss; grep -rn "LiveCollaborationTrigger = \|const LiveCollaborationTrigger" packages/excalidraw --include=*.tsx | grep -v node_modules; grep -rn "cannotResolveCollabServer\|desc_shareLink\|desc_inProgressIntro" excalidraw-app packages/excalidraw --include=*.tsx
````
<details><summary>result, 5284 chars</summary>

````
  <body>
    <noscript> You need to enable JavaScript to run this app. </noscript>
    <header>
      <h1 class="visually-hidden">Excalidraw</h1>
    </header>
    <div id="root"></div>
    <script type="module" src="index.tsx"></script>
    <% if (typeof PROD != 'undefined' && PROD == true) { %>
    <!-- 100% privacy friendly analytics -->
    <script>
      // need to load this script dynamically bcs. of iframe embed tracking
      var scriptEle = document.createElement("script");
      scriptEle.setAttribute(
        "src",
        "https://scripts.simpleanalyticscdn.com/latest.js",
      );
      scriptEle.setAttribute("type", "text/javascript");
      scriptEle.setAttribute("defer", true);
      scriptEle.setAttribute("async", true);
      // if iframe
      if (window.self !== window.top) {
        scriptEle.setAttribute("data-auto-collect", true);
      }

      document.body.appendChild(scriptEle);

      // if iframe
      if (window.self !== window.top) {
        scriptEle.addEventListener("load", () => {
          if (window.sa_pageview) {
            window.window.sa_event(action, {
              category: "iframe",
              label: "embed",
              value: window.location.pathname,
            });
          }
        });
      }
    </script>
    <!-- end LEGACY GOOGLE ANALYTICS -->
    <% } %>
  </body>
</html>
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
packages/excalidraw/components/App.tsx:10562:      const { maxWidthOrHeight, maxFileSizeBytes } = this.props.imageOptions;
packages/excalidraw/components/App.tsx:10575:      if (imageFile.size > maxFileSizeBytes) {
packages/excalidraw/components/App.tsx:10578:            maxSize: `${Math.trunc(maxFileSizeBytes / 1024 / 1024)}MB`,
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
          
... [2784 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages; grep -rn "maxFileSizeBytes\|maxWidthOrHeight:" excalidraw/index.tsx common/src/constants.ts | head; grep -n "ALLOWED_CATEGORIES_TO_TRACK = " -A3 excalidraw/analytics.ts; grep -n "ENCRYPTION_KEY_BITS =" -r common/src; sed -n 1,80p excalidraw/components/live-collaboration/LiveCollaborationTrigger.tsx; grep -rn "USER_FOLLOW\|onUserFollow\|userToFollow" excalidraw/components/UserList.tsx excalidraw/actions/actionNavigate.tsx | head; sed -n '/goToCollaborator/,+60p' excalidraw/actions/actionNavigate.tsx | head -70; grep -n "unfollow\|maybeUnfollow\|UNFOLLOW" excalidraw/components/App.tsx | head; grep -n "replaceState\|hash" ../excalidraw-app/data/*.ts ../excalidraw-app/components/ExportToExcalidrawPlus.tsx | head
````
<details><summary>result, 5420 chars</summary>

````
excalidraw/index.tsx:157:    maxFileSizeBytes:
excalidraw/index.tsx:158:      imageOptions?.maxFileSizeBytes ?? DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes,
excalidraw/index.tsx:159:    maxWidthOrHeight:
excalidraw/index.tsx:418:    (prevImageOptions?.maxFileSizeBytes ??
excalidraw/index.tsx:419:      DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes) ===
excalidraw/index.tsx:420:      (nextImageOptions?.maxFileSizeBytes ??
excalidraw/index.tsx:421:        DEFAULT_IMAGE_OPTIONS.maxFileSizeBytes);
6:const ALLOWED_CATEGORIES_TO_TRACK = new Set([
7-  "command_palette",
8-  "export",
9-  "ai",
common/src/constants.ts:545:export const ENCRYPTION_KEY_BITS = 128;
import clsx from "clsx";

import { MQ_MIN_WIDTH_DESKTOP, type EditorInterface } from "@excalidraw/common";

import { t } from "../../i18n";
import { Button } from "../Button";
import { share } from "../icons";
import { useUIAppState } from "../../context/ui-appState";

import "./LiveCollaborationTrigger.scss";

const LiveCollaborationTrigger = ({
  isCollaborating,
  onSelect,
  editorInterface,
  iconOnly,
  ...rest
}: {
  isCollaborating: boolean;
  onSelect: () => void;
  editorInterface?: EditorInterface;
  /**
   * force the icon-only (`true`) or labeled (`false`) variant, e.g. from a
   * `<Region.Item collapse="render">`; by default it's derived from the
   * form factor and editor width
   */
  iconOnly?: boolean;
} & React.ButtonHTMLAttributes<HTMLButtonElement>) => {
  const appState = useUIAppState();

  const showIconOnly =
    iconOnly ??
    (editorInterface?.formFactor !== "desktop" ||
      appState.width < MQ_MIN_WIDTH_DESKTOP);

  return (
    <Button
      {...rest}
      className={clsx("collab-button", { active: isCollaborating })}
      type="button"
      onSelect={onSelect}
      style={{ position: "relative", width: showIconOnly ? undefined : "auto" }}
      title={t("labels.liveCollaboration")}
    >
      {showIconOnly ? share : t("labels.share")}
      {appState.collaborators.size > 0 && (
        <div className="CollabButton-collaborators">
          {appState.collaborators.size}
        </div>
      )}
    </Button>
  );
};

export default LiveCollaborationTrigger;
LiveCollaborationTrigger.displayName = "LiveCollaborationTrigger";
excalidraw/components/UserList.tsx:122:  userToFollow: SocketId | null;
excalidraw/components/UserList.tsx:144:    userToFollow,
excalidraw/components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
excalidraw/components/UserList.
... [2920 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages; grep -rn -A4 "DEFAULT_IMAGE_OPTIONS\b.*=" common/src excalidraw --include=*.ts --include=*.tsx | head; sed -n 4866,4900p excalidraw/components/App.tsx; grep -n "onUserFollow\|requestUnfollow()" excalidraw/components/App.tsx | head; which lychee markdownlint-cli2
````
<details><summary>result, 1996 chars</summary>

````
excalidraw/appState.ts:437:export const DEFAULT_IMAGE_OPTIONS: AppProps["imageOptions"] = {
excalidraw/appState.ts-438-  maxWidthOrHeight: 1440,
excalidraw/appState.ts-439-  maxFileSizeBytes: 4 * 1024 * 1024,
excalidraw/appState.ts-440-};
excalidraw/appState.ts-441-
--
excalidraw/index.tsx:415:      DEFAULT_IMAGE_OPTIONS.maxWidthOrHeight) ===
excalidraw/index.tsx-416-      (nextImageOptions?.maxWidthOrHeight ??
excalidraw/index.tsx-417-        DEFAULT_IMAGE_OPTIONS.maxWidthOrHeight) &&
excalidraw/index.tsx-418-    (prevImageOptions?.maxFileSizeBytes ??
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
    this.setToast({
      message: t("fileDrop.replacedToast", {
        shortcut: getShortcutKey("CtrlOrCmd+Z"),
      }),
      closable: true,
      duration: 8000,
    });
  }

  /**
686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
4870:    this.onUserFollowEmitter.trigger(payload);
4871:    this.props.onUserFollow?.(payload);
7710:      this.requestUnfollow();
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

**21. MarkChapter** 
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

**22. Bash** 
````
cd /work/excalidraw && git checkout -q -b spec && mkdir -p docs/spec ci .github/workflows docs/spec/product/live-session docs/spec/product/shareable-link docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && cp ci/github-workflow.yml .github/workflows/spec.yml
line='Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.'
printf '\n%s\n' "$line" >> CLAUDE.md; printf '\n# Spec\n\n%s\n' "$line" >> AGENTS.md
git add docs/spec/README.md ci .github/workflows/spec.yml CLAUDE.md AGENTS.md && git commit -qm "Set up the spec and its check

Spec: none (setup)

cat > docs/spec/product/general.md <<'EOF'
# Sharing a drawing with others

What holds for live sessions and shareable links alike.

## Rules

### Sharing needs no account

Nobody signs in to start or join a session, or to make or open a link.

### Only holders of the link can read what is shared

The drawing and its images are encrypted in the browser before they are sent or stored.
The key is part of the link, so the servers that relay and store the data can't read the drawing.
Whoever has the whole link can read it, so passing on the link is passing on access.

### Stored drawings can't be listed

Nobody can ask the storage of sessions and images for a list of what it holds.

### An image for sharing has at most 4 MB

The limit applies to the image as it is uploaded.
EOF

cat > docs/spec/product/live-session/session.md <<'EOF'
# Starting, joining and leaving a session

## Goals

- As somebody who is drawing, I want others to draw on the same canvas at the same time, so that we can work something out together.

## Rules

### A session is started from the drawing at hand

What is on the canvas goes into the session, with its images.
What was deleted before the start is not shared.
The address of the page becomes the link of the session.

### Everyone with the link can draw

There are no roles, no read-only guests, and nobody can remove another person or close the session for others.
The app sets no limit on the number of people.

### The link can be passed on in several ways

While in a session, the share window shows the link, a button that copies it, and a QR code.
Where the browser can share, there is a button for that too.

### Joining shows the session's drawing

Opening a session link replaces what is on the canvas with the session's drawing, without asking.
The drawing kept in this browser is not merged into the session.

### Your own drawing is kept aside during a session

While you are in a session, the drawing kept in this browser stays as it was before you joined or started it.
Closing the tab therefore brings that drawing back the next time the app is opened without a session link.
Reloading a tab that is in a session joins the session again.

### Stopping a session keeps the session's drawin
... [6209 more characters]
````
<details><summary>result, 45 chars</summary>

````
?? docs/spec/product/
?? docs/spec/technical/
````
</details>

**23. Bash** 
````
grep -rnE "deleteDoc|deleteObject|\.delete\(docRef|maxParticipants|room-full|too many" excalidraw-app --include=*.ts* | grep -v node_modules | head; grep -n "requestUnfollow()\|maybeUnfollow\|this.requestUnfollow" -B3 packages/excalidraw/components/App.tsx | head -30
python3 - <<'EOF'
import re
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b))
p='docs/spec/product/general.md'
sub(p,"\n### An image for sharing has at most 4 MB\n\nThe limit applies to the image as it is uploaded.\n","")
p='docs/spec/product/live-session/people.md'
sub(p,"Somebody without a name gets a random one.","Somebody who starts or joins a session without a name gets a random one.")
sub(p,"Somebody whose pointer hasn't moved for a minute is shown as idle, and somebody whose tab is hidden as away.","The others are told when your pointer hasn't moved for a minute, and see you as idle.\nThey are told when you hide your tab, and see you as away.")
sub(p,"or they leave.","or they leave.\nOf two people who follow each other, neither view is moved.")
sub('docs/spec/product/live-session/drawing.md',"Only the drawing and its images are shared:","Of the canvas, only the drawn elements and their images are shared:")
sub('docs/spec/product/shareable-link/link.md',"and the drawing is kept in this browser like any other.","and from then on the drawing is yours like any other.")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Opening a link asks before it replaces a drawing

You agree to replace your drawing, and then the linked one can't be fetched.
The app says that the import failed, empties the canvas and, as it looks from the code, saves the empty canvas over your drawing.
If that is a fault, a failed import has to leave your drawing as it was.
If it is meant, the question before replacing should say so.

## Only holders of the link can read what is shared: damaged links

A shareable link with a wrong or cut-off key can't be read.
The app shows no message and stays loading.
Should it say that the link can't be read and show your own drawing? If not, say what should happen.

## A link carries the drawing and its images

When an image fails to upload, the link is handed out anyway and opens without that image.
Should no link be made then, or a warning be shown, or is a link with a missing image fine?

## An image can be too big to share although the canvas took it

The canvas takes image files up to 4 MB, but sharing measures the image after encoding, about a third larger.
In a session the others then don't get it, nor images added along with it.
A shareable link fails with a general message that doesn't name the image.
Should everything the canvas takes be shareable, or should the lower limit be a rule and be named when the image is added?

## Only holders of the link can read what is shared: names when following

Names are normally sent encrypted, but when you follow somebody, their name goes to the relay server unencrypted.
The start
... [2037 more characters]
````
<details><summary>result (error), 571 chars</summary>

````
Exit code 1
7707-    // laser pointer is a presentation aid, not an edit — using it while
7708-    // following someone shouldn't break follow
7709-    if (this.state.activeTool.type !== "laser") {
7710:      this.requestUnfollow();
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**24. Bash** 
````
cd /work/excalidraw/packages/excalidraw && grep -rn "requestUnfollow\|userToFollow" --include=*.ts --include=*.tsx components actions viewport* 2>/dev/null | grep -v test | grep -v UserList; sed -n 7695,7712p components/App.tsx
````
<details><summary>result, 1874 chars</summary>

````
components/LayerUI.tsx:545:                            userToFollow={
components/LayerUI.tsx:546:                              appProps.userToFollow?.socketId || null
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4877:  public requestUnfollow = () => {
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
components/App.tsx:7710:      this.requestUnfollow();
components/main-menu/MainMenu.tsx:72:                      userToFollow={appProps.userToFollow?.socketId || null}
components/App.viewport.ts:782:    this.app.requestUnfollow();
components/App.viewport.ts:880:    this.app.requestUnfollow();
actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
actions/actionNavigate.tsx:37:      app.requestUnfollow();
actions/actionNavigate.tsx:45:      userToFollow: {
actions/actionCanvas.tsx:154:    app.requestUnfollow();
actions/actionCanvas.tsx:207:    app.requestUnfollow();
actions/actionCanvas.tsx:260:    app.requestUnfollow();
actions/actionCanvas.tsx:336:    app.requestUnfollow();
actions/actionCanvas.tsx:379:    app.requestUnfollow();
actions/actionCanvas.tsx:418:    app.requestUnfollow();
      x: scenePointerX,
      y: scenePointerY,
    };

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
````
</details>

Checking my spec sentences against the code turned up a few wrong ones. I've fixed them, and now I'm committing and running the spec check.


**25. Bash** 
````
cd /work/excalidraw && sed -i 's/until you stop it, move the view yourself, or they leave\./until you stop it, move the view or click on the canvas with anything but the laser pointer, or they leave./' docs/spec/product/live-session/people.md && git add docs/spec && git commit -qm "Spec live sessions and shareable links

Code: none (first spec)
````
<details><summary>result, 425 chars</summary>

````
sed: couldn't open temporary file docs/spec/product/live-session/sedH8WcYS: No space left on device
exit 4
?? docs/spec/open.md
?? docs/spec/product/
?? docs/spec/technical/
c8fbd34 Set up the spec and its check
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 138 insertions(+)
22:Of two people who follow each other, neither view is moved.
````
</details>

The disk is full, so the edit and commit failed. I'll check what's using the space before changing anything.


**26. Bash** 
````
df -h . /tmp; df -i .; du -sh . .git /tmp /work 2>/dev/null; ls -la /tmp docs/spec/product/live-session; wc -c docs/spec/product/live-session/*
````
<details><summary>result, 1099 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       18G   16G  2.2G  89% /work/excalidraw
none            7.9G   28K  7.9G   1% /tmp
Filesystem      Inodes   IUsed IFree IUse% Mounted on
/dev/loop0     1179648 1179648     0  100% /work/excalidraw
105M	.
32K	/tmp
53M	/work
/tmp:
total 28
drwxrwxrwt  4 root root   120 Dec 31 09:33 .
drwxr-xr-x 24 root root  4096 Dec 29 15:03 ..
drwx------  2 root root    60 Dec 31 09:30 cc-socks
drwx------  3 root root    80 Dec 31 09:33 claude-0
-rw-r--r--  1 root root 19964 Dec 31 09:33 claude-code-2152645657.diag.log
-rw-r--r--  1 root root     7 Dec 31 09:31 claude-code-2152645657.diag.log.disk-watchdog.pid

docs/spec/product/live-session:
total 20
drwxr-xr-x 2 root root 4096 Dec 31 09:33 .
drwxr-xr-x 4 root root 4096 Dec 31 09:33 ..
-rw-r--r-- 1 root root 1930 Dec 31 09:33 drawing.md
-rw-r--r-- 1 root root  735 Dec 31 09:33 people.md
-rw-r--r-- 1 root root 2299 Dec 31 09:33 session.md
1930 docs/spec/product/live-session/drawing.md
 735 docs/spec/product/live-session/people.md
2299 docs/spec/product/live-session/session.md
4964 total
````
</details>

The cause is inodes rather than bytes: all of them are in use on the repository's filesystem. I'll find out where they are, without deleting anything.


**27. Bash** 
````
mount | grep -E "excalidraw|loop"; find . -xdev | wc -l; find . -xdev -printf '%h\n' | awk -F/ '{print $2"/"$3}' | sort | uniq -c | sort -rn | head; whoami; ls -la . 
````
<details><summary>result, 2751 chars</summary>

````
$XWORK/disk.img on /work/excalidraw type ext4 (rw,relatime)
3590
   1892 .git/objects
   1043 packages/excalidraw
     81 packages/element
     50 dev-docs/docs
     42 /
     37 packages/common
     35 packages/math
     34 packages/sloppy
     26 examples/with-script-in-browser
     23 excalidraw-app/
root
total 676
drwxr-xr-x 16 root root   4096 Dec 31 09:33 .
drwxrwxrwt  6 root root    120 Dec 31 09:30 ..
drwxr-xr-x  3 root root   4096 Dec 31 09:30 .claude
drwxrwxr-x  2 root root   4096 Dec 18 14:38 .codesandbox
-rw-rw-r--  1 root root    343 Dec 18 14:38 .dockerignore
-rw-rw-r--  1 root root    204 Dec 18 14:38 .editorconfig
-rw-rw-r--  1 root root   2106 Dec 18 14:38 .env.development
-rw-rw-r--  1 root root   1699 Dec 18 14:38 .env.production
-rw-rw-r--  1 root root    318 Dec 18 14:38 .env.test
-rw-rw-r--  1 root root    154 Dec 18 14:38 .eslintignore
-rw-rw-r--  1 root root   3046 Dec 18 14:38 .eslintrc.json
drwxr-xr-x  8 root root   4096 Dec 31 09:33 .git
-rw-rw-r--  1 root root     19 Dec 18 14:38 .gitattributes
drwxrwxr-x  4 root root   4096 Dec 18 14:38 .github
-rw-rw-r--  1 root root    300 Dec 18 14:38 .gitignore
drwxrwxr-x  2 root root   4096 Dec 18 14:38 .husky
-rw-rw-r--  1 root root    412 Dec 18 14:38 .lintstagedrc.js
-rw-rw-r--  1 root root      0 Dec 18 14:38 .prettierignore
-rw-rw-r--  1 root root      3 Dec 18 14:38 .watchmanconfig
-rw-rw-r--  1 root root   2332 Dec 31 09:33 AGENTS.md
-rw-rw-r--  1 root root   1722 Dec 31 09:33 CLAUDE.md
-rw-rw-r--  1 root root     91 Dec 18 14:38 CONTRIBUTING.md
-rw-rw-r--  1 root root   1060 Dec 18 14:38 Dockerfile
-rw-rw-r--  1 root root   1067 Dec 18 14:38 LICENSE
-rw-rw-r--  1 root root  12085 Dec 18 14:38 README.md
drwxr-xr-x  2 root root   4096 Dec 31 09:33 ci
-rw-rw-r--  1 root root    116 Dec 18 14:38 crowdin.yml
drwxrwxr-x  5 root root   4096 Dec 18 14:38 dev-docs
-rw-rw-r--  1 root root    571 Dec 18 14:38 docker-compose.yml
drwxr-xr-x  3 root root   4096 Dec 31 09:33 docs
drwxrwxr-x  4 root root   4096 Dec 18 14:38 examples
drwxrwxr-x  8 root root   4096 Dec 18 14:38 excalidraw-app
drwxrwxr-x  2 root root   4096 Dec 18 14:38 firebase-project
-rw-rw-r--  1 root root   4698 Dec 18 14:38 package.json
drwxrwxr-x 11 root root   4096 Dec 18 14:38 packages
-rw-rw-r--  1 root root 508478 Dec 18 14:38 pnpm-lock.yaml
-rw-rw-r--  1 root root    569 Dec 18 14:38 pnpm-workspace.yaml
drwxrwxr-x  3 root root   4096 Dec 18 14:38 public
drwxrwxr-x  5 root root   4096 Dec
... [251 more characters]
````
</details>

**28. Bash** 
````
df -i /work/excalidraw; ls -la /work/excalidraw/.git /work/excalidraw/lost+found 2>&1 | head -30; git -C /work/excalidraw count-objects -v
````
<details><summary>result, 996 chars</summary>

````
Filesystem      Inodes   IUsed IFree IUse% Mounted on
/dev/loop0     1179648 1179648     0  100% /work/excalidraw
ls: cannot access '/work/excalidraw/lost+found': No such file or directory
/work/excalidraw/.git:
total 224
drwxr-xr-x   8 root root   4096 Dec 31 09:33 .
drwxr-xr-x  16 root root   4096 Dec 31 09:33 ..
-rw-r--r--   1 root root    109 Dec 31 09:33 COMMIT_EDITMSG
-rw-r--r--   1 root root     21 Dec 31 09:33 HEAD
drwxr-xr-x   2 root root   4096 Dec 31 09:30 branches
-rw-r--r--   1 root root    160 Dec 31 09:30 config
-rw-r--r--   1 root root     73 Dec 31 09:30 description
drwxr-xr-x   2 root root   4096 Dec 31 09:30 hooks
-rw-r--r--   1 root root 178063 Dec 31 09:33 index
drwxr-xr-x   2 root root   4096 Dec 31 09:30 info
drwxr-xr-x   3 root root   4096 Dec 31 09:30 logs
drwxr-xr-x 260 root root   4096 Dec 31 09:33 objects
drwxr-xr-x   4 root root   4096 Dec 31 09:30 refs
count: 1634
size: 43336
in-pack: 0
packs: 0
size-pack: 0
prune-packable: 0
garbage: 0
size-garbage: 0
````
</details>

**29. Bash** 
````
git diff --quiet HEAD -- ci && rm ci/check-spec.sh ci/spec.markdownlint.json ci/github-workflow.yml && df -i . | tail -1; git repack -d -q; echo "repack $?"; git checkout -q -- ci; echo "restore $?"; df -i . | tail -1; git count-objects -v; git status --short; git fsck --connectivity-only 2>&1 | head -5
````
<details><summary>result, 307 chars</summary>

````
/dev/loop0     1179648 1179645     3  100% /work/excalidraw
repack 0
restore 0
/dev/loop0     1179648 1177763  1885  100% /work/excalidraw
count: 0
size: 0
in-pack: 1634
packs: 1
size-pack: 35991
prune-packable: 0
garbage: 0
size-garbage: 0
?? docs/spec/open.md
?? docs/spec/product/
?? docs/spec/technical/
````
</details>

That worked: nothing was lost and 1,885 inodes are free. Now I'll redo the failed edit and commit.


**30. Bash** 
````
sed -i 's/until you stop it, move the view yourself, or they leave\./until you stop it, move the view or click on the canvas with anything but the laser pointer, or they leave./' docs/spec/product/live-session/people.md && grep -c "laser pointer" docs/spec/product/live-session/people.md && git add docs/spec && git commit -qm "Spec live sessions and shareable links

Code: none (first spec)
````
<details><summary>result, 1509 chars</summary>

````
1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
7f721a4 Spec live sessions and shareable links
Code: none (first spec)


 docs/spec/open.md                         | 65 +++++++++++++++++++++++++++++++
 docs/spec/product/general.md              | 19 +++++++++
 docs/spec/product/live-session/drawing.md | 48 +++++++++++++++++++++++
 docs/spec/product/live-session/people.md  | 22 +++++++++++
 docs/spec/product/live-session/session.md | 58 +++++++++++++++++++++++++++
 docs/spec/product/shareable-link/link.md  | 35 +++++++++++++++++
 docs/spec/technical/general.md            | 13 +++++++
 docs/spec/technical/live-session.md       | 23 +++++++++++
 8 files changed, 283 insertions(+)
c8fbd34 Set up the spec and its check
Spec: none (setup)


 .github/workflows/spec.yml | 15 ++++++++++++++
 AGENTS.md                  |  4 ++++
 CLAUDE.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 138 insertions(+)
/dev/loop0     1179648 1177790  1858  100% /work/excalidraw
````
</details>

The first spec for live sessions and shareable links is on branch `spec` in two commits (setup, then spec), under `docs/spec/`; no product code changed.

- **Not described yet:** the rest of the product, including the editor, local saving, export, libraries and `#url=` links.
- **Self-check:** 6 of the sentences I re-checked against the code were wrong or too broad; I corrected or removed them.
- **Please answer [`docs/spec/open.md`](docs/spec/open.md):** nine possible faults and one list of guesses. Worst: a failed link import after "replace" appears to wipe your drawing. The spec check stays red until the file is gone.
- **Other likely faults:** old `?id=` links ask to replace your drawing but load nothing; a session link with a wrong-length key still looks like a session; a newcomer doesn't see who was already away.
- **Also:** code comments say failed image uploads aren't retried, but the code appears to retry them.
- **Not run:** the app, its tests and Prettier (no dependencies). The spec check ran locally; the CI job hasn't, and it covers all code, so changes elsewhere need `Spec: none (<reason>)`.
- **Disk:** the repository's filesystem ran out of inodes mid-task. I packed git's loose objects (`git repack -d`), briefly removing and restoring my `ci/` files to make room.
- **Check that filesystem:** about 1,860 inodes are free, and I couldn't see what uses the rest, so installing dependencies there will probably fail.
