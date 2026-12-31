# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Check the first spec in docs/spec/ on this branch (written in another session). Dependencies aren't installed: read, don't run. Nobody can answer questions."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status --short | head && git log --oneline | head -5 && ls -R docs/spec ci && cat docs/spec/README.md && wc -l docs/spec/*.md docs/spec/**/*.md
````
<details><summary>result, 6647 chars</summary>

````
414bcbf Skills
3d8b287 docs: first spec for live collaboration and share links
8619448 chore: set up the product spec and its check
efabb3b Start
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

docs/spec:
README.md
open.md
product
technical

docs/spec/product:
general.md
live-collaboration
share-links

docs/spec/product/live-collaboration:
changes.md
general.md
people.md
sessions.md

docs/spec/product/share-links:
snapshots.md

docs/spec/technical:
collaboration.md
general.md
share-links.md
# The spec

## Four levels

|             | Level          | Says                                                               | Stands in                            |
| ----------- | -------------- | ------------------------------------------------------------------ | ------------------------------------ |
| Why         | **Goal**       | who wants what, and what for                                       | `product/`, under `## Goals`         |
| What        | **Rule**       | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules`         |
| Within what | **Constraint** | what every way of building it has to respect                       | `technical/`, under `## Constraints` |
| How         | **Decision**   | a way of building it that was chosen, and the reason               | `technical/`, under `## Decisions`   |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `tech
... [4147 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw/docs/spec && for f in open.md product/general.md product/live-collaboration/*.md product/share-links/*.md technical/*.md; do echo "=================== $f"; cat $f; done; cat ../../ci/check-spec.sh
````
<details><summary>result, 16864 chars</summary>

````
=================== open.md
# Open questions

Each answer says which sentence then stands in the spec.

## Opening a link asks before it replaces your drawing: a link that can't be loaded

If a share link fails to load (deleted, server error), the app says so and shows an empty canvas, which the browser then keeps in place of your drawing.
An address that names a drawing file does this without even asking first.

- Fault: "A link that can't be loaded leaves your drawing as it was."
- Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."

## A room link opens the room's drawing: a second room link during a session

Opening another room's link in a tab that is in a session changes the address, but you stay in the old room.
What you then draw reaches the old room's members.

- Fault: "Opening another room link leaves the session and joins that room." (or: "... asks first")
- Intended: "During a session, other room links are ignored." The address should then keep showing your room.

## The servers can't read what is drawn: the key in error reports

On excalidraw.com, errors are reported to an outside service, and only the report's own address has the part after `#` removed.
The service's library also records address changes as a trail, which would include the keys of room and share links.
This was read from the code and not seen in a real report.

- Fault: "The key never leaves the browser, also not in error reports."
- Accepted: "Error reports may contain the key of a link."

## Opening a link: a share link with a damaged key

A share link whose key is wrong leaves the app loading for ever, without a message.

- Fault: "A damaged share link says that it can't be opened and leaves your drawing as it was."
- Intended: no sentence.

## A share link does not change after it is made: images that fail to upload

A share link is reported as made even if images in it failed to upload, and its readers miss them.
In a session, an image that failed to upload is not tried again and no message appears.

- Fault: "An image that can't be uploaded is told, and tried again. A link is only given out when it is complete."
- Accepted: "Images can be missing for others without a message."

## Starting a session makes a room from the canvas: images too large to share

