# 0-1 / judge


**1. Bash** 
````
cd /work/excalidraw; cat docs/spec/README.md; cat docs/spec/product/share-links/links.md docs/spec/product/collaboration/*.md docs/spec/product/general.md; cat docs/spec/technical/collaboration.md docs/spec/technical/general.md; ls excalidraw-app excalidraw-app/collab excalidraw-app/data
````
<details><summary>result, 14430 chars</summary>

````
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other e
... [11930 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Collab.tsx
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/9544bb4b-1148-4345-8310-0909ab8d9871/tool-results/bs4r1ra1e.txt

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

**3. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Portal.tsx collab/joinAnswers.ts collab/reconnectPacing.ts
````
<details><summary>result, 29746 chars</summary>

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
... [27246 more characters]
````
</details>

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat App.tsx | sed -n 150,520p; grep -n "isCollabDisabled\|isRunningInIframe\|isOffline\|ShareDialog\|CollaborationTrigger\|beforeunload\|unload\|onExportToBackend\|exportToBackend" App.tsx
````
<details><summary>result, 13277 chars</summary>

````
import { ExcalidrawPlusPromoBanner } from "./components/ExcalidrawPlusPromoBanner";
import { AppSidebar } from "./components/AppSidebar";

import type { CollabAPI } from "./collab/Collab";

polyfill();

window.EXCALIDRAW_THROTTLE_RENDER = true;

declare global {
  interface BeforeInstallPromptEventChoiceResult {
    outcome: "accepted" | "dismissed";
  }

  interface BeforeInstallPromptEvent extends Event {
    prompt(): Promise<void>;
    userChoice: Promise<BeforeInstallPromptEventChoiceResult>;
  }

  interface WindowEventMap {
    beforeinstallprompt: BeforeInstallPromptEvent;
  }
}

let pwaEvent: BeforeInstallPromptEvent | null = null;

// Adding a listener outside of the component as it may (?) need to be
// subscribed early to catch the event.
//
// Also note that it will fire only if certain heuristics are met (user has
// used the app for some time, etc.)
window.addEventListener(
  "beforeinstallprompt",
  (event: BeforeInstallPromptEvent) => {
    // prevent Chrome <= 67 from automatically showing the prompt
    event.preventDefault();
    // cache for later use
    pwaEvent = event;
  },
);

let isSelfEmbedding = false;

if (window.self !== window.top) {
  try {
    const parentUrl = new URL(document.referrer);
    const currentUrl = new URL(window.location.href);
    if (parentUrl.origin === currentUrl.origin) {
      isSelfEmbedding = true;
    }
  } catch (error) {
    // ignore
  }
}

const shareableLinkConfirmDialog = {
  title: t("overwriteConfirm.modal.shareableLink.title"),
  description: (
    <Trans
      i18nKey="overwriteConfirm.modal.shareableLink.description"
      bold={(text) => <strong>{text}</strong>}
      br={() => <br />}
    />
  ),
  actionLabel: t("overwriteConfirm.modal.shareableLink.button"),
  color: "danger",
} as const;

const initializeScene = async (opts: {
  collabAPI: CollabAPI | null;
  excalidrawAPI: ExcalidrawImperativeAPI;
}): Promise<
  { scene: ExcalidrawInitialDataState | null } & (
    | { isExternalScene: true; id: string; key: string }
    | { isExternalScene: false; id?: null; key?: null }
  )
> => {
  const searchParams = new URLSearchParams(window.location.search);
  const id = searchParams.get("id");
  const jsonBackendMatch = window.location.hash.match(
    /^#json=([a-zA-Z0-9_-]+),([a-zA-Z0-9_-]+)$/,
  );
  const externalUrlMatch = window.location.hash.match(/^#url=(.*)$/);

  const localDataState = importFromLocalStorage();

  let scene: Omit<
    RestoredDataState,
    // we're not storing files
... [10777 more characters]
````
</details>

**5. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/index.ts data/firebase.ts data/syncable.ts 2>/dev/null; cat data/FileManager.ts | sed -n 1,400p
````
<details><summary>result, 27503 chars</summary>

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
... [25003 more characters]
````
</details>

**6. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 1,330p collab/Collab.tsx
````
<details><summary>result, 10759 chars</summary>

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
... [8259 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 330,720p collab/Collab.tsx
````
<details><summary>result, 12490 chars</summary>

````
  isCollaborating = () => appJotaiStore.get(isCollaboratingAtom)!;

  private setIsCollaborating = (isCollaborating: boolean) => {
    appJotaiStore.set(isCollaboratingAtom, isCollaborating);
  };

  private onUnload = () => {
    this.queueSceneUpdate.flush();
    this.destroySocketClient({ isUnload: true });
  };

  private beforeUnload = withBatchedUpdates((event: BeforeUnloadEvent) => {
    const syncableElements = getSyncableElements(
      this.getSceneElementsIncludingDeleted(),
    );

    if (
      this.isCollaborating() &&
      (this.fileManager.shouldPreventUnload(syncableElements) ||
        !isSavedToFirebase(this.portal, syncableElements))
    ) {
      // this won't run in time if user decides to leave the site, but
      //  the purpose is to run in immediately after user decides to stay
      this.saveCollabRoomToFirebase(syncableElements);

      if (import.meta.env.VITE_APP_DISABLE_PREVENT_UNLOAD !== "true") {
        preventUnload(event);
      } else {
        console.warn(
          "preventing unload disabled (VITE_APP_DISABLE_PREVENT_UNLOAD)",
        );
      }
    }
  });

  saveCollabRoomToFirebase = async (
    syncableElements: readonly SyncableExcalidrawElement[],
  ) => {
    syncableElements = cloneJSON(syncableElements);
    try {
      const storedElements = await saveToFirebase(
        this.portal,
        syncableElements,
        this.excalidrawAPI.getAppState(),
      );

      this.resetErrorIndicator();

      // a save that outlives this instance leaves the scene alone
      if (this.mounted && this.isCollaborating() && storedElements) {
        this.handleRemoteSceneUpdate(this._reconcileElements(storedElements));
      }
    } catch (error: any) {
      const errorMessage = /is longer than.*?bytes/.test(error.message)
        ? t("errors.collabSaveFailed_sizeExceeded")
        : t("errors.collabSaveFailed");

      if (
        !this.state.dialogNotifiedErrors[errorMessage] ||
        !this.isCollaborating()
      ) {
        this.setErrorDialog(errorMessage);
        this.setState({
          dialogNotifiedErrors: {
            ...this.state.dialogNotifiedErrors,
            [errorMessage]: true,
          },
        });
      }

      if (this.isCollaborating()) {
        this.setErrorIndicator(errorMessage);
      }

      console.error(error);
    }
  };

  stopCollaboration = (keepRemoteState = true) => {
    // a change waiting for its turn still goes to the room it was made in
    this.queueSceneUpdate.f
... [9990 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 720,1300p collab/Collab.tsx
````
<details><summary>result, 18493 chars</summary>

````
      INITIAL_SCENE_UPDATE_TIMEOUT,
    );

    // All socket listeners are moving to Portal
    const socket = this.portal.socket;
    const handleMessage = (
      decryptedData: ValueOf<SocketUpdateDataSource>,
      /** the message came in a frame of the second format with a scene update */
      withSceneUpdate = false,
    ) => {
      switch (decryptedData.type) {
        case WS_SUBTYPES.INVALID_RESPONSE:
          return;
        case WS_SUBTYPES.INIT: {
          if (!this.portal.socketInitialized) {
            this.initializeRoom({ fetchScene: false });
            const remoteElements = toBrandedType<
              readonly RemoteExcalidrawElement[]
            >(decryptedData.payload.elements);
            const reconciledElements = this._reconcileElements(remoteElements, {
              fromRoom: true,
            });
            this.handleRemoteSceneUpdate(reconciledElements);
            // noop if already resolved via init from firebase
            scenePromise.resolve({
              elements: reconciledElements,
              scrollToContent: true,
            });
          }
          break;
        }
        case WS_SUBTYPES.UPDATE: {
          const { elements, patches, socketId } = decryptedData.payload;
          this.handleRemoteSceneUpdate(
            this._reconcileElements(
              toBrandedType<readonly RemoteExcalidrawElement[]>(
                patches?.length
                  ? mergeByIndex(elements, this.applyPatches(patches, socketId))
                  : elements,
              ),
              { fromRoom: true },
            ),
            {
              animateTransforms: socketId ? { collaboratorId: socketId } : true,
            },
          );
          break;
        }
        case WS_SUBTYPES.ELEMENTS_REQUEST: {
          const { ids } = decryptedData.payload;
          if (Array.isArray(ids)) {
            this.portal.resendElements(ids);
          }
          break;
        }
        case WS_SUBTYPES.MOUSE_LOCATION: {
          const { pointer, button, username, samples, withScene } =
            decryptedData.payload;

          const socketId: SocketUpdateDataSource["MOUSE_LOCATION"]["payload"]["socketId"] =
            decryptedData.payload.socketId ||
            // @ts-ignore legacy, see #2094 (#2097)
            decryptedData.payload.socketID;

          // pointer updates arrive many times a second: only touch React
          // state when something other than the pointer changed
          const
... [15993 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 520,860p App.tsx; sed -n 960,1220p App.tsx
````
<details><summary>result, 19597 chars</summary>

````
            fileIds,
          ).then(({ loadedFiles, erroredFiles }) => {
            excalidrawAPI.addFiles(loadedFiles);
            updateStaleImageStatuses({
              excalidrawAPI,
              erroredFiles,
              elements: excalidrawAPI.getSceneElementsIncludingDeleted(),
            });
            FileStatusStore.updateStatuses([
              ...loadedFiles.map((f) => [f.id, "loaded"] as [FileId, "loaded"]),
              ...[...erroredFiles.keys()].map(
                (id) => [id, "error"] as [FileId, "error"],
              ),
            ]);
          });
        } else if (isInitialLoad) {
          if (fileIds.length) {
            LocalData.fileStorage
              .getFiles(fileIds)
              .then(async ({ loadedFiles, erroredFiles }) => {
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
          // on fresh load, clear unused files from IDB (from previous
          // session)
          LocalData.fileStorage.clearObsoleteFiles({
            currentFileIds: fileIds,
          });
        }
      }
    },
    [collabAPI, excalidrawAPI],
  );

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
          
... [17097 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat share/ShareDialog.tsx data/LocalData.ts data/tabSync.ts app_constants.ts; cat components/AppMainMenu.tsx components/AppWelcomeScreen.tsx
````
<details><summary>result, 25086 chars</summary>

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
... [22586 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/packages; cat excalidraw/data/reconcile.ts; grep -n "restoreAppState = \|exportBackground\|viewBackgroundColor" excalidraw/data/json.ts excalidraw/data/restore.ts excalidraw/appState.ts; sed -n '/const serializeAsJSON\|export const serializeAsJSON/,+40p' excalidraw/data/json.ts
````
<details><summary>result, 5262 chars</summary>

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
... [2762 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rn "userToFollow\|onUserFollow\|unfollow\|stopFollow\|UserToFollow" --include=*.tsx --include=*.ts . | grep -v test | grep -v "^./dist\|node_modules\|locales"; 
````
<details><summary>result, 2169 chars</summary>

````
./actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
./actions/actionNavigate.tsx:45:      userToFollow: {
./types.ts:195:export type UserToFollow = {
./types.ts:587:  userToFollow: UserToFollow;
./types.ts:1131:  onUserFollow?: (payload: OnUserFollowedPayload) => void;
./types.ts:1188:   * the editor never sets it; it emits follow/unfollow intents via
./types.ts:1189:   * `onUserFollow` (prop or imperative API) and renders the followed
./types.ts:1192:  userToFollow?: UserToFollow | null;
./types.ts:1603:  onUserFollow: (
./index.tsx:111:    onUserFollow,
./index.tsx:112:    userToFollow,
./index.tsx:258:          onUserFollow={onUserFollow}
./index.tsx:259:          userToFollow={userToFollow}
./components/LayerUI.tsx:545:                            userToFollow={
./components/LayerUI.tsx:546:                              appProps.userToFollow?.socketId || null
./components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
./components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
./components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
./components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
./components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
./components/App.tsx:4871:    this.props.onUserFollow?.(payload);
./components/App.tsx:4878:    if (this.props.userToFollow) {
./components/App.tsx:4880:        userToFollow: this.props.userToFollow,
./components/UserList.tsx:122:  userToFollow: SocketId | null;
./components/UserList.tsx:144:    userToFollow,
./components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
./components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
./components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
./components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
./components/main-menu/MainMenu.tsx:72:                      userToFollow={appProps.userToFollow?.socketId || null}
````
</details>

**13. Bash** 
````
cd /work/excalidraw/packages/excalidraw; cat components/UserList.tsx; cat actions/actionNavigate.tsx; grep -rn "username\|selectedElementIds\|userState" renderer/interactiveScene.ts clientCursor.ts components/canvases/InteractiveCanvas.tsx
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
import { Popover } from "radix-ui";
import clsx from "clsx";
import React, { useLayoutEffect } from "react";
import { flushSync } from "react-dom";

import { isShallowEqual } from "@excalidraw/common";

import { t } from "../i18n";

import { useExcalidrawActionManager } from "./App.context";
import { chevronDownIcon } from "./icons";
import { Island } from "./Island";
import { QuickSearch } from "./QuickSearch";
import { ScrollableList } from "./ScrollableList";
import { Tooltip } from "./Tooltip";

import "./UserList.scss";

import type { ActionManager } from "../actions/manager";
import type { Collaborator, SocketId } from "../types";

export type GoToCollaboratorComponentProps = {
  socketId: SocketId;
  collaborator: Collaborator;
  withName: boolean;
  isBeingFollowed: boolean;
};

const DEFAULT_MAX_AVATARS = 4;
const SHOW_COLLABORATORS_FILTER_AT = 8;

// avatar (28px) + gap (10px)
const AVATAR_SLOT_WIDTH = 38;
// the current user's pill (avatar + chevron + its own padding/border) is
// wider than a plain avatar — reserving this extra width for it keeps it
// from ever being the item that tips the row over and wraps onto its own
// line (chevron 15px + pill's right padding 4px + pill's border 2px)
const PILL_EXTRA_WIDTH = 21;
// a single avatar (28px) + the list's padding (2 × 4px)
const SINGLE_AVATAR_WIDTH = 36;

/**
 * The narrowest the list renders at: a single avatar — the current user's
 * pill, if they're in the list (it's always shown).
 */
export const getUserListMinWidth = (
  collaborators: ReadonlyMap<SocketId, Collaborator>,
) => {
  for (const collaborator of collaborators.values()) {
    if (collaborator.isCurrentUser && collaborator.username?.trim()) {
      return SINGLE_AVATAR_WIDTH + PILL_EXTRA_WIDTH;
    }
  }
  return SINGLE_AVATAR_WIDTH;
};

const ConditionalTooltipWrapper = ({
  shouldWrap,
  children,
  username,
}: {
  shouldWrap: boolean;
  children: React.ReactNode;
  username?: string | null;
}) =>
  shouldWrap ? (
    <Tooltip label={username || "Unknown user"}>{children}</Tooltip>
  ) : (
    <>{children}</>
  );

const renderCollaborator = ({
  actionManager,
  collaborator,
  socketId,
  withName = false,
  shouldWrapWithTooltip = false,
  isBeingFollowed,
}: {
  actionManager: ActionManager;
  collaborator: Collaborator;
  socketId: SocketId;
  withName?: boolean;
  shouldWrapWithTooltip?: boolean;
  isBeingFollowed: boolean;
}) => {
  const data: GoToCollaboratorComponentProps = {
    socketId,
    collabor
... [7539 more characters]
````
</details>

**14. Bash** 
````
cd /work/excalidraw/excalidraw-app; grep -n "queueBroadcastAllElements\|queueSaveToFirebase\|syncElements\|queueSceneUpdate\|broadcastElements\|setUsername" -A12 collab/Collab.tsx | sed -n '/^1[2-9][0-9][0-9][-:]/p'; grep -rn "exportToBackend\|onExportToBackend" ../packages/excalidraw/components/JSONExportDialog.tsx
````
<details><summary>result, 2850 chars</summary>

````
1312:  broadcastElements = (elements: readonly OrderedExcalidrawElement[]) => {
1313-    if (
1314-      getSceneVersion(elements) >
1315-      this.getLastBroadcastedOrReceivedSceneVersion()
1316-    ) {
1317-      // only the send waits for its turn, the version it covers is recorded
1318-      // now. It sends the newest elements, and only the ones changed since
1319-      // they were last sent: nothing changed in between is lost.
1320:      this.queueSceneUpdate(elements);
1321-      this.lastBroadcastedOrReceivedSceneVersion = getSceneVersion(elements);
1322:      this.queueBroadcastAllElements();
1323-    }
1324-  };
1325-
1326-  /**
1327-   * Scene changes go out at the pace pointer batches do, together with the
1328-   * pointer that made them: collaborators get a cursor and what it drags or
1329-   * draws at the same time.
1330-   */
1331:  private queueSceneUpdate = throttleCollabUpdate(
1332-    (elements: readonly OrderedExcalidrawElement[]) => {
1333-      this.pointerBatcher.flush();
1334-      this.portal.broadcastScene(WS_SUBTYPES.UPDATE, elements, false);
1335-    },
1336-  );
1337-
1338:  syncElements = (elements: readonly OrderedExcalidrawElement[]) => {
1339:    this.broadcastElements(elements);
1340:    this.queueSaveToFirebase();
1341-  };
1342-
1343:  queueBroadcastAllElements = throttle(() => {
1344-    this.portal.broadcastScene(
1345-      WS_SUBTYPES.UPDATE,
1346-      this.excalidrawAPI.getSceneElementsIncludingDeleted(),
1347-      true,
1348-    );
1349-    const currentVersion = this.getLastBroadcastedOrReceivedSceneVersion();
1350-    const newVersion = Math.max(
1351-      currentVersion,
1352-      getSceneVersion(this.getSceneElementsIncludingDeleted()),
1353-    );
1354-    this.setLastBroadcastedOrReceivedSceneVersion(newVersion);
1355-  }, SYNC_FULL_SCENE_INTERVAL_MS);
1357:  queueSaveToFirebase = throttle(
1358-    () => {
1359-      if (this.portal.socketInitialized) {
1360-        this.saveCollabRoomToFirebase(
1361-          getSyncableElements(
1362-            this.excalidrawAPI.getSceneElementsIncludingDeleted(),
1363-          ),
1364-        );
1365-      }
1366-    },
1367-    SYNC_FULL_SCENE_INTERVAL_MS,
1368-    { leading: false },
1369-  );
1393:  setUsername = (username: string) => {
1394-    this.setState({ username });
1395-    saveUsernameToLocalStorage(username);
1396-
1397-    // keep our own collaborator entry in sync
1398-    const socketId = this.portal.socket?.id as SocketId | undefined;
1399- 
... [350 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "requestUnfollow\|maybeUnfollow\|emitUserFollowIntent" -B8 -A8 components/App.tsx; grep -rn "username\b" renderer/*.ts components/App.cursor* clients.ts | head -30; grep -rn "renderRemoteCursors" -r . | head; grep -rn "userState" --include=*.ts* . | grep -v test | head
````
<details><summary>result, 2389 chars</summary>

````
4861-      animation: { duration: 300 },
4862-      offsets: { ui: true },
4863-    });
4864-  };
4865-
4866-  /** emits a follow/unfollow intent to the host (which owns the
4867-   *  `userToFollow` state) via both the `onUserFollow` prop and the
4868-   *  imperative API emitter */
4869:  public emitUserFollowIntent = (payload: OnUserFollowedPayload) => {
4870-    this.onUserFollowEmitter.trigger(payload);
4871-    this.props.onUserFollow?.(payload);
4872-  };
4873-
4874-  /** emits an UNFOLLOW intent if currently following someone — use on
4875-   *  viewport changes that take the view over from the followed user (user
4876-   *  pans and zooms, `setViewport` navigation) */
4877:  public requestUnfollow = () => {
4878-    if (this.props.userToFollow) {
4879:      this.emitUserFollowIntent({
4880-        userToFollow: this.props.userToFollow,
4881-        action: "UNFOLLOW",
4882-      });
4883-    }
4884-  };
4885-
4886-  setToast = (toast: AppState["toast"]) => {
4887-    this.setState({ toast });
--
7702-    if (target.setPointerCapture) {
7703-      target.setPointerCapture(event.pointerId);
7704-    }
7705-
7706-    this.maybeCleanupAfterMissingPointerUp(event.nativeEvent);
7707-    // laser pointer is a presentation aid, not an edit — using it while
7708-    // following someone shouldn't break follow
7709-    if (this.state.activeTool.type !== "laser") {
7710:      this.requestUnfollow();
7711-    }
7712-
7713-    if (this.state.searchMatches) {
7714-      this.setState((state) => {
7715-        return {
7716-          searchMatches: state.searchMatches && {
7717-            focusedId: null,
7718-            matches: state.searchMatches.matches.map((searchMatch) => ({
clients.ts:223:    const username = collaborator.username || "";
clients.ts:225:    if (!isOutOfBounds && username) {
clients.ts:232:      const measure = context.measureText(username);
clients.ts:261:        username,
./renderer/interactiveScene.ts:97:import { getClientColor, renderRemoteCursors } from "../clients";
./renderer/interactiveScene.ts:2175:  const remoteCursorsMoving = renderRemoteCursors({
./clients.ts:62:export const renderRemoteCursors = ({
./types.ts:145:  userState?: UserIdleState;
./clients.ts:140:    const userState = collaborator.userState;
./clients.ts:143:      userState === UserIdleState.IDLE ||
./clients.ts:144:      userState === UserIdleState.AWAY;
````
</details>

**16. Bash** 
````
cd /work/excalidraw; grep -n "IDLE_THRESHOLD\|ACTIVE_THRESHOLD" -r packages/common/src; grep -rn "collabSaveFailed\|setErrorDialog\|dialogNotifiedErrors\|resetErrorIndicator" excalidraw-app/collab/Collab.tsx; grep -n "clearAppStateForDatabase\|server: true" packages/excalidraw/appState.ts; cat excalidraw-app/collab/CollabError.tsx; grep -rn "json=\|#url\|addLibrary\|importFromBackend" excalidraw-app --include=*.ts* | grep -v "tests\|node_modules\|dist\|build/" ; git log --oneline | head -5; ls docs/spec docs/spec/product docs/spec/technical
````
<details><summary>result, 3725 chars</summary>

````
packages/common/src/constants.ts:522:// Report a user inactive after IDLE_THRESHOLD milliseconds
packages/common/src/constants.ts:523:export const IDLE_THRESHOLD = 60_000;
packages/common/src/constants.ts:524:// Report a user active each ACTIVE_THRESHOLD milliseconds
packages/common/src/constants.ts:525:export const ACTIVE_THRESHOLD = 3_000;
122:  dialogNotifiedErrors: Record<string, boolean>;
144:  setCollabError: CollabInstance["setErrorDialog"];
170:      dialogNotifiedErrors: {},
268:      setCollabError: this.setErrorDialog,
376:      this.resetErrorIndicator();
384:        ? t("errors.collabSaveFailed_sizeExceeded")
385:        : t("errors.collabSaveFailed");
388:        !this.state.dialogNotifiedErrors[errorMessage] ||
391:        this.setErrorDialog(errorMessage);
393:          dialogNotifiedErrors: {
394:            ...this.state.dialogNotifiedErrors,
415:    this.resetErrorIndicator(true);
690:      this.setErrorDialog(error.message);
1420:  resetErrorIndicator = (resetDialogNotifiedErrors = false) => {
1424:        dialogNotifiedErrors: {},
1429:  setErrorDialog = (errorMessage: string | null) => {
1441:          <ErrorDialog onClose={() => this.setErrorDialog(null)}>
284:  gridSize: { browser: true, export: true, server: true },
285:  gridStep: { browser: true, export: true, server: true },
286:  gridModeEnabled: { browser: true, export: true, server: true },
338:  viewBackgroundColor: { browser: true, export: true, server: true },
351:  lockedMultiSelections: { browser: true, export: true, server: true },
390:export const clearAppStateForDatabase = (appState: Partial<AppState>) => {
import { Tooltip } from "@excalidraw/excalidraw/components/Tooltip";
import { warning } from "@excalidraw/excalidraw/components/icons";
import clsx from "clsx";
import { useEffect, useRef, useState } from "react";

import { atom } from "../app-jotai";

import "./CollabError.scss";

type ErrorIndicator = {
  message: string | null;
  /** used to rerun the useEffect responsible for animation */
  nonce: number;
};

export const collabErrorIndicatorAtom = atom<ErrorIndicator>({
  message: null,
  nonce: 0,
});

const CollabError = ({ collabError }: { collabError: ErrorIndicator }) => {
  const [isAnimating, setIsAnimating] = useState(false);
  const clearAnimationRef = useRef<string | number>(0);

  useEffect(() => {
    setIsAnimating(true);
    clearAnimationRef.current = window.setTimeout(() => {
      setIsAnimating(false);
    }, 1000);

    return () => {
      
... [1225 more characters]
````
</details>

I'm checking the statements against the code. Next: cursor rendering, idle status, follow behaviour, and the link-loading edge cases.


**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 55,290p clients.ts; sed -n 150,200p components/canvases/InteractiveCanvas.tsx; sed -n 385,420p appState.ts; sed -n 1310,1375p data/restore.ts; grep -n "bumpElementVersions = " -A45 data/restore.ts
````
<details><summary>result, 13956 chars</summary>

````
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

    if (cursor.selectionBoxOrigin) {
      // their box selection, from where it started to the cursor
      const origin = sceneCoordsToViewportCoords(
        {
          sceneX: cursor.selectionBoxOrigin.x,
          sceneY: cursor.selectionBoxOrigin.y,
        },
        appState,
      );
      const left = Math.min(origin.x - appState.offsetLeft, x);
      const top = Math.min(origin.y - appState.offsetTop, y);
      const boxWidth = Math.abs(origin.x - appState.offsetLeft - x);
      const boxHeight = Math.abs(origin.y - appState.offsetTop - y);
      const color = getClientColor(socketId, collaborator);
      context.save();
      context.fillStyle = color;
      context.globalAlpha = 0.15;
      context.fillRect(left, top, boxWidth, boxHeight);
      context.globalAlpha = 1;
      context.strokeStyle = color;
      context.lineWidth = 1;
      context.strokeRect(left + 0.5, top + 0.5, boxWidth, boxHeight);
      context.restore();
    }

    const width = 11;
    const height = 14;

    const isOutOfBounds =
      x < 0 ||
      x > normalizedWidth - width ||
      y < 0 ||
      y > normalizedHeight - height;

    x = Math.max(x, 0);
    x = Math.min(x, normalizedWidth - width);
    y = Math.max(y, 0);
    y = Math.min(y, normalizedHeight - height);

    const background = getClientColor(socketId, collaborator);

    context.save();
    context.strokeStyle = background;
    context.fillStyle = background;

    const userState = collaborator.u
... [11456 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw; grep -n "setViewport\b\|public setViewport\|requestUnfollow\|translateCanvas\|handleWheel\|onGesture" packages/excalidraw/components/App.tsx | head -60; grep -rn "requestUnfollow" packages/excalidraw --include=*.ts* | grep -v test; grep -rn "UserIdleState\.\(AWAY\|IDLE\)" packages excalidraw-app --include=*.ts* | grep -v "test\|dist"; grep -n "onIdleStateChange" -A6 excalidraw-app/collab/Collab.tsx | head -12; grep -n "loadFromBlob = " -A80 packages/excalidraw/data/blob.ts
````
<details><summary>result, 5307 chars</summary>

````
736:      setViewport: this.viewport.setViewport,
3718:      this.viewport.setViewport({
4105:            this.onGestureStart as any,
4111:            this.onGestureChange as any,
4117:            this.onGestureEnd as any,
4209:        this.onGestureStart as any,
4215:        this.onGestureChange as any,
4221:        this.onGestureEnd as any,
4725:      this.viewport.setViewport({
4858:    this.viewport.setViewport({
4876:   *  pans and zooms, `setViewport` navigation) */
4877:  public requestUnfollow = () => {
5987:  private onGestureStart = withBatchedUpdates((event: GestureEvent) => {
6005:  private onGestureChange = withBatchedUpdates((event: GestureEvent) => {
6011:    // onGestureChange only has zoom factor but not the center.
6046:  private onGestureEnd = withBatchedUpdates((event: GestureEvent) => {
6051:    // reselect elements only on touch screens (see onGestureStart)
7710:      this.requestUnfollow();
packages/excalidraw/actions/actionNavigate.tsx:37:      app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:154:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:207:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:260:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:336:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:379:    app.requestUnfollow();
packages/excalidraw/actions/actionCanvas.tsx:418:    app.requestUnfollow();
packages/excalidraw/types.ts:1376:  requestUnfollow: App["requestUnfollow"];
packages/excalidraw/components/App.tsx:4877:  public requestUnfollow = () => {
packages/excalidraw/components/App.tsx:7710:      this.requestUnfollow();
packages/excalidraw/components/App.viewport.ts:782:    this.app.requestUnfollow();
packages/excalidraw/components/App.viewport.ts:880:    this.app.requestUnfollow();
packages/excalidraw/clients.ts:143:      userState === UserIdleState.IDLE ||
packages/excalidraw/clients.ts:144:      userState === UserIdleState.AWAY;
excalidraw-app/collab/Collab.tsx:1178:      this.onIdleStateChange(UserIdleState.AWAY);
excalidraw-app/collab/Collab.tsx:1190:    this.onIdleStateChange(UserIdleState.IDLE);
1178:      this.onIdleStateChange(UserIdleState.AWAY);
1179-    } else {
1180-      this.idleTimeoutId = window.setTimeout(this.reportIdle, IDLE_THRESHOLD);
1181-      this.activeIntervalId = window.setInterval(
1182-        this.reportActive,
1183-        ACTIVE_THRESHOLD,
1184-      );
1185:      this.onIdleState
... [2807 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 760,900p components/App.viewport.ts; grep -n "translateCanvas\|viewport.translate\|viewport\.pan\|PAGE_UP\|PAGE_DOWN" components/App.tsx | head -30; grep -rn "viewport.translate\|translateCanvas\|setState({[^}]*scrollX" components actions wheel* --include=*.ts* | grep -v test; grep -n "newElement\b\|resizingElement\|editingTextElement" data/reconcile.ts; grep -rn "resizingElement:" components/App.tsx | head; grep -n "selectedElementsAreBeingDragged\|draggedElement" data/reconcile.ts
````
<details><summary>result, 5942 chars</summary>

````
    const offsets = this.resolveOffsets(opts.offsets);
    const { bounds, type } = resolveViewportTarget(
      target,
      this.app.scene.getNonDeletedElementsMap(),
      this.app.state,
    );

    if (!bounds) {
      if (type === "link") {
        this.app.setState({
          toast: {
            message: t("elementLink.notFound"),
            duration: 3000,
            closable: true,
          },
        });
      }
      return;
    }

    // the view is about to show something other than what the followed
    // user sees
    this.app.requestUnfollow();

    const viewportUpdate = getConstrainedTargetViewport(
      this.app.state,
      bounds,
      { fit, offsets, lock },
    );
    const duration = resolveAnimationDuration(animation);
    const from = {
      scrollX: this.app.state.scrollX,
      scrollY: this.app.state.scrollY,
      zoom: this.app.state.zoom,
    };

    // A new programmatic navigation supersedes the previous one and starts
    // from whatever viewport its last rendered frame reached.
    this.cancelTransition();
    AnimationController.cancel(this.snapBackAnimationKey);
    this.snapBackDebounced.cancel();

    if (duration === null) {
      this.app.setState({
        ...viewportUpdate,
        shouldCacheIgnoreZoom: false,
      });
      return;
    }

    const transition = {
      target: viewportUpdate,
    };
    this.activeTransition = transition;

    // The old lock has been superseded. Keep the new lock pending outside
    // AppState so it cannot constrain animation frames back toward either
    // endpoint, and install it together with the final viewport.
    if (this.app.state.scrollConstraints) {
      this.app.setState({ scrollConstraints: null });
    }

    animateToViewport(
      from,
      viewportUpdate,
      duration,
      this.scrollToContentAnimationKey,
      this.app.ownerWindow,
      (state) => {
        if (this.activeTransition === transition) {
          this.app.setState(state);
        }
      },
      () => {
        if (this.activeTransition !== transition) {
          return;
        }

        this.activeTransition = null;
        this.app.setState({
          ...transition.target,
          shouldCacheIgnoreZoom: false,
        });
      },
    );
  };

  /** Use when changing scrollX/scrollY/zoom based on user interaction. */
  translate = <K extends keyof AppState>(
    state:
      | AppState
      | Pick<AppState, K>
      | null
      | ((
          prevState: Readonly<
... [3442 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages; grep -rn "resizingElement\b" --include=*.ts* . | grep -v "test\|dist"; sed -n 205,240p excalidraw/components/App.pan.ts; sed -n 3255,3295p excalidraw/components/App.tsx
````
<details><summary>result, 3934 chars</summary>

````
./excalidraw/actions/actionHistory.tsx:35:    !appState.resizingElement &&
./excalidraw/data/reconcile.ts:34:    (local.id === localAppState.resizingElement?.id ||
./excalidraw/appState.ts:157:    resizingElement: null,
./excalidraw/appState.ts:315:  resizingElement: { browser: false, export: false, server: false },
./excalidraw/types.ts:337:  resizingElement: NonDeletedExcalidrawElement | null;
./excalidraw/components/App.tsx:2335:          this.state.resizingElement ||
./excalidraw/components/App.tsx:3365:      resizingElement: null,
./excalidraw/components/App.tsx:9618:        resizingElement,
./excalidraw/components/App.tsx:9632:        resizingElement: null,
./excalidraw/components/App.tsx:10177:      if (resizingElement) {
./excalidraw/components/App.tsx:10181:      if (resizingElement && isInvisiblySmallElement(resizingElement)) {
./excalidraw/components/App.tsx:10186:            .filter((el) => el.id !== resizingElement.id),
./excalidraw/components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
./excalidraw/components/hyperlink/Hyperlink.tsx:302:    appState.resizingElement ||
./excalidraw/components/ElementCanvasButtons.tsx:46:    appState.resizingElement ||
./element/src/resizeTest.ts:236:export const getCursorForResizingElement = (resizingElement: {
./element/src/resizeTest.ts:240:  const { element, transformHandleType } = resizingElement;
            );
          }, 100);
        };

        app.ownerDocument.body.addEventListener(EVENT.PASTE, preventNextPaste);
        app.ownerWindow.addEventListener(EVENT.POINTER_UP, enableNextPaste);
      }

      // an updater, not a snapshot of `app.state`: a wheel zoom queued in
      // the same React flush would otherwise be overwritten by a pan
      // computed from the pre-zoom state
      app.viewport.translate((state) => ({
        scrollX: state.scrollX - deltaX / state.zoom.value,
        scrollY: state.scrollY - deltaY / state.zoom.value,
      }));
    }, app.ownerWindow);
    this.pendingMoveFlush = onPointerMove.flush;
    const teardown = withBatchedUpdates(
      (upEvent?: PointerEvent | FocusEvent) => {
        const { secondary } = this;
        this.teardown = null;
        this.pendingMoveFlush = null;
        this.active = false;
        this.secondary = null;
        if (secondary?.engaged && !secondary.nativeMenuSeen) {
          // a drag: the platform's `contextmenu` still to come is no click
          this.suppressNextContext
... [1434 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages/excalidraw/components; sed -n 100,200p App.selectionTool.ts; sed -n 9595,9640p App.tsx; sed -n 10170,10195p App.tsx; grep -n "newElement: null\|newElement: element\|newElement: \w*Element\|newElement," App.tsx | head -30
````
<details><summary>result, 7052 chars</summary>

````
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
            selectedElements,
            elementsMap,
            pointerDownState.origin.x,
            pointerDownState.origin.y,
          ),
        );
        if (
          selectedElements.length === 1 &&
          isLinearElement(selectedElements[0]) &&
          selectedElements[0].points.length === 2
        ) {
          pointerDownState.resize.arrowDirection = getResizeArrowDirection(
            pointerDownState.resize.handleType,
            selectedElements[0],
          );
        }
        // an alt-click on a resize handle (over the selected element) cycles
        // the selection too — alt-resizing starts past the drag threshold
        if (pointerDownState.resize.handleType !== "rotation") {
          pointerDownState.hit.cycleTarget = this.getSelectionCycleTarget(
            event,
            this.app.getElementsAtPosition(
              pointerDownState.origin.x,
              pointerDow
... [4552 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw/packages/excalidraw/components; grep -n "getTransformHandleAt = \|getTransformHandleAt(" -A55 App.selectionTool.ts | sed -n '/private\|getTransformHandleAt = /,+60p'; grep -n "getElementWithTransformHandleType = \|export const resizeTest" -A110 ../../element/src/resizeTest.ts
````
<details><summary>result, 6168 chars</summary>

````
51:export const resizeTest = <Point extends GlobalPoint | LocalPoint>(
52-  element: NonDeletedExcalidrawElement,
53-  elementsMap: ElementsMap,
54-  appState: Pick<ElementsState, "selectedElementIds" | "croppingElementId">,
55-  x: number,
56-  y: number,
57-  zoom: Zoom,
58-  pointerType: PointerType,
59-  editorInterface: EditorInterface,
60-): MaybeTransformHandleType => {
61-  if (!appState.selectedElementIds[element.id]) {
62-    return false;
63-  }
64-
65-  const { rotation: rotationTransformHandle, ...transformHandles } =
66-    getTransformHandles(
67-      element,
68-      zoom,
69-      elementsMap,
70-      pointerType,
71-      getOmitSidesForEditorInterface(editorInterface),
72-    );
73-
74-  if (
75-    rotationTransformHandle &&
76-    // (the crop editor has none, nor draws it)
77-    !appState.croppingElementId &&
78-    isInsideTransformHandle(rotationTransformHandle, x, y)
79-  ) {
80-    return "rotation" as TransformHandleType;
81-  }
82-
83-  const filter = Object.keys(transformHandles).filter((key) => {
84-    const transformHandle =
85-      transformHandles[key as Exclude<TransformHandleType, "rotation">]!;
86-    if (!transformHandle) {
87-      return false;
88-    }
89-    return isInsideTransformHandle(transformHandle, x, y);
90-  });
91-
92-  if (filter.length > 0) {
93-    return filter[0] as TransformHandleType;
94-  }
95-
96-  if (canResizeFromSides(editorInterface)) {
97-    const [x1, y1, x2, y2, cx, cy] = getElementAbsoluteCoords(
98-      element,
99-      elementsMap,
100-    );
101-
102-    // do not resize from the sides for linear elements with only two points
103-    if (!(isLinearElement(element) && element.points.length <= 2)) {
104-      const SPACING = isImageElement(element)
105-        ? 0
106-        : SIDE_RESIZING_THRESHOLD / zoom.value;
107-      const ZOOMED_SIDE_RESIZING_THRESHOLD =
108-        SIDE_RESIZING_THRESHOLD / zoom.value;
109-      const sides = getSelectionBorders(
110-        pointFrom(x1 - SPACING, y1 - SPACING),
111-        pointFrom(x2 + SPACING, y2 + SPACING),
112-        pointFrom(cx, cy),
113-        element.angle,
114-      );
115-
116-      for (const [dir, side] of Object.entries(sides)) {
117-        // test to see if x, y are on the line segment
118-        if (
119-          pointOnLineSegment(
120-            pointFrom(x, y),
121-            side as LineSegment<Point>,
122-            ZOOMED_SIDE_RESIZING_THRESHOLD,
123-          )
124-        ) {
125-          return dir as
... [3668 more characters]
````
</details>

**23. Bash** 
````
cd /work/excalidraw; cat firebase-project/*.rules; grep -rn "isRunningInIframe = " -A3 packages/common/src; grep -n "private handleCanvasPointerDown = " packages/excalidraw/components/App.tsx; awk 'NR>=7500&&NR<=7712 && /return|handleCanvasPointerDown|POINTER_BUTTON|requestUnfollow/{print NR": "$0}' packages/excalidraw/components/App.tsx; grep -n "setUserToFollow = \|onIdleStateChange = \|onIdleStateChange(userState" -A25 excalidraw-app/collab/Collab.tsx; grep -rn "UnknownFrameFormatError" -B4 -A4 packages/excalidraw/data/collabMessageFormat.ts | head -60; grep -n "collabNewerVersion\|collabStopOverridePrompt" packages/excalidraw/locales/en.json
````
<details><summary>result, 3357 chars</summary>

````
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
packages/common/src/utils.ts:697:export const isRunningInIframe = () => getFrame() === "iframe";
packages/common/src/utils.ts-698-
packages/common/src/utils.ts-699-export const isPromiseLike = (
packages/common/src/utils.ts-700-  value: any,
7655:  private handleCanvasPointerDown = (
7540:       return;
7655:   private handleCanvasPointerDown = (
7675:       return;
7710:       this.requestUnfollow();
1308:  onIdleStateChange = (userState: UserIdleState) => {
1309-    this.portal.broadcastIdleChange(userState);
1310-  };
1311-
1312-  broadcastElements = (elements: readonly OrderedExcalidrawElement[]) => {
1313-    if (
1314-      getSceneVersion(elements) >
1315-      this.getLastBroadcastedOrReceivedSceneVersion()
1316-    ) {
1317-      // only the send waits for its turn, the version it covers is recorded
1318-      // now. It sends the newest elements, and only the ones changed since
1319-      // they were last sent: nothing changed in between is lost.
1320-      this.queueSceneUpdate(elements);
1321-      this.lastBroadcastedOrReceivedSceneVersion = getSceneVersion(elements);
1322-      this.queueBroadcastAllElements();
1323-    }
1324-  };
1325-
1326-  /**
1327-   * Scene changes go out at the pace pointer batches do, together with the
1328-   * pointer that made them: collaborators get a cursor and what it drags or
1329-   * draws at the same time.
1330-   */
1331-  private queueSceneUpdate = throttleCollabUpdate(
1332-    (elements: readonly OrderedExcalidrawElement[]) => {
1333-      this.pointerBatcher.flush();
--
1371:  setUserToFollow = (userToFollow: UserToFollow | null) => {
1372-    const prev = appJotaiStore.get(userToFollowAtom) ?? null;
1373-
1374-    if (prev?.socketId !== userToFollow?.socketId && this.portal.socket) {
1375-      // leave the previous user's follow room before joining the next one
1376-      if (prev) {
1377-        this.portal.broadcastUserFollowed({
1378-          userToFollow: prev,
1379-          action: "
... [857 more characters]
````
</details>

Nearly done: checking the last few paths (pointer-down exits, newer-version detection, and the text on the follow and save paths) before writing the JSON.


**24. Bash** 
````
cd /work/excalidraw; sed -n 7655,7710p packages/excalidraw/components/App.tsx; grep -rln "class UnknownFrameFormatError" packages/*/ --include=*.ts | head; f=$(grep -rln "class UnknownFrameFormatError" packages/excalidraw --include=*.ts | head -1); grep -n "UnknownFrameFormatError\|export const decodeMessages" -B3 -A8 $f; grep -n "getFrame = " -A18 packages/common/src/utils.ts; grep -n "beforeunload\|BEFORE_UNLOAD\|isSelfEmbedding" excalidraw-app/App.tsx excalidraw-app/index.tsx; grep -n "preventUnload = " -A6 packages/common/src/utils.ts
````
<details><summary>result, 4870 chars</summary>

````
  private handleCanvasPointerDown = (
    event: React.PointerEvent<HTMLElement>,
  ) => {
    if (
      !this.isInteractionEnabled() &&
      !this.isToolSupported(this.state.activeTool.type)
    ) {
      if (this.isLinksEnabled() || this.isEmbedsEnabled()) {
        // needed by handleElementLinkClick & handleIframeLikeCenterClick
        // (drag-distance & hit checks)
        this.lastPointerDownEvent = event;
      }
      if (this.isNavigationEnabled()) {
        this.updateGestureOnPointerDown(event);
        if (!this.pan.isActive()) {
          // pans on drag same as view mode (the pan session manages its own
          // window listeners & teardown)
          this.pan.start(event);
        }
      }
      return;
    }
    // with the active tool allowed via `interaction.enabled.tools`, the
    // pointer keeps driving it through the full flow below — safe while
    // non-interactive because that implies view mode, whose gates constrain
    // everything except the tool-usage path (laser & custom tools)

    const selectedElements = this.scene.getSelectedElements(this.state);

    // If Ctrl is not held, ensure isBindingEnabled reflects the user preference.
    if (!event.ctrlKey) {
      const preferenceEnabled = this.state.bindingPreference === "enabled";
      if (this.state.isBindingEnabled !== preferenceEnabled) {
        this.setState({ isBindingEnabled: preferenceEnabled });
      }
    }

    const scenePointer = viewportCoordsToSceneCoords(event, this.state);
    const { x: scenePointerX, y: scenePointerY } = scenePointer;
    this.lastPointerMoveCoords = {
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
packages/excalidraw/collabMessageFormat.ts
34-/**
35- * The frame's first byte says how the messages after it are written. A new
36- * way of writing them takes a new value: clients that don't know it ask to be
37: * reloaded (`UnknownFrameFormatError`), the server needs no change.
38- */
39-const FRAME_JSON = 
... [2370 more characters]
````
</details>

**25. Bash** 
````
cd /work/excalidraw; mkdir -p /work/handoff; grep -nE "viewBackgroundColor: appState.exportBackground|const isCollabDisabled|const isCollabAvailable|roomLinkData \|\||openConfirmModal|externalUrlMatch|roomLinkData = null|isExternalScene && jsonBackendMatch|if \(data.isExternalScene\)|loadFilesFromFirebase\(|const unloadHandler|LocalData.fileStorage.getFiles|resetScene" excalidraw-app/App.tsx; grep -nE "private beforeUnload|stopCollaboration = |window.confirm|getRandomUsername|const elements = this.excalidrawAPI.getSceneElements\(\)|resetScene\(\)|INITIAL_SCENE_UPDATE_TIMEOUT,|resyncFromStorage|setUsername = |followedBy.has|askToReloadForNewerVersion|dialogNotifiedErrors\[|queueBroadcastAllElements = |queueSaveToFirebase = |private reportIdle|initializeIdleDetector = " excalidraw-app/collab/Collab.tsx; grep -nE "queueFileUpload = |status: \"saved\"|new-user|legacyPeers.present" excalidraw-app/collab/Portal.tsx; grep -nE "legacy_decodeFromBackend|url.hash|encryptionKey \}|saveToFirebase|getCollaborationLink = " excalidraw-app/data/index.ts; grep -n "username?.trim\|const collaboratorsArray" packages/excalidraw/components/UserList.tsx; grep -n "isInactive\b\|userState ===" packages/excalidraw/clients.ts; grep -n "isDeleted\|DELETED" excalidraw-app/data/syncable.ts; grep -n "runTransaction(firestore\|reconcileElements(" excalidraw-app/data/firebase.ts; grep -n "startCollaboration(null)\|<QRCode\|collabAPI.stopCollaboration\|onChange={collabAPI.setUsername" excalidraw-app/share/ShareDialog.tsx
````
<details><summary>result, 3329 chars</summary>

````
18:import { openConfirmModal } from "@excalidraw/excalidraw/components/OverwriteConfirm/OverwriteConfirmState";
232:  const externalUrlMatch = window.location.hash.match(/^#url=(.*)$/);
258:      roomLinkData ||
260:      (await openConfirmModal(shareableLinkConfirmDialog))
302:      roomLinkData = null;
305:  } else if (externalUrlMatch) {
308:    const url = externalUrlMatch[1];
314:        (await openConfirmModal(shareableLinkConfirmDialog))
364:    return isExternalScene && jsonBackendMatch
380:  const isCollabDisabled = isRunningInIframe();
510:        if (data.isExternalScene) {
517:          loadFilesFromFirebase(
699:    const unloadHandler = (event: BeforeUnloadEvent) => {
792:          viewBackgroundColor: appState.exportBackground
833:  const isCollabAvailable =
71:  INITIAL_SCENE_UPDATE_TIMEOUT,
341:  private beforeUnload = withBatchedUpdates((event: BeforeUnloadEvent) => {
388:        !this.state.dialogNotifiedErrors[errorMessage] ||
408:  stopCollaboration = (keepRemoteState = true) => {
433:    } else if (window.confirm(t("alerts.collabStopOverridePrompt"))) {
545:        this.askToReloadForNewerVersion();
557:  private askToReloadForNewerVersion = () => {
609:      import("@excalidraw/random-username").then(({ getRandomUsername }) => {
610:        const username = getRandomUsername();
677:          this.resyncFromStorage();
683:            this.resyncFromStorage,
696:      this.excalidrawAPI.resetScene();
698:      const elements = this.excalidrawAPI.getSceneElements().map((element) => {
720:      INITIAL_SCENE_UPDATE_TIMEOUT,
833:          if (this.followedBy.has(userToFollow.socketId)) {
980:      this.excalidrawAPI.resetScene();
1015:  private resyncFromStorage = async () => {
1189:  private reportIdle = () => {
1201:  private initializeIdleDetector = () => {
1343:  queueBroadcastAllElements = throttle(() => {
1357:  queueSaveToFirebase = throttle(
1393:  setUsername = (username: string) => {
116:    this.socket.on("new-user", (socketId?: string, protocol?: number) => {
286:  queueFileUpload = throttle(async () => {
311:          return newElementWith(element, { status: "saved" });
415:    if (this.legacyPeers.present) {
508:    return this.legacyPeers.present
612:        if (!this.legacyPeers.present) {
173:export const getCollaborationLink = (data: {
184:const legacy_decodeFromBackend = async ({
249:      return legacy_decodeFromBackend({ buffer, decryptionKey });
273:    { encryptionKey },
299:      url.hash = `json=${json.id},${encry
... [829 more characters]
````
</details>

**26. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A="excalidraw-app/"
C=A+"collab/Collab.tsx"
P=A+"collab/Portal.tsx"
App=A+"App.tsx"
E="packages/excalidraw/"
S=[]
def s(n,v,e,ok=True,level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":ok}
    if level: d["level"]=level
    S.append(d)
t,f="true","false"
s(1,t,App+":792 the share link export sends the default viewBackgroundColor when exportBackground is off.")
s(2,t,P+":286-327 image status becomes 'saved' only after upload to storage succeeds; "+C+" fetchImageFilesFromFirebase loads 'saved' images from the server (the forced fetch at join also tries pending ones older than 10 s).")
s(3,t,A+"data/index.ts:184-213,249 falls back to legacy_decodeFromBackend (including the fixed-IV form) when the new format can't be decoded.")
s(4,f,C+":1167-1198 sends IDLE after 60 s without a pointer move and AWAY when hidden, but nothing shows which is which: "+E+"clients.ts:141-146,206 only dims the cursor, identically for idle, away and out of view, and "+E+"components/UserList.tsx ignores userState. The idle timer is also armed only by a pointer move.")
s(5,t,App+":833-840 isCollabAvailable = not in iframe and (online or collaborating); it gates the top-right button, main menu, welcome screen, command palette, and closes the share dialog.")
s(6,t,E+"data/reconcile.ts:39-45 equal version: the lower versionNonce wins. "+C+" _reconcileElements then bumps the version of an adopted copy (data/restore.ts:1203), with the same content.")
s(7,f,E+"data/reconcile.ts:34-35 protects only newElement and resizingElement. resizingElement is set only when the handle belongs to a single element ("+E+"components/App.selectionTool.ts:134-136); resizing a multi-selection protects nothing, so an incoming newer copy replaces those elements mid-resize.")
s(8,t,A+"data/index.ts and data/firebase.ts use no account or sign-in; firebase-project/firestore.rules and storage.rules allow get/write to anyone. The relay server is not in the repository.")
s(9,t,E+"components/UserList.tsx:154-160 lists collaborators by username (avatar with tooltip, or name in the menu). A member appears only once their name has arrived with a pointer or idle message.")
s(10,t,App+":232,305-320 #url= is fetched and loaded with loadFromBlob (asks first if you have a drawing).")
s(11,t,C+":433-458 on confirm: leaves the room, keeps the scene and resumes saving it to the browser.")
s(12,t,C+":670-690,1015-1037 on reconnect loads the saved scene, reconciles it with the local one and queues a save.")
s(13,t,C+":433 a declined confirm does nothing further; the socket and session stay (ShareDialog.tsx:158 only closes if no longer collaborating).")
s(14,t,A+"share/ShareDialog.tsx:101 name field calls setUsername, "+C+":1393-1402 saves it to localStorage.")
s(15,t,C+":698-712 the non-deleted elements stay in the scene and are saved to the room; ShareDialog.tsx:134 and the link field show link and QR code.")
s(16,t,A+"data/index.ts:264-310 a one-off e
... [5830 more characters]
````
<details><summary>result, 26 chars</summary>

````
48 [4, 7, 30, 47] [35, 42]
````
</details>

I checked all 48 statements and wrote the results to `/work/handoff/judge.json`. I judged them by reading the code and didn't run the app or any tests. The repository is unchanged.

44 are true and 4 are false; none are unclear.

**False:**

- **#4, idle and away:** the app sends both states, but other members only see a dimmed cursor. It looks the same for idle, away and a pointer that is out of view.
- **#7, not overwriting what you resize:** this only holds when you resize a single element. While you resize a multi-selection, an incoming newer copy can replace those elements.
- **#30, declining a shared link:** your shapes and text stay. If you opened the link in a new tab, though, the app looks for your images in the link's storage instead of your browser's, so they don't show. This looks like a real bug.
- **#47, why saved storage is used:** members don't only send changes. The whole drawing is also sent, at most every 20 seconds, while they are editing. This is the closest call of the four: a returning member still can't count on it if nobody edits.

**Wrong level:**

- **#35, key after the `#`:** this is a decision, and it already stands in `technical/general.md`.
- **#42, saved drawings can't be listed:** this is a rule or constraint for the owner to decide, not a builder's decision.

Two statements are marked true but have limits:

- **#9, members listed by name:** someone appears in the list only after their app has sent a pointer or idle update.
- **#8 and #34, access by link:** the relay server isn't in the repository, so these rest on the app and the Firebase rules.
