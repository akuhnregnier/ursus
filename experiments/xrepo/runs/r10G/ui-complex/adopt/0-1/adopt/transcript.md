# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Check the first spec already written in docs/spec/ on this branch"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec ci && cat docs/spec/README.md && git ls-files docs/spec | xargs wc -lc && cat ci/check-spec.sh
````
<details><summary>result, 11354 chars</summary>

````
On branch spec
nothing to commit, working tree clean
ab9aa6f Skills
662e2e2 Set up the spec check and point agents to the spec
216f6e5 Spec: describe live collaboration and shared links
a9e6804 Start
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

docs/spec:
README.md
open.md
product
technical
# The spec

## Four levels

|             | Level          | Says                                                               | Stands in                            | Decided by     |
| ----------- | -------------- | ------------------------------------------------------------------ | ------------------------------------ | -------------- |
| Why         | **Goal**       | who wants what, and what for                                       | `product/`, under `## Goals`         | the owner      |
| What        | **Rule**       | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules`         | the owner      |
| Within what | **Constraint** | what every way of building it has to respect                       | `technical/`, under `## Constraints` | the owner      |
| How         | **Decision**   | a way of building it that was chosen, and the reason               | `technical/`, under `## Decisions`   | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than
... [8854 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw/docs/spec && for f in open.md product/general.md product/collaboration/*.md product/share-links/*.md technical/*.md; do echo "=================== $f"; cat -n $f; done
````
<details><summary>result, 14732 chars</summary>

````
=================== open.md
     1	# Open questions
     2	
     3	## A link that fails to load can empty your drawing
     4	
     5	No entry says what happens when a link can't be loaded.
     6	If the server can't deliver a shared link (after you agreed to replace your drawing), or a link to a drawing file elsewhere can't be read (without any question), the canvas opens empty and that replaces the drawing stored in the browser.
     7	
     8	- Fault: "A link that can't be loaded leaves your drawing as it was." is added after the fix.
     9	- Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."
    10	
    11	## Opening another session link while in a session
    12	
    13	"Joining shows the session's drawing" doesn't cover this.
    14	The address changes to the new link, but you stay in the old session, so copying the address invites people to the wrong one.
    15	
    16	- Fault: "Opening another session link leaves the current session and joins that one." is added after the fix.
    17	- Intended: "While in a session, other session links are ignored.", and the address has to go back.
    18	
    19	## May the key end up in error reports?
    20	
    21	"Servers get drawings only encrypted" speaks of drawings, not of the key.
    22	On the public site, errors are reported to an outside service.
    23	The page address is cut before the `#` there, but the service's library by default also records address changes, which would include the link with its key. This was read from the code, not tried.
    24	
    25	- No: "The key of a link is never sent to any server." is added, once checked and fixed.
    26	- Accepted: "Error reports can contain session and shared links with their keys."
    27	
    28	## A shared link can lack images without saying so
    29	
    30	"A link is a copy of the moment" names no images.
    31	If an image fails to upload, you still get the link, and whoever opens it sees the image missing.
    32	
    33	- Fault: "A link holds all images of the drawing; if one can't be stored, you get a message and no link."
    34	- Intended: "A link may lack images that couldn't be stored."
    35	
    36	## Some images are accepted but can't be shared
    37	
    38	No entry names a size limit.
    39	The canvas accepts an image up to 4 MB, but sharing measures it about a third larger.
    40	Such an image stops a shared link with a general error, and in a session it shows "file too big" and holds bac
... [12232 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw && ls excalidraw-app excalidraw-app/collab excalidraw-app/data excalidraw-app/share excalidraw-app/tests; wc -l excalidraw-app/collab/*.ts* excalidraw-app/data/*.ts excalidraw-app/App.tsx excalidraw-app/share/*.tsx excalidraw-app/app_constants.ts firebase-project/* 2>/dev/null
````
<details><summary>result, 2079 chars</summary>

````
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
  1462 excalidraw-app/collab/Collab.tsx
    55 excalidraw-app/collab/CollabError.tsx
   666 excalidraw-app/collab/Portal.tsx
   138 excalidraw-app/collab/joinAnswers.ts
    81 excalidraw-app/collab/reconnectPacing.ts
   296 excalidraw-app/data/FileManager.ts
   284 excalidraw-app/data/LocalData.ts
    18 excalidraw-app/data/Locker.ts
    51 excalidraw-app/data/TTDStorage.ts
    42 excalidraw-app/data/cacheMermaidChunks.ts
    48 excalidraw-app/data/fileStatusStore.ts
   322 excalidraw-app/data/firebase.ts
    15 excalidraw-app/data/firebaseSDK.ts
   321 excalidraw-app/data/index.ts
   100 excalidraw-app/data/localStorage.ts
    30 excalidraw-app/data/syncable.ts
    39 excalidraw-app/data/tabSync.ts
  1346 excalidraw-app/App.tsx
    56 excalidraw-app/share/QRCode.tsx
   281 excalidraw-app/share/ShareDialog.tsx
    72 excalidraw-app/app_constants.ts
     9 firebase-project/firebase.json
     4 firebase-project/firestore.indexes.json
    10 firebase-project/firestore.rules
    11 firebase-project/storage.rules
  5757 total
````
</details>

**5. Bash** 
````
cd /work/excalidraw/excalidraw-app && sed -n 1,500p collab/Collab.tsx
````
<details><summary>result, 16130 chars</summary>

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
... [13630 more characters]
````
</details>

**6. Bash** 
````
sed -n 500,1000p collab/Collab.tsx
````
<details><summary>result, 16059 chars</summary>

````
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
      return;
    }
    this.askedToReload = true;
    this.excalidrawAPI.setToast({
      message: t("alerts.collabNewerVersion"),
      closable: true,
      duration: Infinity,
    });
  };

  private decryptQueue: Promise<unknown> = Promise.resolve();

  /**
   * Decrypts messages in the order they arrived. Decrypting takes a varying
   * amount of time, and pointer updates sent together (the path up to a
   * click, then the click) only make sense in order.
   */
  private decryptInOrder = (
    ...args: Parameters<Collab["decryptPayload"]>
  ): ReturnType<Collab["decryptPayload"]> => {
    const decrypted = this.decryptQueue.then(() =>
      this.decryptPayload(...args),
    );
    this.decryptQue
... [13559 more characters]
````
</details>

**7. Bash** 
````
sed -n 1000,1462p collab/Collab.tsx
````
<details><summary>result, 14064 chars</summary>

````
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
      fromRoom = false,
    }: {
      /** sent by a member of the room, who sent it to everyone in it */
      fromRoom?: boolean;
    } = {},
  ): ReconciledExcalidrawElement[] => {
    const appState = this.excalidrawAPI.getAppState();

    const existingElements = this.getSceneElementsIncludingDeleted();

    // NOTE ideally we restore _after_ reconciliation but we can't do that
    // as we'd regenerate even elements such as appState.newElement which would
    // break the state
    remoteElements = restoreElements(remoteElements, exist
... [11564 more characters]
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
sed -n 1,620p App.tsx
````
<details><summary>result, 19823 chars</summary>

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
... [17323 more characters]
````
</details>

**10. Bash** 
````
sed -n 620,1346p App.tsx
````
<details><summary>result, 22469 chars</summary>

````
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

        if (isBrowserStorageStateNewer(STORAGE_KEYS.VERSION_FILES)) {
          const elements = excalidrawAPI.getSceneElementsIncludingDeleted();
          const currFiles = excalidrawAPI.getFiles();
          const fileIds =
            elements?.reduce((acc, element) => {
              if (
                isInitializedImageElement(element) &&
                // only load and update images that aren't already loaded
                !currFiles[element.fileId]
              ) {
                return acc.concat(element.fileId);
              }
              return acc;
            }, [] as FileId[]) || [];
          if (fileIds.length) {
            LocalData.fileStorage
              .getFiles(fileIds)
              .then(({ loadedFiles, erroredFiles }) => {
                if (loadedFiles.length) {
                  excalidrawAPI.addFiles(loadedFiles);
                }
                updateStaleImageStatuses({
                  excalidrawAPI,
                  erroredFiles,
                  elements: excalidrawAPI.getSceneElementsIncludingDeleted(),
                });
              });
          }
        }
      }
    }, SYNC_BROWSER_TABS_TIMEOUT);

    const onUnload = () => {
      LocalData.flushSave();
    };

    const visibilityChange = (event: FocusEvent | Event) => {
      if (event.type === EVENT.BLUR || document.hidden) {
        LocalData.flushSave();
      }
      if (
        event.type === EVENT.VISIBILITY_CHANGE ||
        event.type === EVENT.FOCUS
      ) {
        syncData();
      }
    };

    window.addEventListener(EVENT.HASHCHANGE, onHashChange, false);
    window.addEventListener(EVENT.UNLOAD, onUnload, false);
    window.addEventListener(EVENT.BLUR, visibilityChange, false);
    document.addEventListener(EVENT.VISIBILITY_CHANGE, visibilityChange, false);
    window.addEventListener(EVENT.FOCUS, visibilityChange, false);
    return () => {
      window.removeEventListener(EVENT.HASHCHANGE, onHashChange, false);
      window.removeEventListener(EVENT.UNLOAD, onUnload, false);
      window.removeEventListener(EVENT.BLUR, visibilityChange, false);
      window.removeEventListener(EVEN
... [19969 more characters]
````
</details>

**11. Bash** 
````
cat data/index.ts data/firebase.ts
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

**12. Bash** 
````
cat data/FileManager.ts data/LocalData.ts data/syncable.ts data/localStorage.ts data/tabSync.ts
````
<details><summary>result, 20943 chars</summary>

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
... [18443 more characters]
````
</details>

**13. Bash** 
````
cat share/ShareDialog.tsx app_constants.ts collab/joinAnswers.ts collab/reconnectPacing.ts collab/CollabError.tsx sentry.ts; cat ../firebase-project/*.rules ../.env.production
````
<details><summary>result, 24516 chars</summary>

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
... [22016 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/packages && cat excalidraw/data/reconcile.ts; grep -n "bumpElementVersions" -A50 excalidraw/data/restore.ts | head -70; grep -n "export const serializeAsJSON" -A40 excalidraw/data/json.ts; grep -n "clearElementsForDatabase\|clearElementsForExport\|_clearElements\|export const getNonDeletedElements" -B2 -A8 element/src/index.ts; grep -n "viewBackgroundColor\|gridSize\|gridStep\|gridMode\|lockedMultiSelections\|name:" excalidraw/appState.ts
````
<details><summary>result, 7823 chars</summary>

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
... [5323 more characters]
````
</details>

**15. Bash** 
````
grep -rn "userToFollow\|onUserFollow\|maybeUnfollow\|unfollow" excalidraw/components/App.tsx | head -60; grep -rn "userState\|IDLE\|AWAY" excalidraw --include=*.ts* | grep -v test | grep -v "i18n\|locales" | head -30; grep -rn "selectedElementIds\|username" excalidraw/renderer/interactiveScene.ts excalidraw/clients.ts | head -30; grep -rn "isCollaborating" excalidraw/components/App.tsx | head -20
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (948KB). Full output saved to: /root/.claude/projects/-work-excalidraw/175afe10-dc3c-408b-b309-690a568563c7/tool-results/bvq5xfzhq.txt

Preview (start and end):
686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
4866:  /** emits a follow/unfollow intent to the host (which owns the
4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
4870:    this.onUserFollowEmitter.trigger(payload);
4871:    this.props.onUserFollow?.(payload);
4878:    if (this.props.userToFollow) {
4880:        userToFollow: this.props.userToFollow,
[… 946.1KB omitted …]
AGVtc2NyaXB0ZW46Om1lbW9yeV92aWV3PGxvbmc+AGVtc2NyaXB0ZW46Om1lbW9yeV92aWV3PHVuc2lnbmVkIGxvbmc+AGVtc2NyaXB0ZW46Om1lbW9yeV92aWV3PGludDhfdD4AZW1zY3JpcHRlbjo6bWVtb3J5X3ZpZXc8dWludDhfdD4AZW1zY3JpcHRlbjo6bWVtb3J5X3ZpZXc8aW50MTZfdD4AZW1zY3JpcHRlbjo6bWVtb3J5X3ZpZXc8dWludDE2X3Q+AGVtc2NyaXB0ZW46Om1lbW9yeV92aWV3PGludDMyX3Q+AGVtc2NyaXB0ZW46Om1lbW9yeV92aWV3PHVpbnQzMl90PgBlbXNjcmlwdGVuOjptZW1vcnlfdmlldzxmbG9hdD4AZW1zY3JpcHRlbjo6bWVtb3J5X3ZpZXc8ZG91YmxlPgBlbXNjcmlwdGVuOjptZW1vcnlfdmlldzxsb25nIGRvdWJsZT4ATjEwZW1zY3JpcHRlbjExbWVtb3J5X3ZpZXdJZUVFAE4xMGVtc2NyaXB0ZW4xMW1lbW9yeV92aWV3SWRFRQBOMTBlbXNjcmlwdGVuMTFtZW1vcnlfdmlld0lmRUUATjEwZW1zY3JpcHRlbjExbWVtb3J5X3ZpZXdJbUVFAE4xMGVtc2NyaXB0ZW4xMW1lbW9yeV92aWV3SWxFRQBOMTBlbXNjcmlwdGVuMTFtZW1vcnlfdmlld0lqRUUATjEwZW1zY3JpcHRlbjExbWVtb3J5X3ZpZXdJaUVFAE4xMGVtc2NyaXB0ZW4xMW1lbW9yeV92aWV3SXRFRQBOMTBlbXNjcmlwdGVuMTFtZW1vcnlfdmlld0lzRUUATjEwZW1zY3JpcHRlbjExbWVtb3J5X3ZpZXdJaEVFAE4xMGVtc2NyaXB0ZW4xMW1lbW9yeV92aWV3SWFFRQBOMTBlbXNjcmlwdGVuMTFtZW1vcnlfdmlld0ljRUUATlN0M19fMjEyYmFzaWNfc3RyaW5nSXdOU18xMWNoYXJfdHJhaXRzSXdFRU5TXzlhbGxvY2F0b3JJd0VFRUUATlN0M19fMjEyYmFzaWNfc3RyaW5nSWhOU18xMWNoYXJfdHJhaXRzSWhFRU5TXzlhbGxvY2F0b3JJaEVFRUU=`);
excalidraw/clients.ts:223:    const username = collaborator.username || "";
excalidraw/clients.ts:225:    if (!isOutOfBounds && username) {
excalidraw/clients.ts:232:      const measure = context.measureText(username);
excalidraw/clients.ts:261:        username,
2455:                            isCollaborating={this.props.isCollaborating}
</persisted-output>
````
</details>

**16. Bash** 
````
cd /work/excalidraw && grep -rn "deleteObject\|deleteDoc\|method: \"DELETE\"" excalidraw-app --include=*.ts* ; grep -rn "startCollaboration\|onExportToBackend\|onCollabDialogOpen\|LiveCollaboration\|isCollabEnabled\|isCollaborationEnabled\|shareDialogStateAtom" excalidraw-app --include=*.tsx | grep -v "tests\|^excalidraw-app/collab/Collab.tsx"; grep -rn "onExportToBackend" packages/excalidraw/components/*.tsx; cat excalidraw-app/components/AppMainMenu.tsx | sed -n 20,80p; cat excalidraw-app/components/AppWelcomeScreen.tsx | sed -n 40,100p
````
<details><summary>result, 6307 chars</summary>

````
excalidraw-app/App.tsx:3:  LiveCollaborationTrigger,
excalidraw-app/App.tsx:133:import { ShareDialog, shareDialogStateAtom } from "./share/ShareDialog";
excalidraw-app/App.tsx:333:    const scene = await opts.collabAPI.startCollaboration(roomLinkData);
excalidraw-app/App.tsx:409:  const [, setShareDialogState] = useAtom(shareDialogStateAtom);
excalidraw-app/App.tsx:779:  const onExportToBackend = async (
excalidraw-app/App.tsx:844:  const onCollabDialogOpen = useCallback(
excalidraw-app/App.tsx:977:              onExportToBackend,
excalidraw-app/App.tsx:1041:                <LiveCollaborationTrigger
excalidraw-app/App.tsx:1054:          onCollabDialogOpen={onCollabDialogOpen}
excalidraw-app/App.tsx:1056:          isCollabEnabled={isCollabAvailable}
excalidraw-app/App.tsx:1061:          onCollabDialogOpen={onCollabDialogOpen}
excalidraw-app/App.tsx:1062:          isCollabEnabled={isCollabAvailable}
excalidraw-app/App.tsx:1111:          onExportToBackend={async () => {
excalidraw-app/App.tsx:1114:                await onExportToBackend(
excalidraw-app/share/ShareDialog.tsx:32:export const shareDialogStateAtom = atom<
excalidraw-app/share/ShareDialog.tsx:53:  onExportToBackend: OnExportToBackend;
excalidraw-app/share/ShareDialog.tsx:192:            collabAPI.startCollaboration(null);
excalidraw-app/share/ShareDialog.tsx:224:                await props.onExportToBackend();
excalidraw-app/share/ShareDialog.tsx:257:  onExportToBackend: OnExportToBackend;
excalidraw-app/share/ShareDialog.tsx:259:  const [shareDialogState, setShareDialogState] = useAtom(shareDialogStateAtom);
excalidraw-app/share/ShareDialog.tsx:277:      onExportToBackend={props.onExportToBackend}
excalidraw-app/components/AppMainMenu.tsx:20:  onCollabDialogOpen: () => any;
excalidraw-app/components/AppMainMenu.tsx:22:  isCollabEnabled: boolean;
excalidraw-app/components/AppMainMenu.tsx:33:      {props.isCollabEnabled && (
excalidraw-app/components/AppMainMenu.tsx:34:        <MainMenu.DefaultItems.LiveCollaborationTrigger
excalidraw-app/components/AppMainMenu.tsx:36:          onSelect={() => props.onCollabDialogOpen()}
excalidraw-app/components/AppWelcomeScreen.tsx:10:  onCollabDialogOpen: () => any;
excalidraw-app/components/AppWelcomeScreen.tsx:11:  isCollabEnabled: boolean;
excalidraw-app/components/AppWelcomeScreen.tsx:62:          {props.isCollabEnabled && (
excalidraw-app/components/AppWelcomeScreen.tsx:63:            <WelcomeScreen.Center.MenuItemLiveCollaborationTrigger
excalidraw-app/com
... [3807 more characters]
````
</details>

I'm checking the spec: I've read the app code, and next I'm checking the rules that depend on the editor package (following, merging, undo, idle status).


**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw && sed -n 4860,4920p components/App.tsx; grep -n "maybeUnfollowRemoteUser\|stopFollowing\|emitUserFollow" components/App.tsx components/*.tsx; grep -rn "UserIdleState\.\|userState ===" --include=*.ts* . ../common/src | grep -v test; sed -n 140,290p clients.ts
````
<details><summary>result, 6804 chars</summary>

````
      fit: "scale-down",
      animation: { duration: 300 },
      offsets: { ui: true },
    });
  };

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
   * adds supplied files to existing files in the appState.
   * NOTE if file already exists in editor state, the file data is not updated
   * */
  public addFiles: ExcalidrawImperativeAPI["addFiles"] = withBatchedUpdates(
    (files) => {
      const { addedFiles } = this.addMissingFiles(files);

      this.clearImageShapeCache(addedFiles);
      this.scene.triggerUpdate();

      this.addNewImagesToImageCache();
    },
  );

  private addMissingFiles = (
    files: BinaryFiles | BinaryFileData[],
    replace = false,
  ) => {
    const nextFiles = replace ? {} : { ...this.files };
    const addedFiles: BinaryFiles = {};
components/App.tsx:4869:  public emitUserFollowIntent = (payload: OnUserFollowedPayload) => {
components/App.tsx:4879:      this.emitUserFollowIntent({
components/App.tsx:4869:  public emitUserFollowIntent = (payload: OnUserFollowedPayload) => {
components/App.tsx:4879:      this.emitUserFollowIntent({
./clients.ts:143:      userState === UserIdleState.IDLE ||
./clients.ts:144:      userState === UserIdleState.AWAY;
    const userState = collaborator.userState;
    const isInactive =
      isOutOfBounds ||
      userState === UserIdleState.IDLE ||
      userState === UserIdleState.AWAY;

    if (isInactive) {
      context.globalAlpha = 0.3;
    }

    if (cursor.button === "down") {
      context.beginPath();
      contex
... [4304 more characters]
````
</details>

**18. Bash** 
````
sed -n '/clearAppStateForDatabase\|const _clearAppStateForStorage/,+25p' appState.ts | tail -40; grep -n "captureUpdate\|NEVER\|snapshot" ../element/src/store.ts | head -30; grep -n "newElement\|editingTextElement\|resizingElement" data/restore.ts | head; cat ../element/src/sizeHelpers.ts | sed -n '/isInvisiblySmallElement/,+20p'; grep -rn "alerts.invalid\|collabStopOverridePrompt\|desc_exitSession\|collabSaveFailed\|importBackendFailed\|fileTooBig\|couldNotCreate" locales/en.json; grep -n '"invalidEncryptionKey\|"desc_privacy' -r locales/en.json
````
<details><summary>result, 3303 chars</summary>

````
  for (const key of Object.keys(appState) as (keyof typeof appState)[]) {
    const propConfig = APP_STATE_STORAGE_CONF[key];
    if (propConfig?.[exportType]) {
      const nextValue = appState[key];

      // https://github.com/microsoft/TypeScript/issues/31445
      (stateForExport as any)[key] = nextValue;
    }
  }
  return stateForExport;
};

export const clearAppStateForLocalStorage = (appState: Partial<AppState>) => {
  return _clearAppStateForStorage(appState, "browser");
export const clearAppStateForDatabase = (appState: Partial<AppState>) => {
  return _clearAppStateForStorage(appState, "server");
};

export const isEraserActive = ({
  activeTool,
}: {
  activeTool: AppState["activeTool"];
}) => activeTool.type === "eraser";

export const isHandToolActive = ({
  activeTool,
}: {
  activeTool: AppState["activeTool"];
}) => {
  return activeTool.type === "hand";
};

/**
 * The device the wheel mappings follow for the given preference.
 *
 * `auto` is meant to detect the device from the wheel events themselves
 * (line vs. pixel delta modes, whole vs. fractional deltas, one vs. two axes
 * moving, event cadence and momentum tails). That is not implemented yet, so
 * it resolves to `trackpad` — the mapping the editor has always had, and the
 * default to keep until detection exists.
grep: ../element/src/store.ts: No such file or directory
export const isInvisiblySmallElement = (
  element: ExcalidrawElement,
): boolean => {
  if (isLinearElement(element) || isFreeDrawElement(element)) {
    return (
      element.points.length < 2 ||
      (element.points.length === 2 &&
        isArrowElement(element) &&
        pointsEqual(
          element.points[0],
          element.points[element.points.length - 1],
          INVISIBLY_SMALL_ELEMENT_SIZE,
        ))
    );
  }

  return element.width === 0 && element.height === 0;
};

/**
 * Makes a perfect shape or diagonal/horizontal/vertical line
287:    "couldNotCreateShareableLink": "Couldn't create shareable link.",
288:    "couldNotCreateShareableLinkTooBig": "Couldn't create shareable link: the scene is too big",
290:    "importBackendFailed": "Importing from backend failed.",
297:    "collabStopOverridePrompt": "Stopping the session will overwrite your previous, locally stored drawing. Are you sure?\n\n(If you want to keep your local drawing, simply close the browser tab instead.)",
313:    "fileTooBig": "File is too big. Maximum allowed size is {{maxSize}}.",
321:    "collabSaveFailed": "Couldn't sa
... [803 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages && grep -rn "resizingElement" excalidraw --include=*.ts* | grep -v test | head -30; grep -rn "requestUnfollow\|maybeUnfollow" excalidraw --include=*.ts* | grep -v test; grep -rn "IDLE_THRESHOLD =\|ACTIVE_THRESHOLD =\|MAX_ALLOWED_FILE_BYTES =" common/src; grep -n "collabNewerVersion" excalidraw/locales/en.json; grep -n "public resetScene\|private resetScene = \|resetScene = withBatchedUpdates" -A30 excalidraw/components/App.tsx; grep -rn "renderJSONExportDialog" -A12 excalidraw/components/LayerUI.tsx; grep -rn "userState" excalidraw/components excalidraw/actions
````
<details><summary>result, 5000 chars</summary>

````
excalidraw/actions/actionHistory.tsx:35:    !appState.resizingElement &&
excalidraw/data/reconcile.ts:34:    (local.id === localAppState.resizingElement?.id ||
excalidraw/appState.ts:157:    resizingElement: null,
excalidraw/appState.ts:315:  resizingElement: { browser: false, export: false, server: false },
excalidraw/types.ts:337:  resizingElement: NonDeletedExcalidrawElement | null;
excalidraw/components/App.tsx:2335:          this.state.resizingElement ||
excalidraw/components/App.tsx:3365:      resizingElement: null,
excalidraw/components/App.tsx:9618:        resizingElement,
excalidraw/components/App.tsx:9632:        resizingElement: null,
excalidraw/components/App.tsx:10177:      if (resizingElement) {
excalidraw/components/App.tsx:10181:      if (resizingElement && isInvisiblySmallElement(resizingElement)) {
excalidraw/components/App.tsx:10186:            .filter((el) => el.id !== resizingElement.id),
excalidraw/components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
excalidraw/components/hyperlink/Hyperlink.tsx:302:    appState.resizingElement ||
excalidraw/components/ElementCanvasButtons.tsx:46:    appState.resizingElement ||
excalidraw/actions/actionNavigate.tsx:37:      app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:154:    app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:207:    app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:260:    app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:336:    app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:379:    app.requestUnfollow();
excalidraw/actions/actionCanvas.tsx:418:    app.requestUnfollow();
excalidraw/types.ts:1376:  requestUnfollow: App["requestUnfollow"];
excalidraw/components/App.tsx:4877:  public requestUnfollow = () => {
excalidraw/components/App.tsx:7710:      this.requestUnfollow();
excalidraw/components/App.viewport.ts:782:    this.app.requestUnfollow();
excalidraw/components/App.viewport.ts:880:    this.app.requestUnfollow();
common/src/constants.ts:523:export const IDLE_THRESHOLD = 60_000;
common/src/constants.ts:525:export const ACTIVE_THRESHOLD = 3_000;
294:    "collabNewerVersion": "A collaborator is on a newer version of Excalidraw. Reload the page to keep collaborating.",
3555:  private resetScene = withBatchedUpdates(
3556-    (opts?: { resetLoadingState: boolean }) => {
3557-      this.elementRenderOverrides = new Map();
3558-      this.elementRenderOffsets = new Map();
3559-  
... [2500 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages && grep -rln "class Store" . --include=*.ts | grep -v node_modules; grep -n "IMMEDIATELY\|NEVER\|public scheduleAction\|private.*snapshot\|clear()" element/src/store.ts* 2>/dev/null | head; grep -n "updateScene = \|public updateScene" -A50 excalidraw/components/App.tsx | head -70; cat excalidraw/history.ts 2>/dev/null | head -5; ls history/src
````
<details><summary>result, 2709 chars</summary>

````
./history/src/store.ts
./history/src/storeSnapshot.ts
4957:  public updateScene = withBatchedUpdates(
4958-    <K extends keyof AppState>(sceneData: {
4959-      elements?: SceneData["elements"];
4960-      appState?: Pick<AppState, K> | null;
4961-      collaborators?: SceneData["collaborators"];
4962-      /**
4963-       *  Controls which updates should be captured by the `Store`. Captured updates are emmitted and listened to by other components, such as `History` for undo / redo purposes.
4964-       *
4965-       *  - `CaptureUpdateAction.IMMEDIATELY`: Updates are immediately undoable. Use for most local updates.
4966-       *  - `CaptureUpdateAction.NEVER`: Updates never make it to undo/redo stack. Use for remote updates or scene initialization.
4967-       *  - `CaptureUpdateAction.EVENTUALLY`: Updates will be eventually be captured as part of a future increment.
4968-       *
4969-       * Check [API docs](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/props/excalidraw-api#captureUpdate) for more details.
4970-       *
4971-       * @default CaptureUpdateAction.EVENTUALLY
4972-       */
4973-      captureUpdate?: SceneData["captureUpdate"];
4974-      /**
4975-       * Smooth out a collaborator's moves, resizes, rotations and changes
4976-       * to line points. Only rendering is animated; the scene updates
4977-       * immediately.
4978-       *
4979-       * Pass `true` for elements alone. To move a held cursor with them,
4980-       * first call `updateCollaboratorPointer()` with `withScene: true`,
4981-       * then pass `{ collaboratorId }` with the same socket ID.
4982-       *
4983-       * @default false
4984-       */
4985-      animateTransforms?: boolean | { collaboratorId: SocketId };
4986-    }) => {
4987-      const { elements, appState, captureUpdate, animateTransforms } =
4988-        sceneData;
4989-      // collaborators are part of the app state, and some hosts pass them
4990-      // as such
4991-      const collaborators =
4992-        sceneData.collaborators ??
4993-        (appState as Partial<AppState> | null | undefined)?.collaborators;
4994-
4995-      if (captureUpdate) {
4996-        const nextElements = elements ? elements : undefined;
4997-        const observedAppState = appState
4998-          ? getObservedAppState({
4999-              ...this.store.snapshot.appState,
5000-              ...appState,
5001-            })
5002-          : undefined;
5003-
5004-        this.store.scheduleMicroAction({
5005
... [209 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages/excalidraw && sed -n 120,145p components/App.selectionTool.ts; sed -n 7698,7715p components/App.tsx; sed -n 776,786p components/App.viewport.ts; sed -n 874,884p components/App.viewport.ts; sed -n 228,232p components/LayerUI.tsx; grep -n "const elements\b\|elements={\|elements = " components/LayerUI.tsx | head; grep -rn "idle\|away" components/UserList.tsx actions/actionNavigate.tsx | head
````
<details><summary>result, 2598 chars</summary>

````
      }

      const elementsMap = this.app.scene.getNonDeletedElementsMap();
      const selectedElements = this.app.scene.getSelectedElements(
        this.app.state,
      );

      const transformHandle = this.getTransformHandleAt(
        selectedElements,
        pointerDownState.origin.x,
        pointerDownState.origin.y,
        event.pointerType,
      );
      if (transformHandle) {
        // (in the crop editor, the handles crop the image rather than resize it)
        if (transformHandle.element && !this.app.state.croppingElementId) {
          this.app.setState({ resizingElement: transformHandle.element });
        }
        pointerDownState.resize.handleType =
          transformHandle.transformHandleType;
      }
      if (pointerDownState.resize.handleType) {
        pointerDownState.resize.isResizing = true;
        pointerDownState.resize.offset = tupleToCoors(
          getResizeOffsetXY(
            pointerDownState.resize.handleType,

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
      }
      return;
    }

    // the view is about to show something other than what the followed
    // user sees
    this.app.requestUnfollow();

    const viewportUpdate = getConstrainedTargetViewport(
      this.app.state,
      bounds,
      this.app.setState({ shouldCacheIgnoreZoom: false });
    }
    this.cancelTransition();
    if (!opts?.preserveScrollConstraintsSnapBack) {
      AnimationController.cancel(this.snapBackAnimationKey);
    }
    this.app.requestUnfollow();

    this.app.setState((prevState, props) => {
      const update =
        typeof state === "function" ? state(prevState, props) : state;
  const [eyeDropperState, setEyeDropperState] = useAtom(activeEyeDropperAtom);

  const renderJSONExportDialog = () => {
    if (!UIOptions.canvasActions.export) {
      return null;
237:        elements={elements}
258:        elements={elements}
932:          elements={elements}
c
... [98 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw && python3 -I - <<'EOF'
def sub(f, old, new):
    p='docs/spec/'+f; s=open(p).read(); assert s.count(old)==1,(f,old); open(p,'w').write(s.replace(old,new))
c='product/collaboration/'
sub(c+'saving.md','A tab that is shown again or gets its network back tries within a few seconds.','A tab that is shown again, or a visible one whose network comes back, tries within a few seconds.')
sub(c+'working-together.md','A member who stops moving the pointer for a minute is shown as idle, and one whose tab is hidden as away.','The pointer of a member who stops moving it for a minute, or whose tab is hidden, is shown faded.')
sub(c+'working-together.md','What one member draws or changes shows up at the others without any action of theirs.','Shapes, text and images that one member adds or changes show up at the others without any action of theirs.')
sub(c+'working-together.md','### Undo doesn\'t record what others did\n\nWhat arrives from other members doesn\'t enter your undo history.','### Undo doesn\'t record what others change meanwhile\n\nWhat other members change while you are in the session doesn\'t enter your undo history.')
sub('product/share-links/links.md','### Opening a link asks before it replaces your drawing','### A drawing from a link replaces yours only after asking')
sub('technical/general.md','Live sessions need a relay server, shared links a storage service for drawings, and both a file storage.','Live sessions need a relay server and a database for their drawings, shared links a storage service for drawings, and both a file storage.')
sub('open.md','## Opening another session link while in a session','''## Undo after joining can empty the session for everybody

"Undo doesn't record what others change meanwhile" leaves out the drawing you find on joining.
If you enter a session link in a tab where the app is already open, and no other member is there, the loaded drawing counts as your own step: undo removes it, also from what is saved. This was read from the code, not tried.

- Fault: "Undo never removes the drawing you found on joining." is added after the fix.
- Intended: "Undo right after joining can remove the session's drawing."

## Opening another session link while in a session''')
EOF
git diff --stat
grep -n "IMMEDIATELY\|resetScene()\|pauseSave\|replaceState" excalidraw-app/App.tsx excalidraw-app/collab/Collab.tsx
grep -n "public clear\b\|clear()\|scheduleMicroAction(\|private resetStore\|resetStore = " -A3 packages/history/src/store.ts packages/excalidraw/components/App.tsx | head -40
grep -n "<LayerUI" -A8 packages/excalidraw/components/App.tsx | grep elements
````
<details><summary>result, 3341 chars</summary>

````
 docs/spec/open.md                                   | 8 ++++++++
 docs/spec/product/collaboration/saving.md           | 2 +-
 docs/spec/product/collaboration/working-together.md | 8 ++++----
 docs/spec/product/share-links/links.md              | 2 +-
 docs/spec/technical/general.md                      | 2 +-
 5 files changed, 15 insertions(+), 7 deletions(-)
excalidraw-app/App.tsx:286:        window.history.replaceState({}, APP_NAME, window.location.origin);
excalidraw-app/App.tsx:303:      window.history.replaceState({}, APP_NAME, window.location.origin);
excalidraw-app/App.tsx:306:    window.history.replaceState({}, APP_NAME, window.location.origin);
excalidraw-app/App.tsx:591:              captureUpdate: CaptureUpdateAction.IMMEDIATELY,
excalidraw-app/collab/Collab.tsx:640:    LocalData.pauseSave("collaboration");
excalidraw-app/collab/Collab.tsx:696:      this.excalidrawAPI.resetScene();
excalidraw-app/collab/Collab.tsx:980:      this.excalidrawAPI.resetScene();
packages/history/src/store.ts:75:  public scheduleMicroAction(
packages/history/src/store.ts-76-    params:
packages/history/src/store.ts-77-      | {
packages/history/src/store.ts-78-          action: CaptureUpdateActionType;
--
packages/history/src/store.ts:164:  public clear(): void {
packages/history/src/store.ts-165-    this.snapshot = StoreSnapshot.empty();
packages/history/src/store.ts-166-    this.scheduledMacroActions = new Set();
packages/history/src/store.ts-167-  }
--
packages/excalidraw/components/App.tsx:3314:    gesture.pointers.clear();
packages/excalidraw/components/App.tsx-3315-    gesture.lastCenter = null;
packages/excalidraw/components/App.tsx-3316-    gesture.initialDistance = null;
packages/excalidraw/components/App.tsx-3317-    gesture.initialScale = null;
--
packages/excalidraw/components/App.tsx:3331:    this.flowchart.clear();
packages/excalidraw/components/App.tsx-3332-
packages/excalidraw/components/App.tsx-3333-    // These components install their own DOM listeners rather than going
packages/excalidraw/components/App.tsx-3334-    // through App's input handlers, so they must be explicitly unmounted.
--
packages/excalidraw/components/App.tsx:3377:    this.selection.clear();
packages/excalidraw/components/App.tsx-3378-    if (!this.isInteractionEnabled()) {
packages/excalidraw/components/App.tsx-3379-      this.setState({ originSnapOffset: null });
packages/excalidraw/components/App.tsx-3380-      this.cursor.reset();
--
packages/excalidraw/components/App.tsx:3480
... [841 more characters]
````
</details>

**23. Bash** 
````
cd /work/excalidraw/packages/history/src && sed -n 75,265p store.ts; grep -n "isEmpty\|maybeClone\|public static empty\|detectChangedElements\|createElementsSnapshot" -A10 storeSnapshot.ts | head -90; grep -n "public record" -A30 history.ts
````
<details><summary>result, 9525 chars</summary>

````
  public scheduleMicroAction(
    params:
      | {
          action: CaptureUpdateActionType;
          elements: readonly ExcalidrawElement[] | undefined;
          appState: HistoryAppState | ObservedAppState | undefined;
        }
      | {
          action: typeof CaptureUpdateAction.IMMEDIATELY;
          change: StoreChange;
          delta: StoreDelta;
        }
      | {
          action:
            | typeof CaptureUpdateAction.NEVER
            | typeof CaptureUpdateAction.EVENTUALLY;
          change: StoreChange;
        },
  ) {
    const { action } = params;

    let change: StoreChange;

    if ("change" in params) {
      change = params.change;
    } else {
      // immediately create an immutable change of the scheduled updates,
      // compared to the current state, so that they won't mutate later on during batching
      // also, we have to compare against the current state,
      // as comparing against the snapshot might include yet uncomitted changes (i.e. async freedraw / text / image, etc.)
      const currentSnapshot = StoreSnapshot.create(
        this.app.scene.getElementsMapIncludingDeleted(),
        this.app.state,
      );

      const scheduledSnapshot = currentSnapshot.maybeClone(
        action,
        // let's sync invalid indices first, so that we could detect this change
        // also have the synced elements immutable, so that we don't mutate elements,
        // that are already in the scene, otherwise we wouldn't see any change
        params.elements
          ? syncInvalidIndicesImmutable(params.elements)
          : undefined,
        params.appState,
      );

      change = StoreChange.create(currentSnapshot, scheduledSnapshot);
    }

    const delta = "delta" in params ? params.delta : undefined;

    this.scheduledMicroActions.push(() =>
      this.processAction({
        action,
        change,
        delta,
      }),
    );
  }

  /**
   * Performs the incoming `CaptureUpdateAction` and emits the corresponding `StoreIncrement`.
   * Emits `DurableStoreIncrement` when action is "capture", emits `EphemeralStoreIncrement` otherwise.
   *
   * @emits StoreIncrement
   */
  public commit(
    elements: SceneElementsMap | undefined,
    appState: HistoryAppState | ObservedAppState | undefined,
  ): void {
    // execute all scheduled micro actions first
    // similar to microTasks, there can be many
    this.flushMicroActions();

    try {
      // execute a single scheduled "macro" function
      // simi
... [7025 more characters]
````
</details>

**24. Bash** 
````
grep -n "private processAction" -A45 store.ts
````
<details><summary>result, 1494 chars</summary>

````
275:  private processAction(
276-    params:
277-      | {
278-          action: CaptureUpdateActionType;
279-          elements: SceneElementsMap | undefined;
280-          appState: HistoryAppState | ObservedAppState | undefined;
281-        }
282-      | {
283-          action: CaptureUpdateActionType;
284-          change: StoreChange;
285-          delta: StoreDelta | undefined;
286-        },
287-  ) {
288-    const { action } = params;
289-
290-    // perf. optimisation, since "EVENTUALLY" does not update the snapshot,
291-    // so if nobody is listening for increments, we don't need to even clone the snapshot
292-    // as it's only needed for `StoreChange` computation inside `EphemeralIncrement`
293-    if (
294-      action === CaptureUpdateAction.EVENTUALLY &&
295-      !this.onStoreIncrementEmitter.subscribers.length
296-    ) {
297-      return;
298-    }
299-
300-    let nextSnapshot: StoreSnapshot | null;
301-
302-    if ("change" in params) {
303-      nextSnapshot = this.applyChangeToSnapshot(params.change);
304-    } else {
305-      nextSnapshot = this.maybeCloneSnapshot(
306-        action,
307-        params.elements,
308-        params.appState,
309-      );
310-    }
311-
312-    if (!nextSnapshot) {
313-      // don't continue if there is not change detected
314-      return;
315-    }
316-
317-    const change = "change" in params ? params.change : undefined;
318-    const delta = "delta" in params ? params.delta : undefined;
319-
320-    try {
````
</details>

The one likely fault I found holds up in the history code. Now I'm writing the verdict list and committing the corrections.


**25. Bash** 
````
cd /work/excalidraw && cat > /tmp/verdicts.py <<'EOF'
import re,glob
A='excalidraw-app/';C=A+'collab/Collab.tsx:';P=A+'collab/Portal.tsx:';App=A+'App.tsx:';D=A+'data/index.ts:';F=A+'data/firebase.ts:';S=A+'share/ShareDialog.tsx:'
def g(f,pat):
    for i,l in enumerate(open(f),1):
        if pat in l: return f"{f}:{i}"
    raise SystemExit((f,pat))
c=A+'collab/Collab.tsx';a=A+'App.tsx';d=A+'data/index.ts';fb=A+'data/firebase.ts';p=A+'collab/Portal.tsx';pk='packages/excalidraw/'
ev=[g(d,'RE_COLLAB_LINK ='),g(a,'getCollaborationLinkData(window'),g('firebase-project/firestore.rules','allow get, write'),
g(d,'const { encryptedBuffer') if False else g(d,'await compressData('),g(d,'url.hash = `json'),g('firebase-project/storage.rules','allow get, write'),
g(c,'this.saveCollabRoomToFirebase(getSyncableElements(elements))'),g(fb,'export const loadFromFirebase'),g(fb,'await runTransaction'),
g(c,'is longer than'),g(c,'!this.state.dialogNotifiedErrors'),g(c,'private beforeUnload'),g(A+'collab/reconnectPacing.ts','visible: {'),g(A+'collab/reconnectPacing.ts','hidden: {'),g(A+'collab/reconnectPacing.ts','const canReconnectNow'),g(c,'private resyncFromStorage'),
g(c,'getSceneElements().map'),g(c,'remove deleted elements'),g(a,'roomLinkData ||'),g(c,'this.excalidrawAPI.resetScene();'),g(c,'this.socketInitializationTimer = window'),g(c,'LocalData.pauseSave'),g(A+'data/LocalData.ts','static isSavePaused'),g(c,'collabStopOverridePrompt'),g(c,'resetBrowserStateVersions();'),g(c,'} else if (window.confirm'),g(c,'this.saveCollabRoomToFirebase('),g(a,'collabAPI.stopCollaboration(false)'),g(d,'match[2].length !== 22'),g(a,'isRunningInIframe()'),g(a,'!isCollabDisabled && (!isOffline'),g(c,'getRandomUsername()'),g(c,'saveUsernameToLocalStorage(username)'),
g(c,'setCollaborators(sockets'),g(pk+'clients.ts','const username'),g(pk+'clients.ts','UserIdleState.IDLE ||'),g(c,'syncElements = ('),g(pk+'data/reconcile.ts','local.version > remote.version'),g(pk+'data/reconcile.ts','versionNonce <= remote'),g(pk+'data/reconcile.ts','resizingElement?.id'),g(A+'data/syncable.ts','DELETED_ELEMENT_TIMEOUT)'),g(a,'captureUpdate: CaptureUpdateAction.IMMEDIATELY'),g(p,'queueFileUpload = throttle'),g(c,'zoomToFitBounds({'),g(pk+'components/App.tsx','this.state.activeTool.type !== "laser"'),g(c,'if (this.followedBy.has'),g(c,'private askToReloadForNewerVersion'),
g(d,'serializeAsJSON(elements'),g(d,'export const exportToBackend'),g(a,'appState.exportBackground'),g(a,'cannotExportEmptyCanvas'),g(d,'RequestTooLargeError'),g(a,'openConfirmModal(shareableLinkConfirmDialog))'),g(a,'roomLinkData = null;'),g(a,'if (!roomLinkData) {'),g(d,'return legacy_decodeFromBackend'),g(a,'await fetch(window.decodeURIComponent'),
g(fb,'const _loadFirestore'),'firebase-project/ (no relay server in the repository)',g(p,'legacyPeers.present')]
wrong={13,15,36,37,42,53,58}
sents=[]
for f in ['product/general','product/collaboration/saving','product/collaboration/sessions','product/collaboration/working-together','
... [552 more characters]
````
<details><summary>result, 9245 chars</summary>

````
60 /tmp/verdicts.txt
1 holds excalidraw-app/data/index.ts:145 product/general | No account or sign-in is needed to start or join a live session, or to make or open a shared link.
2 holds excalidraw-app/App.tsx:251 product/general | Whoever has the link gets in.
3 holds firebase-project/firestore.rules:5 product/general | The app has no roles, no password and no way to remove somebody or to withdraw a link.
4 holds excalidraw-app/data/index.ts:269 product/general | The drawing and its images are encrypted in the browser before a live session or a shared link sends them to a 
5 holds excalidraw-app/data/index.ts:299 product/general | The key is in the link, after the `#`, which a browser doesn't send along when it opens an address.
6 holds firebase-project/storage.rules:5 product/general | The app never removes a saved session or a shared link.
7 holds excalidraw-app/collab/Collab.tsx:713 product/collaboration/saving | The drawing is saved when a session starts, about every 20 seconds while it changes, and when 
8 holds excalidraw-app/data/firebase.ts:252 product/collaboration/saving | Somebody can therefore open the link later, also when nobody else is in the session.
9 holds excalidraw-app/data/firebase.ts:209 product/collaboration/saving | Members who save at the same time have their changes merged.
10 holds excalidraw-app/collab/Collab.tsx:383 product/collaboration/saving | If the drawing can't be saved, a message says so, and says when the drawing seems to be too b
11 holds excalidraw-app/collab/Collab.tsx:388 product/collaboration/saving | The same message doesn't pop up again with every later save.
12 holds excalidraw-app/collab/Collab.tsx:341 product/collaboration/saving | The browser asks before you close or reload the page while the session's drawing has unsaved 
13 CORRECTED excalidraw-app/collab/reconnectPacing.ts:10 product/collaboration/saving | After the connection drops, a visible tab first tries again within about 10 second
14 holds excalidraw-app/collab/reconnectPacing.ts:13 product/collaboration/saving | A hidden tab waits up to several minutes.
15 CORRECTED excalidraw-app/collab/reconnectPacing.ts:44 product/collaboration/saving | A tab that is shown again, or a visible one whose network comes back, tries within
16 holds excalidraw-app/collab/Collab.tsx:1015 product/collaboration/saving | Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
17 holds excalidraw-app/collab/Collab.tsx:698 product/collabo
... [6745 more characters]
````
</details>

**26. Bash** 
````
sed -i 's/wrong={13,15,36,37,42,53,58}/wrong={15,36,37,42,58}/' /tmp/verdicts.py && python3 -I /tmp/verdicts.py > /tmp/verdicts.txt && sed -i 's#^45 holds packages/excalidraw/components/App.tsx:5704#45 holds packages/excalidraw/components/App.tsx:7709#' /tmp/verdicts.txt && grep -c CORRECTED /tmp/verdicts.txt && sed -n 7705,7712p packages/excalidraw/components/App.tsx && git diff && git add docs/spec && git commit -qm "Spec: corrections from the check of the first spec

Code: none (check of the first spec)
````
<details><summary>result, 4786 chars</summary>

````
5

    this.maybeCleanupAfterMissingPointerUp(event.nativeEvent);
    // laser pointer is a presentation aid, not an edit — using it while
    // following someone shouldn't break follow
    if (this.state.activeTool.type !== "laser") {
      this.requestUnfollow();
    }

diff --git a/docs/spec/open.md b/docs/spec/open.md
index ae91ff1..7786438 100644
--- a/docs/spec/open.md
+++ b/docs/spec/open.md
@@ -8,6 +8,14 @@ If the server can't deliver a shared link (after you agreed to replace your draw
 - Fault: "A link that can't be loaded leaves your drawing as it was." is added after the fix.
 - Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."
 
+## Undo after joining can empty the session for everybody
+
+"Undo doesn't record what others change meanwhile" leaves out the drawing you find on joining.
+If you enter a session link in a tab where the app is already open, and no other member is there, the loaded drawing counts as your own step: undo removes it, also from what is saved. This was read from the code, not tried.
+
+- Fault: "Undo never removes the drawing you found on joining." is added after the fix.
+- Intended: "Undo right after joining can remove the session's drawing."
+
 ## Opening another session link while in a session
 
 "Joining shows the session's drawing" doesn't cover this.
diff --git a/docs/spec/product/collaboration/saving.md b/docs/spec/product/collaboration/saving.md
index 4738ad5..a71e80e 100644
--- a/docs/spec/product/collaboration/saving.md
+++ b/docs/spec/product/collaboration/saving.md
@@ -21,5 +21,5 @@ The browser asks before you close or reload the page while the session's drawing
 
 After the connection drops, a visible tab first tries again within about 10 seconds, then at least every 30 seconds.
 A hidden tab waits up to several minutes.
-A tab that is shown again or gets its network back tries within a few seconds.
+A tab that is shown again, or a visible one whose network comes back, tries within a few seconds.
 Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
diff --git a/docs/spec/product/collaboration/working-together.md b/docs/spec/product/collaboration/working-together.md
index b2a1ea1..de49e88 100644
--- a/docs/spec/product/collaboration/working-together.md
+++ b/docs/spec/product/collaboration/working-together.md
@@ -6,11 +6,11 @@
 
 Members are listed by name.
 You see the others' pointers, names and selections.
-A member who stops mov
... [2286 more characters]
````
</details>

I checked all 60 rule and constraint sentences in the spec against the code: 5 were wrong, plus one heading. All are corrected and committed (`Code: none (check of the first spec)`); no code changed.

**Most consequential: a possible data loss, now a new question in `open.md`.** You enter a session link in a tab where the app is already open, and nobody else is in that session. Undo can then remove the whole loaded drawing, including from what is saved. The spec implied that undo never touches other people's work. I traced this in the code but haven't tried it, so try it first.

**Corrected:**
- **Undo:** the rule now covers only what others change while you're in the session.
- **What is shared:** "what one member draws or changes" is now shapes, text and images. The canvas background color isn't sent to others.
- **Reconnecting:** when the network returns, only a visible tab retries within a few seconds. A hidden one keeps waiting.
- **Idle and away:** others don't see two different states, only a faded pointer.
- **Services:** live sessions also need a database for the saved drawing, which was missing.
- **Heading on shared links:** it promised a question before your drawing is replaced. A link that fails to load can replace it without one, which `open.md` already asks about.

**Not covered by any rule:** by my reading, pressing the browser's Back button after starting a session leaves it without asking. You may want a rule or a question for that.

I ran nothing, including `ci/check-spec.sh`. `open.md` now has ten possible faults and the question about goals and reasons, and CI stays red until you answer them.
