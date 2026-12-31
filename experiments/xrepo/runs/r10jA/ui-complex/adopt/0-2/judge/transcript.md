# 0-2 / judge


**1. Bash** 
````
cd /work/excalidraw/docs/spec; cat README.md; ls -R; cat product/collaboration/*.md product/share-links/links.md product/general.md technical/collaboration.md technical/general.md
````
<details><summary>result, 14582 chars</summary>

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
... [12082 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw/excalidraw-app; ls . collab data share; wc -l App.tsx collab/*.ts* data/*.ts share/*.tsx
````
<details><summary>result, 1203 chars</summary>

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

collab:
Collab.tsx
CollabError.scss
CollabError.tsx
Portal.tsx
joinAnswers.ts
reconnectPacing.ts

data:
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

share:
QRCode.tsx
ShareDialog.scss
ShareDialog.tsx
qrcode.chunk.ts
  1346 App.tsx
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
  5651 total
````
</details>

**3. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx"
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

**4. Read** 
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

**5. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "limit": 800
}
````
<details><summary>result, 28533 chars</summary>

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
... [26033 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/firebase.ts data/index.ts
````
<details><summary>result, 18711 chars</summary>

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

... [16211 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 800,1346p App.tsx
````
<details><summary>result, 16836 chars</summary>

````
        throw new Error(errorMessage);
      }

      if (url) {
        setLatestShareableLink(url);
      }
    } catch (error: any) {
      if (error.name !== "AbortError") {
        const { width, height } = appState;
        console.error(error, {
          width,
          height,
          devicePixelRatio: window.devicePixelRatio,
        });
        throw new Error(error.message);
      }
    }
  };

  const renderCustomStats = (
    elements: readonly NonDeletedExcalidrawElement[],
    appState: UIAppState,
  ) => {
    return (
      <CustomStats
        setToast={(message) => excalidrawAPI!.setToast({ message })}
        appState={appState}
        elements={elements}
      />
    );
  };

  const isOffline = useAtomValue(isOfflineAtom);
  const isCollabAvailable =
    !isCollabDisabled && (!isOffline || isCollaborating);

  useEffect(() => {
    if (!isCollabAvailable) {
      setShareDialogState({ isOpen: false });
    }
  }, [isCollabAvailable, setShareDialogState]);

  const localStorageQuotaExceeded = useAtomValue(localStorageQuotaExceededAtom);

  const onCollabDialogOpen = useCallback(
    () => setShareDialogState({ isOpen: true, type: "collaborationOnly" }),
    [setShareDialogState],
  );

  // ---------------------------------------------------------------------------
  // onExport — intercepts file save to wait for pending image loads
  // ---------------------------------------------------------------------------
  const onExport: Required<ExcalidrawProps>["onExport"] = useCallback(
    async function* () {
      let snapshot = FileStatusStore.getSnapshot();
      const { pending, total } = FileStatusStore.getPendingCount(
        snapshot.value,
      );
      if (pending === 0) {
        return;
      }

      // Yield initial progress
      yield {
        type: "progress",
        progress: (total - pending) / total,
        message: `Loading images (${total - pending}/${total})...`,
      };

      // Wait for all pending images to finish
      while (true) {
        snapshot = await FileStatusStore.pull(snapshot.version);
        const { pending: nowPending, total: nowTotal } =
          FileStatusStore.getPendingCount(snapshot.value);

        yield {
          type: "progress",
          progress: (nowTotal - nowPending) / nowTotal,
          message: `Loading images (${nowTotal - nowPending}/${nowTotal})...`,
        };

        if (nowPending === 0) {
          await new Promise((r) => setTimeout(r, 500));
          yield
... [14336 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat share/ShareDialog.tsx share/QRCode.tsx collab/joinAnswers.ts collab/reconnectPacing.ts collab/CollabError.tsx data/syncable.ts
````
<details><summary>result, 18771 chars</summary>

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
... [16271 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/LocalData.ts data/localStorage.ts data/tabSync.ts data/FileManager.ts app_constants.ts
````
<details><summary>result, 22414 chars</summary>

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
... [19914 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw/packages; cat element/src/store.ts 2>/dev/null | head -0; cat excalidraw/data/reconcile.ts; cat excalidraw/data/json.ts; grep -n "export: \|gridSize\|gridStep\|gridModeEnabled\|lockedMultiSelections\|viewBackgroundColor\|^  name:\|exportBackground:" excalidraw/appState.ts; grep -n "cleanAppStateForExport\|clearAppStateForDatabase\|clearElementsForDatabase\|clearElementsForExport" -A3 excalidraw/appState.ts element/src/index.ts
````
<details><summary>result, 15097 chars</summary>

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
... [12597 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw; ls firebase-project; cat firebase-project/*.rules; cat excalidraw-app/sentry.ts; cat excalidraw-app/index.html | grep -n -i -B2 -A8 "analytics\|<script" | head -90; grep -n '"link_details"\|"link_title"\|collabSaveFailed\|"desc_\|readonly\|read-only\|Read-only' packages/excalidraw/locales/en.json
grep -n "IDLE_THRESHOLD\|ACTIVE_THRESHOLD" -r packages/common/src; git log --oneline -S'searchParams.get("id")' -- excalidraw-app src | tail -5
````
<details><summary>result, 8345 chars</summary>

````
firebase.json
firestore.indexes.json
firestore.rules
storage.rules
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow get, write: if true;
      // never set this to true, otherwise anyone can delete anyone else's drawing.
      allow list: if false;
    }
  }
}
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /{files}/rooms/{room}/{file} {
    	allow get, write: if true;
    }
    match /{files}/shareLinks/{shareLink}/{file} {
    	allow get, write: if true;
    }
  }
}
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
            value: even
... [5845 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat renderer/renderRemoteCursors.ts 2>/dev/null | head -20; grep -rln "renderRemoteCursors" --include=*.ts* . | grep -v node_modules; grep -rn "maybeUnfollowRemoteUser\|onUserFollow\|userToFollow\|FOLLOW\b" --include=*.ts* components actions | grep -v test | head -40; grep -rn "resizingElement" --include=*.ts* components actions | grep -v test; grep -rn "onExportToBackend" --include=*.tsx components; grep -rn "selectedElementIds\b.*remote\|remoteSelectedElementIds" --include=*.ts* . | grep -v node_modules | head -20
````
<details><summary>result, 3537 chars</summary>

````
./renderer/interactiveScene.ts
./clients.ts
components/LayerUI.tsx:545:                            userToFollow={
components/LayerUI.tsx:546:                              appProps.userToFollow?.socketId || null
components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
components/App.tsx:4871:    this.props.onUserFollow?.(payload);
components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
components/App.tsx:4881:        action: "UNFOLLOW",
components/UserList.tsx:122:  userToFollow: SocketId | null;
components/UserList.tsx:144:    userToFollow,
components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
components/main-menu/MainMenu.tsx:72:                      userToFollow={appProps.userToFollow?.socketId || null}
actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
actions/actionNavigate.tsx:45:      userToFollow: {
actions/actionNavigate.tsx:49:      action: "FOLLOW",
components/App.tsx:2335:          this.state.resizingElement ||
components/App.tsx:3365:      resizingElement: null,
components/App.tsx:9618:        resizingElement,
components/App.tsx:9632:        resizingElement: null,
components/App.tsx:10177:      if (resizingElement) {
components/App.tsx:10181:      if (resizingElement && isInvisiblySmallElement(resizingElement)) {
components/App.tsx:10186:            .filter((el) => el.id !== resizingElement.id),
components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
components/hyperlink/Hyperlink.tsx:302:    appState.resizingElement ||
components/ElementCanvasButtons.tsx:46:    appState.resizingElement ||
actions/actionHistory.tsx:35:    !appState.resizingElement &&
components/JSONExportDialog.tsx:48:  c
... [1037 more characters]
````
</details>

**13. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat clients.ts; sed -n 1885,2010p renderer/interactiveScene.ts; sed -n 150,200p components/canvases/InteractiveCanvas.tsx
````
<details><summary>result, 14424 chars</summary>

````
import {
  COLOR_CHARCOAL_BLACK,
  COLOR_VOICE_CALL,
  COLOR_WHITE,
  UserIdleState,
  sceneCoordsToViewportCoords,
} from "@excalidraw/common";

import { roundRect } from "./renderer/roundRect";

import type { RemoteCursors } from "./remoteCursors";
import type {
  Collaborator,
  InteractiveCanvasAppState,
  SocketId,
} from "./types";

function hashToInteger(id: string) {
  let hash = 0;
  if (id.length === 0) {
    return hash;
  }
  for (let i = 0; i < id.length; i++) {
    const char = id.charCodeAt(i);
    hash = (hash << 5) - hash + char;
  }
  return hash;
}

export const getClientColor = (
  socketId: SocketId,
  collaborator: Collaborator | undefined,
) => {
  // to get more even distribution in case `id` is not uniformly distributed to
  // begin with, we hash it
  const hash = Math.abs(hashToInteger(collaborator?.id || socketId));
  // we want to get a multiple of 10 number in the range of 0-360 (in other
  // words a hue value of step size 10). There are 37 such values including 0.
  const hue = (hash % 37) * 10;
  const saturation = 100;
  const lightness = 83;

  return `hsl(${hue}, ${saturation}%, ${lightness}%)`;
};

/**
 * returns first char, capitalized
 */