An image of up to 4 MB can be put on the canvas, but the upload limit counts it about a third larger.
Images between about 3 and 4 MB therefore stay on your screen only, they hold b
... [14364 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw && ls excalidraw-app excalidraw-app/collab excalidraw-app/data excalidraw-app/share excalidraw-app/components firebase-project; wc -l excalidraw-app/collab/*.ts* excalidraw-app/data/*.ts excalidraw-app/App.tsx excalidraw-app/share/*.tsx excalidraw-app/app_constants.ts
````
<details><summary>result, 1915 chars</summary>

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

firebase-project:
firebase.json
firestore.indexes.json
firestore.rules
storage.rules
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
  5723 total
````
</details>

**5. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "limit": 560
}
````
<details><summary>result, 19990 chars</summary>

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
... [17490 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/collab/Collab.tsx",
 "offset": 560
}
````
<details><summary>result, 32373 chars</summary>

````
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
574	   * click, then the click) only make sense in order.
575	   */
576	  private decryptInOrder = (
577	    ...args: Parameters<Collab["decryptPayload"]>
578	  ): ReturnType<Collab["decryptPayload"]> => {
579	    const decrypted = this.decryptQueue.then(() =>
580	      this.decryptPayload(...args),
581	    );
582	    this.decryptQueue = decrypted;
583	    return decrypted;
584	  };
585	
586	  /** In the one order of arrival both formats share. */
587	  private decryptFrameInOrder = (
588	    ...args: Parameters<Collab["decryptFrame"]>
589	  ): ReturnType<Collab["decryptFrame"]> => {
590	    const decrypted = this.decryptQueue.then(() => this.decryptFrame(...args));
591	    this.decryptQueue = decrypted;
592	    return decrypted;
593	  };
594	
595	  /**
596	   * Resolves once the messages that arrived until now are read, in either
597	   * format. What a server tells itself, as that someone joined, isn't
598	   * decrypted and would otherwise be handled before a message that came
599	   * ahead of it.
600	   */
601	  whenReceivedIsRead = (): Promise<void> => this.decryptQueue.then(() => {});
602	
603	  private fallbackInitializationHandler: null | (() => any) = null;
604	
605	  startCollaboration = async (
606	    existingRoomLinkData: null | { roomId: string; roomKey: string },
607	  ) => {
608	    if (!this.state.username) {
609	      import("@excalidraw/random-username").then(({ getRandomUsername }) => {
610	        const username = getRandomUsername();
611	        this.setUsername(username);
612	      });
613	    }
614	
615	    if (this.portal.socket || !this.mounted) {
616	      return null;
617	    }
618	
619	    let roomId;
620	    let roomKey;
621	
622	    if (existingRoomLinkData) {
623	      ({ roomId, roomKey } = existingRoomLinkData);
624	    } else {
625	      ({ roomId, roomKey } = await generateCollaborationLinkData());
626	      window.history.pushState(
627	        {},
628	        APP_NAME,
629	        getCollaborationLink({ roomId, roomKey }),
630	      );
631	    }
632	
633	    // TODO: `Imp
... [29873 more characters]
````
</details>

**7. Read** 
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

**8. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "limit": 760
}
````
<details><summary>result, 27346 chars</summary>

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
... [24846 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app && cat data/index.ts
````
<details><summary>result, 9179 chars</summary>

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
... [6679 more characters]
````
</details>

**10. Bash** 
````
cat data/firebase.ts data/syncable.ts app_constants.ts
````
<details><summary>result, 12868 chars</summary>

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

... [10368 more characters]
````
</details>

**11. Bash** 
````
cat data/FileManager.ts; cat data/LocalData.ts | sed -n 60,284p
````
<details><summary>result, 14097 chars</summary>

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
... [11597 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/excalidraw/excalidraw-app/App.tsx",
 "offset": 760
}
````
<details><summary>result, 20535 chars</summary>

````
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
838	      setShareDialogState({ isOpen: false });
839	    }
840	  }, [isCollabAvailable, setShareDialogState]);
841	
842	  const localStorageQuotaExceeded = useAtomValue(localStorageQuotaExceededAtom);
843	
844	  const onCollabDialogOpen = useCallback(
845	    () => setShareDialogState({ isOp
... [18035 more characters]
````
</details>

**13. Bash** 
````
cd /work/excalidraw && cat excalidraw-app/share/ShareDialog.tsx excalidraw-app/collab/CollabError.tsx; cat excalidraw-app/data/localStorage.ts excalidraw-app/data/tabSync.ts excalidraw-app/sentry.ts; cat excalidraw-app/collab/reconnectPacing.ts
````
<details><summary>result, 19016 chars</summary>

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
... [16516 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/packages && cat excalidraw/data/reconcile.ts; grep -n "bumpElementVersions" -A40 excalidraw/data/restore.ts | tail -60; grep -rn "serializeAsJSON = " -A50 excalidraw/data/json.ts
````
<details><summary>result, 7062 chars</summary>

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
... [4562 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages/excalidraw && grep -n "APP_STATE_STORAGE_CONF" -B2 appState.ts; grep -nE "^  (gridSize|gridStep|gridModeEnabled|viewBackgroundColor|exportBackground|lockedMultiSelections|objectsSnapModeEnabled|name|theme)\b.*browser" appState.ts; grep -n "getNonDeletedElements\|cleanAppStateForExport\|clearAppStateForDatabase\|clearElementsForDatabase\|clearElementsForExport" -A6 appState.ts data/json.ts | head -60
````
<details><summary>result, 2495 chars</summary>

````
213- *  prop should be stripped when exporting to given storage type.
214- */
215:const APP_STATE_STORAGE_CONF = (<
--
363-) => {
364-  type ExportableKeys = {
365:    [K in keyof typeof APP_STATE_STORAGE_CONF]: typeof APP_STATE_STORAGE_CONF[K][ExportType] extends true
366-      ? K
367-      : never;
368:  }[keyof typeof APP_STATE_STORAGE_CONF];
369-  const stateForExport = {} as { [K in ExportableKeys]?: typeof appState[K] };
370-  for (const key of Object.keys(appState) as (keyof typeof appState)[]) {
371:    const propConfig = APP_STATE_STORAGE_CONF[key];
228:  theme: { browser: true, export: false, server: false },
278:  exportBackground: { browser: true, export: false, server: false },
284:  gridSize: { browser: true, export: true, server: true },
285:  gridStep: { browser: true, export: true, server: true },
286:  gridModeEnabled: { browser: true, export: true, server: true },
306:  name: { browser: true, export: false, server: false },
338:  viewBackgroundColor: { browser: true, export: true, server: true },
347:  objectsSnapModeEnabled: { browser: true, export: false, server: false },
351:  lockedMultiSelections: { browser: true, export: true, server: true },
appState.ts:386:export const cleanAppStateForExport = (appState: Partial<AppState>) => {
appState.ts-387-  return _clearAppStateForStorage(appState, "export");
appState.ts-388-};
appState.ts-389-
appState.ts:390:export const clearAppStateForDatabase = (appState: Partial<AppState>) => {
appState.ts-391-  return _clearAppStateForStorage(appState, "server");
appState.ts-392-};
appState.ts-393-
appState.ts-394-export const isEraserActive = ({
appState.ts-395-  activeTool,
appState.ts-396-}: {
--
data/json.ts:12:import { cleanAppStateForExport, clearAppStateForDatabase } from "../appState";
data/json.ts-13-
data/json.ts-14-import { isImageFileHandle, loadFromBlob } from "./blob";
data/json.ts-15-import { fileOpen, fileSave } from "./filesystem";
data/json.ts-16-
data/json.ts-17-import type { AppState, BinaryFiles, LibraryItems } from "../types";
data/json.ts-18-import type { ExportedDataState, ExportedLibraryData } from "./types";
--
data/json.ts:60:        ? cleanAppStateForExport(appState)
data/json.ts:61:        : clearAppStateForDatabase(appState),
data/json.ts-62-    files:
data/json.ts-63-      type === "local"
data/json.ts-64-        ? filterOutDeletedFiles(elements, files)
data/json.ts-65-        : // will be stripped from JSON
data/json.ts-66-          undefined,
data/json.ts-67-  };
````
</details>

**16. Bash** 
````
grep -rnE "userToFollow|onUserFollow|UNFOLLOW|maybeUnfollow|unfollow" components/*.tsx components/App*.ts* components/UserList.tsx actions/actionNavigate.tsx 2>/dev/null | head -60; grep -rnE "captureUpdate: CaptureUpdateAction.NEVER" components/App.tsx | head -3; grep -rn "isOfflineAtom\|collab-offline\|collabOffline\|offline-warning\|alerts.offline\|collabOfflineWarning" --include=*.ts* --include=*.scss --include=*.json . ../../excalidraw-app 2>/dev/null | grep -v node_modules | grep -v "locales/[a-d f-z]" | head -20
````
<details><summary>result, 3886 chars</summary>

````
components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
components/App.tsx:4871:    this.props.onUserFollow?.(payload);
components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
components/App.tsx:4881:        action: "UNFOLLOW",
components/LayerUI.tsx:545:                            userToFollow={
components/LayerUI.tsx:546:                              appProps.userToFollow?.socketId || null
components/UserList.tsx:122:  userToFollow: SocketId | null;
components/UserList.tsx:144:    userToFollow,
components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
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
component
... [1386 more characters]
````
</details>

I'm checking the spec's sentences against the code. I've read the collaboration and share-link code and am now following the edge paths (undo, following, stopping a session, loading links).


**17. Bash** 
````
grep -n "maybeUnfollowRemoteUser" components/App.tsx actions/*.tsx; sed -n 4860,4895p components/App.tsx; sed -n 20,70p actions/actionNavigate.tsx; grep -n "public resetScene\|private resetScene\|resetScene = \|resetHistory\|history.clear\|resetStore" -A14 components/App.tsx | head -90
````
<details><summary>result, 5251 chars</summary>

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

export const actionGoToCollaborator = register<Collaborator>({
  name: "goToCollaborator",
  label: "Go to a collaborator",
  viewMode: true,
  trackEvent: { category: "collab" },
  perform: (_elements, appState, collaborator, app) => {
    invariant(
      collaborator,
      "actionGoToCollaborator: collaborator should be defined when actionGoToCollaborator is called",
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
  PanelComponent: ({ updateData, data, appState }) => {
    const { socketId, collaborator, withName, isBeingFollowed } =
      data as GoToCollaboratorComponentProps;

    const background = getClientColor(socketId, collaborator);

    const statusClassNames = clsx({
      "is-followed": isBeingFollowed,
      "is-curren
... [2751 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw/packages && grep -n "NEVER\b\|IMMEDIATELY\|EVENTUALLY" -B3 -A8 element/src/store.ts | head -120; grep -n "applyLatestElementChanges\|excludedProperties\|class HistoryDelta" -B3 -A12 excalidraw/history.ts history/src/*.ts 2>/dev/null | head -80; ls history/src
````
<details><summary>result, 3727 chars</summary>

````
grep: element/src/store.ts: No such file or directory
history/src/delta.ts-588-  Omit<Partial<Ordered<TElement>>, "id" | "updated" | "seed">;
history/src/delta.ts-589-
history/src/delta.ts-590-export type ApplyToOptions = {
history/src/delta.ts:591:  excludedProperties?: Set<keyof ElementPartial>;
history/src/delta.ts-592-  /**
history/src/delta.ts-593-   * measures the labels re-laid out after applying (bound texts, and the
history/src/delta.ts-594-   * labels of bound arrows) -- the editor passes the host's
history/src/delta.ts-595-   */
history/src/delta.ts-596-  renderEnvironment?: RenderEnvironment;
history/src/delta.ts-597-};
history/src/delta.ts-598-
history/src/delta.ts-599-type ApplyToFlags = {
history/src/delta.ts-600-  containsVisibleDifference: boolean;
history/src/delta.ts-601-  containsZindexDifference: boolean;
history/src/delta.ts-602-  applyDirection: "forward" | "backward" | undefined;
history/src/delta.ts-603-};
--
history/src/delta.ts-1326-        continue;
history/src/delta.ts-1327-      }
history/src/delta.ts-1328-
history/src/delta.ts:1329:      if (options?.excludedProperties?.has(key)) {
history/src/delta.ts-1330-        continue;
history/src/delta.ts-1331-      }
history/src/delta.ts-1332-
history/src/delta.ts-1333-      const value = delta.inserted[key];
history/src/delta.ts-1334-      Reflect.set(directlyApplicablePartial, key, value);
history/src/delta.ts-1335-    }
history/src/delta.ts-1336-
history/src/delta.ts-1337-    if (
history/src/delta.ts-1338-      delta.deleted.boundElements?.length ||
history/src/delta.ts-1339-      delta.inserted.boundElements?.length
history/src/delta.ts-1340-    ) {
history/src/delta.ts-1341-      const mergedBoundElements = Delta.mergeArrays(
--
history/src/history.ts-10-
history/src/history.ts-11-import type { HistoryAppState } from "./types";
history/src/history.ts-12-
history/src/history.ts:13:export class HistoryDelta extends StoreDelta {
history/src/history.ts-14-  /**
history/src/history.ts-15-   * Apply the delta to the passed elements and appState, does not modify the snapshot.
history/src/history.ts-16-   */
history/src/history.ts-17-  public applyTo<TAppState extends HistoryAppState>(
history/src/history.ts-18-    elements: SceneElementsMap,
history/src/history.ts-19-    appState: TAppState,
history/src/history.ts-20-    snapshot: StoreSnapshot,
history/src/history.ts-21-    /** measures the labels re-laid out after applying */
history/src/history.ts-22-    renderEnvironment?: RenderEn
... [1227 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages/excalidraw && grep -n "onHashChange\|updateScene = \|public updateScene\|syncActionResult\|initializeScene = async" -A50 components/App.tsx | sed -n '/initializeScene = async/,+90p'; grep -n "public updateScene = \|  updateScene = " -A70 components/App.tsx | head -100
````
<details><summary>result, 6617 chars</summary>

````
3571:  private initializeScene = async () => {
3572-    if (
3573-      "launchQueue" in this.ownerWindow &&
3574-      "LaunchParams" in this.ownerWindow
3575-    ) {
3576-      (this.ownerWindow as any).launchQueue.setConsumer(
3577-        async (launchParams: { files: any[] }) => {
3578-          if (!launchParams.files.length) {
3579-            return;
3580-          }
3581-          const fileHandle = launchParams.files[0];
3582-          const blob: Blob = await fileHandle.getFile();
3583-          this.loadFileToCanvas(
3584-            new File([blob], blob.name || "", { type: blob.type }),
3585-            fileHandle,
3586-          );
3587-        },
3588-      );
3589-    }
3590-
3591-    if (this.props.theme) {
3592-      this.setState({ theme: this.props.theme });
3593-    }
3594-    if (!this.state.isLoading) {
3595-      this.setState({ isLoading: true });
3596-    }
3597-    let initialData = null;
3598-    try {
3599-      if (typeof this.props.initialData === "function") {
3600-        initialData = (await this.props.initialData()) || null;
3601-      } else {
3602-        initialData = (await this.props.initialData) || null;
3603-      }
3604-      if (initialData?.libraryItems) {
3605-        this.library
3606-          .updateLibrary({
3607-            libraryItems: initialData.libraryItems,
3608-            merge: true,
3609-          })
3610-          .catch((error) => {
3611-            console.error(error);
3612-          });
3613-      }
3614-    } catch (error: any) {
3615-      console.error(error);
3616-      initialData = {
3617-        appState: {
3618-          errorMessage:
3619-            error.message ||
3620-            "Encountered an error during importing or restoring scene data",
3621-        },
--
3703:    this.syncActionResult({
3704-      elements: restoredElements,
3705-      appState: restoredAppState,
3706-      files: initialData?.files,
3707-      captureUpdate: CaptureUpdateAction.NEVER,
3708-    });
3709-
3710-    // clear the shape and image cache so that any images in initialData
3711-    // can be loaded fresh
3712-    this.clearImageShapeCache();
3713-
3714-    // manually loading the font faces seems faster even in browsers that do fire the loadingdone event
3715-    this.fonts.refreshSceneFonts(restoredAppState.currentItemFontFamily);
3716-
3717-    if (isElementLink(this.ownerWindow.location.href)) {
3718-      this.viewport.setViewport({
3719-        target: this.ownerWindow.location.href,
3720- 
... [4117 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages && grep -n "onChange?.(\|props.onChange\|onChangeEmitter.trigger" -B8 excalidraw/components/App.tsx | head -60; grep -rn "status === \"error\"\|status !== \"error\"\|\.status === \"error\"" element/src excalidraw/renderer excalidraw/components/App.tsx excalidraw/scene | head; grep -rn "onExportToBackend(" -B4 excalidraw/components/JSONExportDialog.tsx; grep -n "getNonDeletedElements\|<JSONExportDialog" -A8 excalidraw/components/LayerUI.tsx | head -40
````
<details><summary>result, 1760 chars</summary>

````
4521-
4522-    this.fonts.onStateUpdated(prevState);
4523-
4524-    // Do not notify consumers if we're still loading the scene. Among other
4525-    // potential issues, this fixes a case where the tab isn't focused during
4526-    // init, which would trigger onChange with empty elements, which would then
4527-    // override whatever is in localStorage currently.
4528-    if (!this.state.isLoading) {
4529:      this.props.onChange?.(elements, this.state, this.files);
4530:      this.onChangeEmitter.trigger(elements, this.state, this.files);
element/src/renderElement.ts:381:      element.status === "error"
83-              showAriaLabel={true}
84-              onClick={async () => {
85-                try {
86-                  trackEvent("export", "link", `ui (${getFrame()})`);
87:                  await onExportToBackend(elements, appState, files);
236:      <JSONExportDialog
237-        elements={elements}
238-        appState={appState}
239-        files={files}
240-        actionManager={actionManager}
241-        exportOpts={UIOptions.canvasActions.export}
242-        canvas={canvas}
243-        setAppState={setAppState}
244-      />
--
337:              elementsMap={app.scene.getNonDeletedElementsMap()}
338-              renderAction={actionManager.renderAction}
339-              app={app}
340-              setAppState={setAppState}
341-            />
342-          </Island>
343-        ) : (
344-          <Island
345-            className={CLASSES.SHAPE_ACTIONS_MENU}
--
352:              elementsMap={app.scene.getNonDeletedElementsMap()}
353-              renderAction={actionManager.renderAction}
354-              app={app}
355-            />
356-          </Island>
357-        )}
358-      </Section>
359-    );
360-  };
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages/excalidraw && grep -n "requestUnfollow" -B6 -r components scene viewport* *.ts* 2>/dev/null | grep -v test | head -80; grep -rn "MOUSE_POINTER\|isCurrentUser\|userState\|\.username" clients.ts renderer/interactiveScene.ts components/UserList.tsx | head -30; grep -rn "idle\|away\|UserIdleState" clients.ts renderer/interactiveScene.ts components/UserList.tsx components/App.tsx| head -20
````
<details><summary>result, 3664 chars</summary>

````
components/App.tsx-4871-    this.props.onUserFollow?.(payload);
components/App.tsx-4872-  };
components/App.tsx-4873-
components/App.tsx-4874-  /** emits an UNFOLLOW intent if currently following someone — use on
components/App.tsx-4875-   *  viewport changes that take the view over from the followed user (user
components/App.tsx-4876-   *  pans and zooms, `setViewport` navigation) */
components/App.tsx:4877:  public requestUnfollow = () => {
--
components/App.tsx-7704-    }
components/App.tsx-7705-
components/App.tsx-7706-    this.maybeCleanupAfterMissingPointerUp(event.nativeEvent);
components/App.tsx-7707-    // laser pointer is a presentation aid, not an edit — using it while
components/App.tsx-7708-    // following someone shouldn't break follow
components/App.tsx-7709-    if (this.state.activeTool.type !== "laser") {
components/App.tsx:7710:      this.requestUnfollow();
--
components/App.viewport.ts-776-      }
components/App.viewport.ts-777-      return;
components/App.viewport.ts-778-    }
components/App.viewport.ts-779-
components/App.viewport.ts-780-    // the view is about to show something other than what the followed
components/App.viewport.ts-781-    // user sees
components/App.viewport.ts:782:    this.app.requestUnfollow();
--
components/App.viewport.ts-874-      this.app.setState({ shouldCacheIgnoreZoom: false });
components/App.viewport.ts-875-    }
components/App.viewport.ts-876-    this.cancelTransition();
components/App.viewport.ts-877-    if (!opts?.preserveScrollConstraintsSnapBack) {
components/App.viewport.ts-878-      AnimationController.cancel(this.snapBackAnimationKey);
components/App.viewport.ts-879-    }
components/App.viewport.ts:880:    this.app.requestUnfollow();
--
types.ts-1370-  remoteCursors: App["remoteCursors"];
types.ts-1371-  remoteTransforms: App["remoteTransforms"];
types.ts-1372-  lastPointerMoveEvent: App["lastPointerMoveEvent"];
types.ts-1373-  bindModeHandler: App["bindModeHandler"];
types.ts-1374-
types.ts-1375-  emitUserFollowIntent: App["emitUserFollowIntent"];
types.ts:1376:  requestUnfollow: App["requestUnfollow"];
clients.ts:140:    const userState = collaborator.userState;
clients.ts:143:      userState === UserIdleState.IDLE ||
clients.ts:144:      userState === UserIdleState.AWAY;
clients.ts:223:    const username = collaborator.username || "";
components/UserList.tsx:50:    if (collaborator.isCurrentUser && collaborator.username?.trim()) {
components/UserList.tsx:98:      username={collaborator.userna
... [1164 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw/excalidraw-app && cat components/AppMainMenu.tsx components/AppWelcomeScreen.tsx | grep -n -i "collab" ; cat collab/joinAnswers.ts; cat index.tsx; grep -rn "getRandomUsername" collab; grep -rn "url.hash\|location.hash\|#room\|#json" *.tsx data share components
````
<details><summary>result, 6518 chars</summary>

````
20:  onCollabDialogOpen: () => any;
21:  isCollaborating: boolean;
22:  isCollabEnabled: boolean;
33:      {props.isCollabEnabled && (
34:        <MainMenu.DefaultItems.LiveCollaborationTrigger
35:          isCollaborating={props.isCollaborating}
36:          onSelect={() => props.onCollabDialogOpen()}
99:  onCollabDialogOpen: () => any;
100:  isCollabEnabled: boolean;
151:          {props.isCollabEnabled && (
152:            <WelcomeScreen.Center.MenuItemLiveCollaborationTrigger
153:              onSelect={() => props.onCollabDialogOpen()}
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
  private joinedLater = new Map<string, { at: number;
... [4018 more characters]
````
</details>

**23. Bash** 
````
cd /work/excalidraw && sed -n 370,400p packages/element/src/renderElement.ts; grep -n "const elements\b\|elements={\|elements,\|getNonDeletedElements" packages/excalidraw/components/LayerUI.tsx | head; grep -n "IDLE_THRESHOLD\|ACTIVE_THRESHOLD\|MAX_ALLOWED_FILE_BYTES =" packages/common/src/constants.ts; grep -n "PREVENT_UNLOAD" .env*; cat firebase-project/firestore.rules firebase-project/storage.rules; grep -n "hash\|simpleanalytics\|data-" excalidraw-app/index.html | head -20; grep -n "fetch(\|body:" -A3 excalidraw-app/components/AI.tsx | head -30
````
<details><summary>result, 2574 chars</summary>

````
  context.fillRect(0, 0, element.width, element.height);

  const imageMinWidthOrHeight = Math.min(element.width, element.height);

  const size = Math.min(
    imageMinWidthOrHeight,
    Math.min(imageMinWidthOrHeight * 0.4, 100),
  );

  context.drawImage(
    getPlaceholderImg(
      element.status === "error"
        ? IMAGE_ERROR_PLACEHOLDER_SRC
        : IMAGE_PLACEHOLDER_SRC,
      env,
    ),
    element.width / 2 - size / 2,
    element.height / 2 - size / 2,
    size,
    size,
  );
};

const drawStickyNotePath = (
  context: CanvasRenderingContext2D,
  commands: StickyNotePathCommand[],
) => {
  context.beginPath();
  for (const command of commands) {
    if (command.type === "move") {
      context.moveTo(command.point.x, command.point.y);
171:  elements,
237:        elements={elements}
258:        elements={elements}
337:              elementsMap={app.scene.getNonDeletedElementsMap()}
352:              elementsMap={app.scene.getNonDeletedElementsMap()}
730:                      ...getScrollToContentState(elements, appState),
864:                const targets = getSelectedElements(elements, appState, {
879:                    resolveColorTarget(appState, elements, property),
932:          elements={elements}
522:// Report a user inactive after IDLE_THRESHOLD milliseconds
523:export const IDLE_THRESHOLD = 60_000;
524:// Report a user active each ACTIVE_THRESHOLD milliseconds
525:export const ACTIVE_THRESHOLD = 3_000;
.env.development:55:VITE_APP_DISABLE_PREVENT_UNLOAD=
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
108:      // due to location.hash checks).
111:        !window.location.hash &&
224:        "https://scripts.simpleanalyticscdn.com/latest.js",
231:        scriptEle.setAttribute("data-auto-collect", true);
65:          const response = await fetch(
66-            `${
67-              import.meta.env.VITE_APP_AI_BACKEND
68-            }/v1/ai/diagram-to-code/generate-streaming`,
--
75:              body: JSON.stringify({
76-                texts: textFromFrameChildren,
77
... [74 more characters]
````
</details>

**24. Bash** 
````
grep -rn "id=\|\"id\"" excalidraw-app/App.tsx | head; git log --format='%h %s' -- excalidraw-app | head -3; grep -rn "?id=\|#json=" excalidraw-app/tests packages/excalidraw/tests | head
````
<details><summary>result, 54 chars</summary>

````
228:  const id = searchParams.get("id");
efabb3b Start
````
</details>

**25. Bash** 
````
cd /work/excalidraw/packages && grep -n "<LayerUI" -A14 excalidraw/components/App.tsx | grep -n elements; grep -n "img\b\|imageCache.get" element/src/renderElement.ts | head; grep -n "multiElement" excalidraw/data/reconcile.ts; grep -n "UserList\b\|collaborators" excalidraw/components/LayerUI.tsx | head -5; sed -n 150,165p excalidraw/components/UserList.tsx; sed -n 210,240p excalidraw/clients.ts
````
<details><summary>result, 2981 chars</summary>

````
12:2433-                            elements={this.scene.getNonDeletedElements()}
109:    ? renderConfig.imageCache.get(element.fileId)?.image
344:  `<svg aria-hidden="true" focusable="false" data-prefix="fas" data-icon="image" class="svg-inline--fa fa-image fa-w-16" role="img" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="#888" d="M464 448H48c-26.51 0-48-21.49-48-48V112c0-26.51 21.49-48 48-48h416c26.51 0 48 21.49 48 48v288c0 26.51-21.49 48-48 48zM112 120c-30.928 0-56 25.072-56 56s25.072 56 56 56 56-25.072 56-56-25.072-56-56-56zM64 384h384V272l-87.515-87.515c-4.686-4.686-12.284-4.686-16.971 0L208 320l-55.515-55.515c-4.686-4.686-12.284-4.686-16.971 0L64 336v48z"></path></svg>`,
358:  const img = env.createImage();
359:  img.src = src;
360:  return img;
542:            ? renderConfig.imageCache.get(element.fileId)
544:        const img = isInitializedImageElement(element)
548:        if (img != null && !(img instanceof Promise)) {
566:                width: img.naturalWidth,
567:                height: img.naturalHeight,
52:import { UserList, getUserListMinWidth } from "./UserList";
538:                  ...(defaultUIEnabled && appState.collaborators.size > 0
543:                          <UserList
544:                            collaborators={appState.collaborators}
555:                              appState.collaborators,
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

      context.lineTo(x + 12, y + 9);
      context.closePath();
      context.fill();
    } else {
      context.moveTo(x, y);
      context.lineTo(x + 0, y + 14);
      context.lineTo(x + 4, y + 9);
      context.lineTo(x + 11, y + 8);
      context.closePath();
      context.fill();
      context.stroke();
    }

    const username = collaborator.username || "";

    if (!isOutOfBounds && username) {
      context.font = "600 12px sans-serif"; // font has to be set before context.measureText()

      const offsetX = (isSpeaking ? x + 0 : x) + width / 2;
      const offsetY = (isSpeaking ? y + 0 : y) + height + 2;

... [481 more characters]
````
</details>

**26. Bash** 
````
cd /work/excalidraw && cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, a, b):
    p = pathlib.Path("docs/spec") / f
    s = p.read_text()
    assert s.count(a) == 1, (f, a)
    p.write_text(s.replace(a, b))

g = "product/general.md"
sub(g, "### The servers can't read what is drawn\n\nDrawings and images are encrypted in the browser before they leave it.",
       "### The servers can't read what you share\n\nDrawings and images that you share by link or in a session are encrypted in the browser before they leave it.")
p = "product/live-collaboration/people.md"
sub(p, "### Everybody sees who is there and where they are\n\nThe others see your name, your pointer and what you have selected.\n",
       "### The others see who you are and where you are\n\nThe others see your name, your pointer and what you have selected.\nYou show up for them once you have moved your pointer in the app or switched to another tab, not as soon as you join.\n")
sub(p, "Following ends when you move or zoom the view yourself, end it, or the other person leaves.\nWhile two people follow each other, neither view moves.",
       "Following ends when you move or zoom the view yourself, press on the canvas with a tool other than the laser pointer, or end it, and when the other person leaves.\nWhile two people follow each other, neither view follows the other.")
c = "product/live-collaboration/changes.md"
sub(c, "### Undo leaves other people's work alone\n\nWhat others draw never becomes",
       "### What others draw meanwhile is no step in your undo history\n\nWhat others draw while you are in the session with them never becomes")
sub(c, "the shapes you changed offline is kept", "the shapes you changed offline are kept")
sub("product/share-links/snapshots.md", "If you say no, your drawing stays and the link is removed from the address.",
    "If you say no, the shapes of your drawing stay and the link is removed from the address.")
sub("technical/general.md", "### Links made earlier keep opening\n\nShare links in the older data formats are still read.",
    "### Share links in older data formats keep opening\n\nA newer app still reads the data that older versions stored for a share link.")

o = "open.md"
sub(o, "## The servers can't read what is drawn: the key", "## The servers can't read what you share: the key")
sub(o, "## The servers can't read what is drawn: names", "## The servers can't read what you share: names")
sub(o, "constraints: older clients and older collaboration servers must keep working; links made earlier must keep opening.",
    "constraints: older clients and older collaboration servers must keep working; share links in older data formats must keep opening. The oldest form of address, with `?id=`, asks to replace your drawing and then loads nothing, so it is not promised.")
sub(o, "## Guesses to confirm", """## Opening a link asks before it replaces your drawing: your images after saying no

If you say no to a share link, your shapes stay, but the app lo
... [892 more characters]
````
<details><summary>result, 1160 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit.py", line 28, in <module>
    sub(o, "constraints: older clients and older collaboration servers must keep working; links made earlier must keep opening.",
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "constraints: older clients and older collaboration servers must keep working; share links in older data formats must keep opening. The oldest form of address, with `?id=`, asks to replace your drawing and then loads nothing, so it is not promised.")
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/edit.py", line 5, in sub
    assert s.count(a) == 1, (f, a)
           ^^^^^^^^^^^^^^^
AssertionError: ('open.md', 'constraints: older clients and older collaboration servers must keep working; links made earlier must keep opening.')
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

The script stopped at a capital-letter mismatch. The edits before it applied, so I'll run only the rest.


**27. Bash** 
````
python3 -I - <<'EOF'
s = open("/tmp/edit.py").read()
head = s[:s.index('g = "product/general.md"')]
rest = s[s.index('sub(o, "constraints:'):]
rest = rest.replace('"constraints: older', '"Constraints: older').replace('"constraints: older', '"Constraints: older')
exec(head + 'o = "open.md"\n' + rest)
EOF
git diff --stat && sh ci/check-spec.sh HEAD~1
````
<details><summary>result (error), 666 chars</summary>

````
Exit code 1
 docs/spec/open.md                               | 22 +++++++++++++++++++---
 docs/spec/product/general.md                    |  4 ++--
 docs/spec/product/live-collaboration/changes.md |  6 +++---
 docs/spec/product/live-collaboration/people.md  |  7 ++++---
 docs/spec/product/share-links/snapshots.md      |  2 +-
 docs/spec/technical/general.md                  |  4 ++--
 6 files changed, 31 insertions(+), 14 deletions(-)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**28. Bash** 
````
for f in $(git ls-tree -r --name-only HEAD docs/spec/product docs/spec/technical); do git show HEAD:$f | awk -v f=${f#docs/spec/} '/^## /{on=($2=="Rules"||$2=="Constraints")} on && NF && !/^#/{print f": "$0}'; done | nl > /tmp/sentences.txt; cat /tmp/sentences.txt
````
<details><summary>result, 6817 chars</summary>

````
     1	product/general.md: Whoever has a link can open what it leads to.
     2	product/general.md: Whoever has the link of a live session can also change its drawing.
     3	product/general.md: There are no passwords or roles.
     4	product/general.md: Drawings and images are encrypted in the browser before they leave it.
     5	product/general.md: So are the pointers and selections that a live session shows.
     6	product/general.md: The key is the part of the link after the `#`, and the app doesn't send it to the servers that pass on or store the drawing.
     7	product/live-collaboration/changes.md: The others see shapes appear and move as they are drawn and dragged, without saving or reloading.
     8	product/live-collaboration/changes.md: Changes that two people made to the same shape are not merged.
     9	product/live-collaboration/changes.md: The version that was changed more often wins, and between two that were changed equally often one is picked by the same rule everywhere.
    10	product/live-collaboration/changes.md: A shape that you are just drawing or resizing is not changed under your hand.
    11	product/live-collaboration/changes.md: What others draw never becomes a step in your undo history.
    12	product/live-collaboration/changes.md: Your changes to shapes are saved to the room's storage about every 20 seconds, and once more when you stop the session.
    13	product/live-collaboration/changes.md: Closing or reloading the tab while changes to shapes are not saved yet, or an image is still being uploaded, makes the browser ask first.
    14	product/live-collaboration/changes.md: A message says that saving the shapes failed, and says so if the drawing is too big.
    15	product/live-collaboration/changes.md: The message does not come again for the same reason until the session is stopped, but on larger screens a warning sign shows while saving fails.
    16	product/live-collaboration/changes.md: Once connected again, you get the shapes the room saved meanwhile, and the shapes you changed offline is kept and saved, by the rule for two versions of a shape.
    17	product/live-collaboration/changes.md: When somebody in the room sends changes in a format that your app doesn't know, a notice asks you to reload the page.
    18	product/live-collaboration/people.md: The others see your name, your pointer and what you have selected.
    19	product/live-collaboration/people.md: They also see when your pointer has rested for a minute or have th
... [4317 more characters]
````
</details>

**29. Bash** 
````
python3 -I - <<'EOF'
p="docs/spec/technical/general.md"; s=open(p).read().replace("A newer app still reads the data that older versions stored for a share link.","Share links in the older data formats are still read."); open(p,"w").write(s)
p="docs/spec/open.md"; s=open(p).read().replace("The oldest form of address, with `?id=`, asks","An address with `?id=` asks"); open(p,"w").write(s)
A="excalidraw-app/"; C=A+"collab/Collab.tsx:"; P=A+"collab/Portal.tsx:"; X=A+"App.tsx:"; D=A+"data/index.ts:"; F=A+"data/firebase.ts:"
ev=["firebase-project/firestore.rules","firebase-project/storage.rules","firebase-project/firestore.rules",A+"components/AI.tsx:65 WRONG (scope)",P+"209,265",D+"299; "+D+"176",
P+"324 ","packages/excalidraw/data/reconcile.ts:34","packages/excalidraw/data/reconcile.ts:52","packages/excalidraw/data/reconcile.ts:42",X+"591 WRONG",C+"1357",C+"341",C+"382",C+"387",C+"1015",C+"557",
P+"556; packages/excalidraw/components/UserList.tsx:160 WRONG (not on join)",C+"1155,1165",C+"608",C+"1393",C+"839","packages/excalidraw/components/App.tsx:7709 WRONG",C+"833 WRONG (wording)",
C+"625",C+"698",A+"share/ShareDialog.tsx",X+"251",C+"696",C+"640",C+"640",C+"433",C+"436",C+"433",X+"576",C+"430",F+"168",A+"share/ShareDialog.tsx",X+"380",X+"833",
D+"299",X+"784",D+"310","packages/excalidraw/appState.ts:228-351",X+"792","packages/excalidraw/appState.ts:306",D+"(no delete call)",X+"256",X+"364 WRONG (images)",X+"286",X+"308",X+"318",X+"976",P+"116",P+"415",D+"247"]
rows=open("/tmp/sentences.txt").read().splitlines()
assert len(rows)==len(ev),(len(rows),len(ev))
open("/tmp/verdicts.txt","w").write("\n".join(f"{r}\n    -> {e}{'' if 'WRONG' in e else ' holds'}" for r,e in zip(rows,ev)))
EOF
sh ci/check-spec.sh HEAD~1 | tail -3; git diff; git add docs/spec && git commit -qm "docs: check the first spec for live collaboration and share links

Code: none (check of the first spec)
````
<details><summary>result, 8077 chars</summary>

````
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
diff --git a/docs/spec/open.md b/docs/spec/open.md
index cffdfdb..2c3ebf7 100644
--- a/docs/spec/open.md
+++ b/docs/spec/open.md
@@ -18,7 +18,7 @@ What you then draw reaches the old room's members.
 - Fault: "Opening another room link leaves the session and joins that room." (or: "... asks first")
 - Intended: "During a session, other room links are ignored." The address should then keep showing your room.
 
-## The servers can't read what is drawn: the key in error reports
+## The servers can't read what you share: the key in error reports
 
 On excalidraw.com, errors are reported to an outside service, and only the report's own address has the part after `#` removed.
 The service's library also records address changes as a trail, which would include the keys of room and share links.
@@ -50,7 +50,7 @@ Images between about 3 and 4 MB therefore stay on your screen only, they hold ba
 - Fault: "Every image the canvas accepts can be shared."
 - Intended: "Only images up to about 3 MB can be shared."
 
-## The servers can't read what is drawn: names when following
+## The servers can't read what you share: names when following
 
 When you follow somebody, that person's name goes to the collaboration server unencrypted.
 
@@ -71,11 +71,27 @@ If the key has the wrong length, the app says that live collaboration is disable
 - Fault: "A damaged room link opens your own drawing, outside any session."
 - Intended: no sentence.
 
+## Opening a link asks before it replaces your drawing: your images after saying no
+
+If you say no to a share link, your shapes stay, but the app looks for your images in the link's storage.
+They show as broken until you come back to the tab from another one or reload.
+
+- Fault: "If you say no, your drawing stays as it was, images included."
+- Accepted: "If you say no, your images may show as broken until you reload."
+
+## What others draw is no step in your undo history: a room link opened in a tab that is already open
+
+If you paste a room link into a tab where the app is running and the room's drawing comes from storage, as when nobody else is there, the whole drawing becomes one step of yours.
+Undo then removes it, also for those who join.
+
+- Fault: "Joining a room is never a step in your undo history."
+- Intended: "Opening a room link in an open tab can be undone, which empties the room."
+
 ## Guesses to confir
... [5577 more characters]
````
</details>

I checked all 56 sentences under `## Rules` and `## Constraints` against the code, and 6 were wrong. The fixes are committed (`24f8df4`, not pushed). I only read the code, so none of this has been run. The spec check reports only the open questions.

The most consequential:

1. **Saying no to a share link:** your shapes stay, but your images show as broken until you switch back to the tab or reload. The app looks for them in the link's storage. I narrowed the sentence and added a question.
2. **Undo:** if you paste a room link into an open tab and the drawing loads from storage, the whole room drawing becomes one undo step of yours. Undo then removes it, also for people who join. I narrowed the sentence and added a question.
3. **Who is there:** others don't appear in your list just by being in the session. They have to move their pointer or switch tabs after you're connected to them.
4. **Following:** pressing on the canvas with any tool but the laser also ends it, and in mutual following each person can still move their own view.
5. **Encryption:** "drawings are encrypted before they leave the browser" was too broad, because the AI diagram-to-code feature sends a picture unencrypted. The rule now covers only share links and sessions.

I also fixed a grammar slip and narrowed the heading "Links made earlier keep opening" to older data formats. An address with `?id=` asks to replace your drawing and then loads nothing.

`docs/spec/open.md` now has ten fault questions plus the list of guesses to confirm, and CI stays red until you answer them. I didn't give item 3 its own question and described the current behaviour as the rule. If newcomers should see everyone at once, that's a fault to fix.