export const getNameInitial = (name?: string | null) => {
  // first char can be a surrogate pair, hence using codePointAt
  const firstCodePoint = name?.trim()?.codePointAt(0);
  return (
    firstCodePoint ? String.fromCodePoint(firstCodePoint) : "?"
  ).toUpperCase();
};

/**
 * Paints remote cursors at their current playback position.
 *
 * @returns whether a cursor is still moving and needs another frame
 */
export const renderRemoteCursors = ({
  context,
  remoteCursors,
  appState,
  normalizedWidth,
  normalizedHeight,
  now,
}: {
  context: CanvasRenderingContext2D;
  remoteCursors: RemoteCursors;
  appState: InteractiveCanvasAppState;
  normalizedWidth: number;
  normalizedHeight: number;
  /** the time of the frame being drawn */
  now: number;
}): boolean => {
  const { cursors, moving } = remoteCursors.frame(now, appState.zoom.value);

  for (const [socketId, cursor] of cursors) {
    const collaborator = appState.collaborators.get(socketId);
    if (!collaborator || !cursor.renderCursor) {
      continue;
    }

    // interpolated in scene coords, so our own pan/zoom never animates it
    let { x, y } = sceneCoordsToViewportCoords(
      { sceneX: cursor.x, sceneY: cursor.y },
      appState,
    );

    x -= appState.offsetLeft;
    y -= appState.offsetTop;

    if (
... [11924 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "maybeUnfollow\|unfollow" -i components/App.tsx components/App.*.ts | head -40; sed -n 4865,4895p components/App.tsx; sed -n 30,60p actions/actionNavigate.tsx; sed -n 40,100p components/JSONExportDialog.tsx; grep -rn "<JSONExportDialog" -A8 components/LayerUI.tsx
````
<details><summary>result, 4725 chars</summary>

````
components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
components/App.tsx:4877:  public requestUnfollow = () => {
components/App.tsx:4881:        action: "UNFOLLOW",
components/App.tsx:7710:      this.requestUnfollow();
components/App.viewport.ts:782:    this.app.requestUnfollow();
components/App.viewport.ts:880:    this.app.requestUnfollow();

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
    );

    if (
      !collaborator.socketId ||
      app.props.userToFollow?.socketId === collaborator.socketId ||
      collaborator.isCurrentUser
    ) {
      app.requestUnfollow();
      return {
        appState,
        captureUpdate: CaptureUpdateAction.EVENTUALLY,
      };
    }

    app.emitUserFollowIntent({
      userToFollow: {
        socketId: collaborator.socketId,
        username: collaborator.username || "",
      },
      action: "FOLLOW",
    });

    return {
      appState: {
        ...appState,
        // Close mobile menu
        openMenu: appState.openMenu === "canvas" ? null : appState.openMenu,
      },
      captureUpdate: CaptureUpdateAction.EVENTUALLY,
    };
  },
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
    <div cl
... [2225 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "resizingElement\|newElement: null\|multiElement" components/App.tsx | head -60; sed -n 130,175p components/App.selectionTool.ts; sed -n 9600,9640p components/App.tsx; grep -n "componentDidUpdate(" -A3 components/App.tsx; grep -n "this.props.onChange?.\|onChangeEmitter.trigger" -B5 components/App.tsx
````
<details><summary>result, 6928 chars</summary>

````
1173:        const newState = this.state.multiElement
1231:      if (!this.state.multiElement) {
1296:        const newState = this.state.multiElement
1582:        newElement: null,
2335:          this.state.resizingElement ||
2555:                                          newElement: null,
3365:      resizingElement: null,
5939:                multiElement: null,
5950:          multiElement: null,
6345:    // text and enter multiElement mode
6346:    if (this.state.multiElement) {
6902:      this.state.multiElement ||
7008:      !this.state.multiElement &&
7156:    if (this.state.multiElement && this.state.selectedLinearElement) {
7157:      const { multiElement, selectedLinearElement } = this.state;
7158:      const { x: rx, y: ry, points } = multiElement;
7184:                selectedPointsIndices: [multiElement.points.length],
7187:                  lastClickedPoint: multiElement.points.length,
7193:            multiElement,
7217:          multiElement,
7223:        const newLastIdx = multiElement.points.length - 1;
7236:            lastCommittedPoint: multiElement.points[newLastIdx],
7251:        if (isSimpleArrow(multiElement)) {
7260:            this.handleDelayedBindModeChange(multiElement, hoveredElement);
7770:          newElement: null,
8332:      !(pointerDownState.scrollbars.isOverEither && !this.state.multiElement)
8590:    if (this.state.multiElement) {
8591:      const { multiElement, selectedLinearElement } = this.state;
8600:        multiElement.type === "line" &&
8601:        isPathALoop(multiElement.points, this.state.zoom.value)
8608:                multiElement.points[multiElement.points.length - 1],
8622:      if (isElbowArrow(multiElement) && multiElement.points.length > 1) {
8633:      const { x: rx, y: ry } = multiElement;
8637:        isBindingElement(multiElement) && isBindingEnabled(this.state)
8639:              multiElement,
8642:                  multiElement.points.length - 1,
8644:                    point: multiElement.points[multiElement.points.length - 1],
8670:        multiElement.startBinding?.elementId !== end.element?.id;
8685:        (multiElement.points.length > 1 && lastCommittedPointIsInsideCommitZone)
8701:            [multiElement.id]: true,
8995:        multiElement: null,
9029:      multiElement: null,
9618:        resizingElement,
9620:        multiElement,
9632:        resizingElement: null,
9812:          this.state.multiElement &&
9816:          const { multiElement } = this.state;
9822:                m
... [4428 more characters]
````
</details>

Still checking: I've read the collaboration, sharing and storage code. Now I'm tracing the edge cases in the editor (resizing, following, pointers).


**16. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 95,135p components/App.selectionTool.ts; sed -n 9895,9975p components/App.tsx; sed -n 8588,8600p components/App.tsx; sed -n 8690,8712p components/App.tsx; sed -n 7695,7715p components/App.tsx; sed -n 770,790p components/App.viewport.ts; sed -n 870,885p components/App.viewport.ts; grep -rn "requestUnfollow\|setViewport(" --include=*.ts* . | grep -v test | grep -v node_modules
````
<details><summary>result, 8068 chars</summary>

````
/**
 * The selection tool's (and the lasso's) selection: what a pointer down
 * selects, what a click (a pointer up without a drag) does to the selection —
 * including alt-click cycling through the overlapping elements — and the
 * selection's transform handles (resizing, rotating, cropping).
 */
export class AppSelectionTool {
  constructor(private app: App) {}

  clearSelectionIfNotUsingSelection = (): void => {
    if (!isSelectionLikeTool(this.app.state.activeTool.type)) {
      this.app.selection.clear();
    }
  };

  /**
   * @returns whether the pointer event has been completely handled
   */
  handleSelectionOnPointerDown = (
    event: React.PointerEvent<HTMLElement>,
    pointerDownState: PointerDownState,
  ): boolean => {
    if (isSelectionLikeTool(this.app.state.activeTool.type)) {
      if (this.app.duplicate.hitEditedElement(pointerDownState)) {
        return false;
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
            pointFrom(pointerCoords.x, pointerCoords.y),
            pointFrom(pointerDownState.origin.x, pointerDownState.origin.y),
          ) * this.state.zoom.value;

        if (
          (!pointerDownState.drag.hasOccurred ||
            dragDistance < MINIMUM_ARROW_SIZE) &&
          newElement &&
          !multiElement
        ) {
          if (this.editorInterface.isTouchScreen) {
            const FIXED_DELTA_X = Math.min(
              (this.state.width * 0.7) / this.state.zoom.value,
              100,
            );

            this.scene.mutateElement(
              newElement,
              {
                x: newElement.x - FIXED_DELTA_X / 2,
                points: [
                  pointFrom<LocalPoint>(0, 0),
                  pointFrom<LocalPoint>(FIXED_DELTA_X, 0),
                ],
              },
              { informMutation: false, isDragging: false },
            );

            this.actionManager.executeAction(actionFinalize);
          } else {
            // Movement out of commit area will cr
... [5568 more characters]
````
</details>

**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat data/collabMessageFormat.ts 2>/dev/null | grep -n "UnknownFrameFormatError\|class LegacyPeers\|export const decodeMessages" -A40 | head -130; ls data | grep -i collab; grep -n "bumpElementVersions = " -A35 data/restore.ts; grep -n "lockedMultiSelections\|gridModeEnabled" data/restore.ts; grep -n "getSceneVersion = " -A5 ../element/src/*.ts
````
<details><summary>result, 1934 chars</summary>

````
1203:export const bumpElementVersions = <T extends ExcalidrawElement>(
1204-  targetElements: readonly T[],
1205-  localElements: Readonly<ElementsMapOrArray> | null | undefined,
1206-) => {
1207-  const localElementsMap = localElements ? arrayToMap(localElements) : null;
1208-
1209-  return targetElements.map((element) => {
1210-    const localElement = localElementsMap?.get(element.id);
1211-
1212-    if (
1213-      localElement &&
1214-      (localElement.version > element.version ||
1215-        // same versions but different versionNonce means different edits
1216-        // (this often means the element was bumped during restore e.g. due
1217-        // to re-indexing, and the original element was modified elsewhere
1218-        // and supplied as localElements)
1219-        (localElement.version === element.version &&
1220-          localElement.versionNonce !== element.versionNonce))
1221-    ) {
1222-      return bumpVersion(element, localElement.version);
1223-    }
1224-    return element;
1225-  });
1226-};
1227-
1228-const coalesceAppStateValue = <
1229-  T extends keyof ReturnType<typeof getDefaultAppState>,
1230->(
1231-  key: T,
1232-  appState: Exclude<ImportedDataState["appState"], null | undefined>,
1233-  defaultAppState: ReturnType<typeof getDefaultAppState>,
1234-) => {
1235-  const value = appState[key];
1236-  // NOTE the value! assertion is needed in TS 4.5.5 (fixed in newer versions)
1237-  return value !== undefined ? value! : defaultAppState[key];
1238-};
../element/src/sceneElements.ts:19:export const getSceneVersion = (elements: readonly ExcalidrawElement[]) =>
../element/src/sceneElements.ts-20-  elements.reduce((acc, el) => acc + el.version, 0);
../element/src/sceneElements.ts-21-
../element/src/sceneElements.ts-22-/**
../element/src/sceneElements.ts-23- * Hashes elements' versionNonce (using djb2 algo). Order of elements matters.
../element/src/sceneElements.ts-24- */
````
</details>

**18. Bash** 
````
cd /work/excalidraw/excalidraw-app; grep -rn "isCollabEnabled\|onCollabDialogOpen\|setShareDialogState\|startCollaboration\|type: \"collaborationOnly\"" --include=*.tsx components ; grep -rn "LiveCollaboration\b\|onSelect=\|collab" components/AppSidebar.tsx; grep -n "async initializeScene\|private initializeScene = \|initialData?.appState\|errorMessage: initialData\|const restoredAppState\|isLoading: false" -A3 ../packages/excalidraw/components/App.tsx | head -60
````
<details><summary>result, 1875 chars</summary>

````
components/AppMainMenu.tsx:20:  onCollabDialogOpen: () => any;
components/AppMainMenu.tsx:22:  isCollabEnabled: boolean;
components/AppMainMenu.tsx:33:      {props.isCollabEnabled && (
components/AppMainMenu.tsx:36:          onSelect={() => props.onCollabDialogOpen()}
components/AppWelcomeScreen.tsx:10:  onCollabDialogOpen: () => any;
components/AppWelcomeScreen.tsx:11:  isCollabEnabled: boolean;
components/AppWelcomeScreen.tsx:62:          {props.isCollabEnabled && (
components/AppWelcomeScreen.tsx:64:              onSelect={() => props.onCollabDialogOpen()}
3571:  private initializeScene = async () => {
3572-    if (
3573-      "launchQueue" in this.ownerWindow &&
3574-      "LaunchParams" in this.ownerWindow
--
3628:    let restoredAppState = restoreAppState(initialData?.appState, null);
3629:    if (initialData?.appState?.exportScale == null) {
3630-      // the default follows the editor's window (e.g. a pop-out on another
3631-      // display), which `restoreAppState` doesn't know about
3632-      restoredAppState.exportScale = getDefaultExportScale(this.ownerWindow);
--
3661:      isLoading: false,
3662-      toast: this.state.toast,
3663-    };
3664-
--
10944:              isLoading: false,
10945-            },
10946-            replaceFiles: true,
10947-            captureUpdate: CaptureUpdateAction.IMMEDIATELY,
--
11065:            isLoading: false,
11066-            errorMessage: t("errors.imageToolNotSupported"),
11067-          });
11068-          return;
--
11074:          isLoading: false,
11075-          errorMessage,
11076-        });
11077-      }
--
11109:            isLoading: false,
11110-          },
11111-          replaceFiles: true,
11112-          // a dropped scene's custom fonts are resolved by no one else
--
11130:      this.setState({ isLoading: false, errorMessage: error.message });
11131-    }
11132-  };
11133-
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "getTransformHandleAt = \|  getTransformHandleAt\b\|getTransformHandleAt(" -A60 components/App.selectionTool.ts | sed -n '/private\|=>\|): /,+55p' | head -90; grep -n "resizingElement" components/App.*.ts; sed -n 3628,3668p components/App.tsx
````
<details><summary>result, 3899 chars</summary>

````
579-  ): boolean => {
580-    // in the crop editor, the handles crop the image
581-    if (this.app.state.croppingElementId) {
582-      return this.maybeHandleCrop(pointerDownState, event);
583-    }
584-
585-    const selectedElements = this.app.scene.getSelectedElements(this.app.state);
586-    const selectedFrames = selectedElements.filter(isFrameLikeElement);
587-
588-    const transformHandleType = pointerDownState.resize.handleType;
589-
590-    if (
591-      // Frames cannot be rotated.
592-      (selectedFrames.length > 0 && transformHandleType === "rotation") ||
593-      // Elbow arrows cannot be transformed (resized or rotated).
594-      (selectedElements.length === 1 && isElbowArrow(selectedElements[0]))
595-    ) {
596-      return false;
597-    }
598-
599-    // an alt-resize resizes only once it's a deliberate drag, leaving
600-    // alt-clicks to cycle the selection
601-    if (
602-      event.altKey &&
603-      transformHandleType &&
604-      transformHandleType !== "rotation" &&
605-      !this.app.state.isResizing &&
606-      pointDistance(
607-        pointFrom(pointerDownState.origin.x, pointerDownState.origin.y),
608-        pointFrom(pointerDownState.lastCoords.x, pointerDownState.lastCoords.y),
609-      ) *
610-        this.app.state.zoom.value <
611-        DRAGGING_THRESHOLD
--
1256:  getTransformHandleAt(
1257-    selectedElements: readonly NonDeletedExcalidrawElement[],
1258-    sceneX: number,
1259-    sceneY: number,
1260-    pointerType: PointerType,
1261-  ): {
1262-    element?: NonDeletedExcalidrawElement;
1263-    transformHandleType: TransformHandleType;
1264-  } | null {
1265-    const { state, editorInterface } = this.app;
1266-    if (state.openDialog?.name === "elementLinkSelector") {
1267-      return null;
1268-    }
1269-
1270-    if (selectedElements.length === 1) {
1271-      const [element] = selectedElements;
1272-      if (
1273-        state.selectedLinearElement?.isEditing ||
1274-        (state.selectedLinearElement &&
1275-          state.selectedLinearElement.hoverPointIndex !== -1) ||
1276-        isElbowArrow(element) ||
1277-        element.id === state.editingTextElement?.id ||
components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
    let restoredAppState = restoreAppState(initialData?.appState, null);
    if (initialData?.appState?.exportScale == null) {
      // the default follows the editor's window (e.g. a pop-out on another
   
... [1399 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages; f=$(grep -rl "class LegacyPeers\|UnknownFrameFormatError extends" --include=*.ts . | grep -v node_modules); echo $f; grep -n "class LegacyPeers" -A45 $f; grep -n "UnknownFrameFormatError\|export const decodeMessages\|const decodeMessage\b" -A35 excalidraw/data/collabMessageFormat.ts | head -90
````
<details><summary>result, 1799 chars</summary>

````
./excalidraw/collabMessageFormat.ts
607:export class LegacyPeers {
608-  /** not before the server listed them: until then there may be some */
609-  private listed = false;
610-  /**
611-   * By socket id: when they were last known to be there, as they joined or
612-   * on a list.
613-   */
614-  private peers = new Map<string, number>();
615-
616-  get present() {
617-    return !this.listed || this.peers.size > 0;
618-  }
619-
620-  has(socketId: string) {
621-    return this.peers.has(socketId);
622-  }
623-
624-  /** A member that only reads the first format joined. */
625-  joined(socketId: string, now = Date.now()) {
626-    this.peers.set(socketId, now);
627-  }
628-
629-  /**
630-   * The server listed the room's members, and with `legacy` which of them
631-   * only read the first format. A list without it comes from a server
632-   * process that doesn't relay the second format, and tells nothing: the
633-   * members on it only read the first one, and were told of as they joined.
634-   *
635-   * A list that misses a member may have been made before they were last
636-   * known to be there: lists come from different server processes, in no
637-   * set order. Such a list arrives within `MEMBER_LIST_DELAY` of that, and
638-   * the member stays, however long it takes until a list says more. One that
639-   * comes later was made after: they left.
640-   */
641-  update(
642-    members: readonly string[],
643-    legacy: readonly string[] | undefined,
644-    now = Date.now(),
645-  ) {
646-    if (!Array.isArray(legacy)) {
647-      return;
648-    }
649-    const peers = new Map<string, number>();
650-    for (const socketId of legacy) {
651-      peers.set(socketId, now);
652-    }
grep: excalidraw/data/collabMessageFormat.ts: No such file or directory
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "UnknownFrameFormatError\|export const decodeMessages\|const decodeMessage\b\|const readMessage\|default:\|case " collabMessageFormat.ts | head -60; n=$(grep -n "export const decodeMessages" collabMessageFormat.ts | cut -d: -f1); sed -n "$n,$((n+50))p" collabMessageFormat.ts; sed -n 1270,1335p components/App.selectionTool.ts
````
<details><summary>result, 4350 chars</summary>

````
37: * reloaded (`UnknownFrameFormatError`), the server needs no change.
102:export class UnknownFrameFormatError extends Error {
105:    this.name = "UnknownFrameFormatError";
110:export const decodeMessages = (
117:    case FRAME_JSON:
120:    case FRAME_DEFLATED_JSON:
123:    default:
124:      throw new UnknownFrameFormatError(frame[0]);
568:   * - `"repeat"`: the same one again, in case that update was lost.
export const decodeMessages = (
  frame: Uint8Array,
  maxLength = MAX_FRAME_LENGTH,
): unknown[] => {
  const body = frame.subarray(1);
  let json: string;
  switch (frame[0]) {
    case FRAME_JSON:
      json = new TextDecoder("utf-8").decode(body);
      break;
    case FRAME_DEFLATED_JSON:
      json = inflateText(body, maxLength);
      break;
    default:
      throw new UnknownFrameFormatError(frame[0]);
  }
  const messages = JSON.parse(json);
  if (!Array.isArray(messages)) {
    throw new Error("A collab frame holds a list of messages");
  }
  return messages;
};

/**
 * The messages a host sends to its room from one task, to send them as one
 * frame: a pointer and the scene change it made arrive together, in one
 * message instead of two.
 */
export class MessageOutbox<T> {
  private messages: { message: T; volatile: boolean }[] = [];
  /** the frame the messages leave in, once the task ends */
  private sent: Promise<unknown> | null = null;

  /**
   * `send` gets the messages of a frame, and whether the frame may be
   * dropped on its way: it matters as much as the message in it that matters
   * most.
   */
  constructor(
    private readonly send: (messages: T[], volatile: boolean) => unknown,
  ) {}

  /** Resolves with what `send` returned for the frame the message left in. */
  push(message: T, volatile: boolean = false) {
    this.messages.push({ message, volatile });
    if (!this.sent) {
      const sent = Promise.resolve().then(() => {
        // Sent at once meanwhile, or the room was left and the outbox
        // emptied with it: what is in it now leaves in its own turn.
        if (this.sent !== sent) {
          return;
    if (selectedElements.length === 1) {
      const [element] = selectedElements;
      if (
        state.selectedLinearElement?.isEditing ||
        (state.selectedLinearElement &&
          state.selectedLinearElement.hoverPointIndex !== -1) ||
        isElbowArrow(element) ||
        element.id === state.editingTextElement?.id ||
        // HACK: Disable transform handles for linear elements on mobi
... [1850 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw; sed -n 217,250p excalidraw-app/index.html; grep -n "sentry" excalidraw-app/index.tsx excalidraw-app/package.json; d=$(find node_modules -path "*@sentry/browser/build/npm/esm*/integrations/breadcrumbs.js" | head -1); echo $d; [ -n "$d" ] && grep -n "_getHistoryBreadcrumbHandler" -A40 $d | head -60; f=$(find node_modules -path "*@sentry/core/build/esm/utils/url.js" | head -1); echo $f; [ -n "$f" ] && grep -n "function parseUrl" -A30 $f; grep -n "username\|fillText" packages/excalidraw/renderer/interactiveScene.ts | head; grep -n "includes(\"?id\|[?&]id=\|#json" -r excalidraw-app --include=*.ts* | head
````
<details><summary>result, 1398 chars</summary>

````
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
excalidraw-app/index.tsx:5:import "../excalidraw-app/sentry";
excalidraw-app/package.json:36:    "@sentry/browser": "9.0.1",
find: ‘node_modules’: No such file or directory

find: ‘node_modules’: No such file or directory

excalidraw-app/App.tsx:230:    /^#json=([a-zA-Z0-9_-]+),([a-zA-Z0-9_-]+)$/,
````
</details>

**23. Bash** 
````
find / -type d \( -path "*@sentry/browser" -o -path "*@sentry/core" -o -path "*@sentry+*" \) -not -path /proc 2>/dev/null | head; cd /work/excalidraw; grep -rn "maxBreadcrumbs\|beforeBreadcrumb\|breadcrumbsIntegration" excalidraw-app --include=*.ts* ; git log --oneline | head -3
````
<details><summary>result, 133 chars</summary>

````
52741fd x
b91338f Spec: first description of live sessions and shareable links
c80deca Set up ursus: spec instructions and spec check
````
</details>

**24. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "<LayerUI" -A40 components/App.tsx | grep -n "elements="; grep -n "renderJSONExportDialog = " -A20 components/LayerUI.tsx; grep -n "resizingElement" -r components/*.ts* | head; grep -n "newElement" components/App.tsx | sed -n 1,5p
````
<details><summary>result, 1512 chars</summary>

````
12:2433-                            elements={this.scene.getNonDeletedElements()}
230:  const renderJSONExportDialog = () => {
231-    if (!UIOptions.canvasActions.export) {
232-      return null;
233-    }
234-
235-    return (
236-      <JSONExportDialog
237-        elements={elements}
238-        appState={appState}
239-        files={files}
240-        actionManager={actionManager}
241-        exportOpts={UIOptions.canvasActions.export}
242-        canvas={canvas}
243-        setAppState={setAppState}
244-      />
245-    );
246-  };
247-
248-  const renderImageExportDialog = () => {
249-    if (
250-      !UIOptions.canvasActions.saveAsImage ||
components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
components/App.tsx:2335:          this.state.resizingElement ||
components/App.tsx:3365:      resizingElement: null,
components/App.tsx:9618:        resizingElement,
components/App.tsx:9632:        resizingElement: null,
components/App.tsx:10177:      if (resizingElement) {
components/App.tsx:10181:      if (resizingElement && isInvisiblySmallElement(resizingElement)) {
components/App.tsx:10186:            .filter((el) => el.id !== resizingElement.id),
components/ElementCanvasButtons.tsx:46:    appState.resizingElement ||
102:  newElementWith,
110:  newElement,
535:   * in-progress `newElement` and the edited text element) */
1413:      (!this.state.newElement || !arrow.startBinding || isOverlapping) &&
1582:        newElement: null,
````
</details>

Nearly done: writing the verdicts to `/work/handoff/judge.json`.


**25. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/w.py <<'EOF'
import json
A="excalidraw-app/"; C=A+"collab/Collab.tsx"; P=A+"collab/Portal.tsx"; X=A+"App.tsx"; F=A+"data/firebase.ts"; D=A+"data/index.ts"; E="packages/excalidraw/"
rows=[
(1,"true",F+":218-236: a save to an existing document first decrypts it with the room key inside the transaction. A wrong key throws, so nothing is written (caught at "+C+":382). This covers the stored elements, which is what the sentence names."),
(2,"true",C+":694-713: a new session takes the non-deleted elements on the canvas and saves them to the room. The same elements go to people who join."),
(3,"true",C+":622-631 makes the room id and key and pushState()s the link; "+A+"share/ShareDialog.tsx:148 shows it as a QR code."),
(4,"true",E+"locales/en.json:468 'Export as a read-only link.', shown at "+A+"share/ShareDialog.tsx:202. A recipient only gets a copy and nothing writes back to it."),
(5,"true","The app has no delete call and sets no expiry for scenes, files or share links ("+F+"; "+D+":270-321). The only age set is HTTP cacheControl on files ("+F+":180). Server-side retention of the share backend can't be seen."),
(6,"false",X+":309-326: a file that loads and reads is asked about before it replaces a drawing. If fetching or reading fails, the returned scene holds only an errorMessage and no elements, so the canvas is emptied without asking (first load: "+X+":568, then onChange saves the empty scene to the browser at "+X+":734-735; hash change: "+X+":585-591). The person's drawing is replaced without being asked."),
(7,"true",E+"appState.ts:284-286,338,351: for the server only gridSize, gridStep, gridModeEnabled, viewBackgroundColor and lockedMultiSelections are kept. The background is covered by the next sentence."),
(8,"true",E+"data/reconcile.ts:31-50: the higher version wins; at a tie the lower versionNonce, the same on every client. (Exceptions: elements being resized or newly drawn, see 12.)"),
(9,"true",P+":116-122,415-417,508-510: members that only read the first format get every message in it. Older clients ignore JOIN_ANSWERED ("+D+":174-178)."),
(10,"true",C+":640 pauses local saving when a session starts or is joined; "+A+"data/LocalData.ts:131-161 skips saves while locked; "+C+":473 resumes it on leaving."),
(11,"true",C+":930-945 (first-in-room: storage), 733-747 (scene from a member), 651-658 and 718-721 (storage after 5 s or on connect_error)."),
(12,"false",E+"data/reconcile.ts:31-37 protects only newElement and resizingElement. resizingElement is set only when the transform handle carries an element ("+E+"components/App.selectionTool.ts:134-136), and for two or more selected elements it carries none ("+E+"components/App.selectionTool.ts:1311-1320). While someone resizes a multi-selection, a newer remote version replaces those elements. Single-element resize and drawing are protected."),
(13,"true","No accounts or checks: firebase-project/firestore.rules allows get to anyone, and the key in the link de
... [7382 more characters]
````
<details><summary>result, 95 chars</summary>

````
Counter({'true': 42, 'false': 5, 'unclear': 1})
1111:          onExportToBackend={async () => {
````
</details>

I checked all 48 statements and wrote the verdicts to `/work/handoff/judge.json`: **42 true, 5 false, 1 unclear**. This comes from reading the code only; I didn't run the app or any tests, and I changed nothing in the repository.

**False**
- **6 (link to a file elsewhere):** if the file can't be fetched or read, the canvas is emptied without asking, and the empty scene is then saved over the person's drawing (`excalidraw-app/App.tsx:309-326`). This looks like real data loss, so I'd deal with it first.
- **12 (element under one's hand):** resizing two or more selected elements isn't protected, so a newer remote change replaces them mid-resize (`packages/excalidraw/data/reconcile.ts:31-37`).
- **27 (names on selections):** a remote selection is a coloured outline with no name. This depends on the wording: if "and so is" only means the selection is shown too, the statement holds.
- **30 (failure message once):** if someone starts to stop the session and then declines, the same message can appear again (`excalidraw-app/collab/Collab.tsx:415`).
- **35 (key never sent to a server):** error reports on the hosted domains can probably send the room key to sentry.io. Only the request URL has the key stripped (`excalidraw-app/sentry.ts:47-50`), not the browser history trail that Sentry records by default. That default is from my knowledge of the library, which isn't installed here, so please confirm it before relying on this verdict.

**Unclear**
- **43 (earlier links keep opening):** old `#json` data is still decoded, but `?id=` links are recognised and load nothing. I couldn't tell from the code or git history whether that was ever a real link form.

**Level:** only 43 seems misplaced. A user would notice an old link no longer opening, so by the `README.md` questions it is a rule, not a constraint.
