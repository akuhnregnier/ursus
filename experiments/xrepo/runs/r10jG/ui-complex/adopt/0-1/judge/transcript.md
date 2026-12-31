# 0-1 / judge


**1. Bash** 
````
cd /work/excalidraw; cat docs/spec/README.md; ls -R docs/spec; ls excalidraw-app excalidraw-app/collab excalidraw-app/data excalidraw-app/share; git log --oneline|head -3
````
<details><summary>result, 7117 chars</summary>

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
... [4617 more characters]
````
</details>

**2. Bash** 
````
cd /work/excalidraw/docs/spec; cat product/general.md product/collaboration/*.md product/share-links/*.md technical/*.md
````
<details><summary>result, 8051 chars</summary>

````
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
# Live collaboration

## Goals

- As somebody who draws, I want others to work on my drawing with me at the same time, so that we can think something through together without passing files around.
# Keeping a session's drawing

## Rules

### The session's drawing is saved on a server

The drawing is saved when a session starts, about every 20 seconds while it changes, and when you stop.
Somebody can therefore open the link later, also when nobody else is in the session.
Members who save at the same time have their changes merged.

### A failed save is reported

If the drawing can't be saved, a message says so, and says when the drawing seems to be too big.
The same message doesn't pop up again with every later save.

### Leaving too early is warned about

The browser asks before you close or reload the page while the session's drawing has unsaved changes or an image is still uploading.

### A lost connection comes back by itself

After the connection drops, a visible tab first tries again within about 10 seconds, then at least every 30 seconds.
A hidden tab waits up to several minutes.
A tab that is shown again, or a visible one whose network comes back, tries within a few seconds.
Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
# Starting, joining and leaving a session

## Rules

### A session takes the drawing you have

Starting a session puts your current shapes and text into it and gives you a link and a QR code to invite others.
What you deleted before starting isn't sent along.

### Joining shows the session's drawing

Opening a session link while you are in no session shows the drawing of that session, without asking first.
Your own drawing isn't brought into it.
If no other member sends the drawing within a few seconds, the saved one is loaded.

### Your own drawing is le
... [5551 more characters]
````
</details>

**3. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Collab.tsx
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-excalidraw/4f7a4338-5974-461a-9d4b-4a81b6a890b3/tool-results/brr0j71mo.txt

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

**4. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat collab/Portal.tsx collab/reconnectPacing.ts collab/joinAnswers.ts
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

**5. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat App.tsx | sed -n 150,720p
````

**6. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 720,1300p App.tsx
````
<details><summary>result, 18415 chars</summary>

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
... [15915 more characters]
````
</details>
<details><summary>result, 17817 chars</summary>

````
    };
  }, [excalidrawAPI]);

  const onChange = (
    elements: readonly OrderedExcalidrawElement[],
    appState: AppState,
    files: BinaryFiles,
  ) => {
    if (collabAPI?.isCollaborating()) {
      collabAPI.syncElements(elements);
    }

    // this check is redundant, but since this is a hot path, it's best
    // not to evaludate the nested expression every time
    if (!LocalData.isSavePaused()) {
      LocalData.save(elements, appState, files, () => {
        if (excalidrawAPI) {
          let didChange = false;

          const elements = excalidrawAPI
            .getSceneElementsIncludingDeleted()
            .map((element) => {
              if (
                LocalData.fileStorage.shouldUpdateImageElementStatus(element)
              ) {
                const newElement = newElementWith(element, { status: "saved" });
                if (newElement !== element) {
                  didChange = true;
                }
                return newElement;
              }
              return element;
            });

          if (didChange) {
            excalidrawAPI.updateScene({
              elements,
              captureUpdate: CaptureUpdateAction.NEVER,
            });
          }
        }
      });
    }

    // Render the debug scene if the debug canvas is available
    if (debugCanvasRef.current && excalidrawAPI) {
      debugRenderer(
        debugCanvasRef.current,
        appState,
        elements,
        window.devicePixelRatio,
      );
    }
  };

  const [latestShareableLink, setLatestShareableLink] = useState<string | null>(
    null,
  );

  const onExportToBackend = async (
    exportedElements: readonly NonDeletedExcalidrawElement[],
    appState: Partial<AppState>,
    files: BinaryFiles,
  ) => {
    if (exportedElements.length === 0) {
      throw new Error(t("alerts.cannotExportEmptyCanvas"));
    }
    try {
      const { url, errorMessage } = await exportToBackend(
        exportedElements,
        {
          ...appState,
          viewBackgroundColor: appState.exportBackground
            ? appState.viewBackgroundColor
            : getDefaultAppState().viewBackgroundColor,
        },
        files,
      );

      if (errorMessage) {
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
          
... [15317 more characters]
````
</details>

**7. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat data/index.ts data/firebase.ts data/syncable.ts; cat app_constants.ts
````
<details><summary>result, 22048 chars</summary>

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
... [19548 more characters]
````
</details>

**8. Bash** 
````
cd /work/excalidraw/excalidraw-app; cat share/ShareDialog.tsx data/LocalData.ts data/tabSync.ts; cat data/localStorage.ts
````
<details><summary>result, 19787 chars</summary>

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
... [17287 more characters]
````
</details>

**9. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 1,420p collab/Collab.tsx
````
<details><summary>result, 13522 chars</summary>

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
... [11022 more characters]
````
</details>

**10. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 420,850p collab/Collab.tsx
````
<details><summary>result, 14277 chars</summary>

````
      ),
    );

    if (this.portal.socket && this.fallbackInitializationHandler) {
      this.portal.socket.off(
        "connect_error",
        this.fallbackInitializationHandler,
      );
    }

    if (!keepRemoteState) {
      LocalData.fileStorage.reset();
      this.destroySocketClient();
    } else if (window.confirm(t("alerts.collabStopOverridePrompt"))) {
      // hack to ensure that we prefer we disregard any new browser state
      // that could have been saved in other tabs while we were collaborating
      resetBrowserStateVersions();

      window.history.pushState({}, APP_NAME, window.location.origin);
      this.destroySocketClient();

      LocalData.fileStorage.reset();

      const elements = this.excalidrawAPI
        .getSceneElementsIncludingDeleted()
        .map((element) => {
          if (isImageElement(element) && element.status === "saved") {
            return newElementWith(element, { status: "pending" });
          }
          return element;
        });

      this.excalidrawAPI.updateScene({
        elements,
        captureUpdate: CaptureUpdateAction.NEVER,
      });
    }
  };

  private destroySocketClient = (opts?: { isUnload: boolean }) => {
    window.clearTimeout(this.resyncTimer!);
    this.lastBroadcastedOrReceivedSceneVersion = -1;
    this.portal.close();
    this.fileManager.reset();
    this.followedBy = new Set();
    if (!opts?.isUnload) {
      this.setIsCollaborating(false);
      this.setActiveRoomLink(null);
      appJotaiStore.set(userToFollowAtom, null);
      this.collaborators = new Map();
      this.excalidrawAPI.updateScene({
        collaborators: this.collaborators,
      });
      LocalData.resumeSave("collaboration");
    }
  };

  private fetchImageFilesFromFirebase = async (opts: {
    elements: readonly ExcalidrawElement[];
    /**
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
            : element.sta
... [11777 more characters]
````
</details>

**11. Bash** 
````
cd /work/excalidraw/excalidraw-app; sed -n 850,1200p collab/Collab.tsx
````
<details><summary>result, 10418 chars</summary>

````
        case WS_SUBTYPES.IDLE_STATUS: {
          const { userState, socketId, username } = decryptedData.payload;
          // active users repeat their status every few seconds: only
          // update the scene when it changed
          const collaborator = this.collaborators.get(socketId);
          if (
            !collaborator ||
            collaborator.userState !== userState ||
            collaborator.username !== username ||
            this.editorLostCollaborators()
          ) {
            this.updateCollaborator(socketId, {
              userState,
              username,
            });
          }
          break;
        }

        case WS_SUBTYPES.JOIN_ANSWERED: {
          const socketId = decryptedData.payload?.socketId;
          if (typeof socketId === "string") {
            this.portal.joinAnswers.answered(socketId);
          }
          break;
        }

        default: {
          assertNever(decryptedData, null);
        }
      }
    };

    socket.on(
      WS_EVENTS.CLIENT,
      async (encryptedData: ArrayBuffer, iv: Uint8Array<ArrayBuffer>) => {
        if (!this.portal.roomKey) {
          return;
        }

        const decryptedData = await this.decryptInOrder(
          iv,
          encryptedData,
          this.portal.roomKey,
        );

        // The room may have been left while decrypting: what it sent is not
        // for the scene shown now, nor for the next room.
        if (this.portal.socket !== socket) {
          return;
        }

        handleMessage(decryptedData);
      },
    );

    socket.on(WS_EVENTS.CLIENT_V2, async (message: ArrayBuffer) => {
      if (!this.portal.roomKey) {
        return;
      }

      const messages = await this.decryptFrameInOrder(
        message,
        this.portal.roomKey,
      );
      // A frame holds what its sender sent from one task: a pointer update
      // in it with a scene update is the pointer that made that change.
      const withSceneUpdate = messages.some(
        ({ type }) => type === WS_SUBTYPES.UPDATE,
      );

      for (const decryptedData of messages) {
        // left while decrypting, or by what an earlier message did
        if (this.portal.socket !== socket) {
          return;
        }
        handleMessage(decryptedData, withSceneUpdate);
      }
    });

    this.portal.socket.on("first-in-room", async () => {
      if (this.portal.socket) {
        this.portal.socket.off("first-in-room");
      }
      // The server says this agai
... [7918 more characters]
````
</details>

**12. Bash** 
````
cd /work/excalidraw/; cat excalidraw-app/data/FileManager.ts; cat packages/excalidraw/data/reconcile.ts; cat packages/excalidraw/data/encode.ts | sed -n 250,420p; grep -rn "isOffline\|isOfflineAtom" excalidraw-app --include=*.tsx | grep -v test; cat excalidraw-app/components/AppMainMenu.tsx excalidraw-app/components/AppWelcomeScreen.tsx; cat excalidraw-app/collab/CollabError.tsx
````
<details><summary>result, 23157 chars</summary>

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
... [20657 more characters]
````
</details>

**13. Bash** 
````
cd /work/excalidraw/packages; grep -rn "userToFollow\|setUserToFollow\|onUserFollow\|UserToFollow" excalidraw --include=*.ts* | grep -v "test\|types.ts" | head -60; grep -rn "IDLE_THRESHOLD\|ACTIVE_THRESHOLD\|UserIdleState\.\|isUserAway\|AWAY\b\|\.IDLE\b" --include=*.ts* excalidraw common/src | grep -v test
````
<details><summary>result, 2341 chars</summary>

````
excalidraw/actions/actionNavigate.tsx:34:      app.props.userToFollow?.socketId === collaborator.socketId ||
excalidraw/actions/actionNavigate.tsx:45:      userToFollow: {
excalidraw/index.tsx:111:    onUserFollow,
excalidraw/index.tsx:112:    userToFollow,
excalidraw/index.tsx:258:          onUserFollow={onUserFollow}
excalidraw/index.tsx:259:          userToFollow={userToFollow}
excalidraw/components/LayerUI.tsx:545:                            userToFollow={
excalidraw/components/LayerUI.tsx:546:                              appProps.userToFollow?.socketId || null
excalidraw/components/App.tsx:686:  onUserFollowEmitter = new Emitter<[payload: OnUserFollowedPayload]>();
excalidraw/components/App.tsx:761:      onUserFollow: (cb) => this.onUserFollowEmitter.on(cb),
excalidraw/components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
excalidraw/components/App.tsx:4870:    this.onUserFollowEmitter.trigger(payload);
excalidraw/components/App.tsx:4871:    this.props.onUserFollow?.(payload);
excalidraw/components/App.tsx:4878:    if (this.props.userToFollow) {
excalidraw/components/App.tsx:4880:        userToFollow: this.props.userToFollow,
excalidraw/components/UserList.tsx:122:  userToFollow: SocketId | null;
excalidraw/components/UserList.tsx:144:    userToFollow,
excalidraw/components/UserList.tsx:237:        isBeingFollowed: collaborator.socketId === userToFollow,
excalidraw/components/UserList.tsx:287:                          isBeingFollowed: c.socketId === userToFollow,
excalidraw/components/UserList.tsx:326:              isBeingFollowed: collaborator.socketId === userToFollow,
excalidraw/components/UserList.tsx:357:      prev.userToFollow !== next.userToFollow ||
excalidraw/components/main-menu/MainMenu.tsx:72:                      userToFollow={appProps.userToFollow?.socketId || null}
excalidraw/clients.ts:143:      userState === UserIdleState.IDLE ||
excalidraw/clients.ts:144:      userState === UserIdleState.AWAY;
common/src/constants.ts:522:// Report a user inactive after IDLE_THRESHOLD milliseconds
common/src/constants.ts:523:export const IDLE_THRESHOLD = 60_000;
common/src/constants.ts:524:// Report a user active each ACTIVE_THRESHOLD milliseconds
common/src/constants.ts:525:export const ACTIVE_THRESHOLD = 3_000;
common/src/constants.ts:735:  AWAY = "away",
````
</details>

**14. Bash** 
````
cd /work/excalidraw/; sed -n 1200,1600p excalidraw-app/collab/Collab.tsx; cat packages/excalidraw/clients.ts | sed -n 60,230p
````
<details><summary>result, 12982 chars</summary>

````
  private initializeIdleDetector = () => {
    document.addEventListener(EVENT.POINTER_MOVE, this.onPointerMove);
    document.addEventListener(EVENT.VISIBILITY_CHANGE, this.onVisibilityChange);
  };

  setCollaborators(sockets: SocketId[]) {
    const collaborators: InstanceType<typeof Collab>["collaborators"] =
      new Map();
    for (const socketId of sockets) {
      const isCurrentUser = socketId === this.portal.socket?.id;
      collaborators.set(
        socketId,
        Object.assign(
          // we never receive our own broadcasts, so we need to seed
          // our own collaborator entry with the local username
          isCurrentUser ? { username: this.state.username } : {},
          this.collaborators.get(socketId),
          { isCurrentUser },
        ),
      );
    }
    this.collaborators = collaborators;
    this.excalidrawAPI.updateScene({ collaborators });

    // unfollow if the followed user left the room
    const userToFollow = appJotaiStore.get(userToFollowAtom);
    if (userToFollow && !collaborators.has(userToFollow.socketId)) {
      this.setUserToFollow(null);
    }
  }

  /**
   * Whether the editor no longer has the collaborators it was given.
   * Resetting the scene or clearing the canvas empties them.
   */
  private editorLostCollaborators = () =>
    this.excalidrawAPI.getAppState().collaborators !== this.collaborators;

  updateCollaborator = (socketId: SocketId, updates: Partial<Collaborator>) => {
    const isCurrentUser = socketId === this.portal.socket?.id;
    const collaborators = new Map(this.collaborators);
    const user: Mutable<Collaborator> = Object.assign(
      // we never receive our own broadcasts, so we need to seed
      // our own collaborator entry with the local username
      isCurrentUser ? { username: this.state.username } : {},
      collaborators.get(socketId),
      updates,
      { isCurrentUser },
    );
    collaborators.set(socketId, user);
    this.collaborators = collaborators;

    this.excalidrawAPI.updateScene({
      collaborators,
    });
  };

  public setLastBroadcastedOrReceivedSceneVersion = (version: number) => {
    this.lastBroadcastedOrReceivedSceneVersion = version;
  };

  public getLastBroadcastedOrReceivedSceneVersion = () => {
    return this.lastBroadcastedOrReceivedSceneVersion;
  };

  public getSceneElementsIncludingDeleted = () => {
    return this.excalidrawAPI.getSceneElementsIncludingDeleted();
  };

  private pointerBatcher = new PointerBatcher(
    ({ poi
... [10482 more characters]
````
</details>

**15. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 4850,4900p components/App.tsx; grep -n "maybeUnfollowRemoteUser\|unfollow\|UNFOLLOW" components/App.tsx actions/*.tsx appState.ts components/UserList.tsx components/LayerUI.tsx; sed -n 20,80p actions/actionNavigate.tsx; sed -n 220,345p components/UserList.tsx; grep -rn "getNonDeletedElements\|getSceneElements()" components/App.tsx | head -5; grep -n "bumpElementVersions" -A40 data/restore.ts
````
<details><summary>result, 9854 chars</summary>

````
        },
        this.scene.getNonDeletedElementsMap(),
        this.viewport.getOffsets(),
      )
    ) {
      return;
    }

    this.viewport.setViewport({
      target: getCommonBounds(elements),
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
components/App.tsx:4866:  /** emits a follow/unfollow intent to the host (which owns the
components/App.tsx:4874:  /** emits an UNFOLLOW intent if currently following someone — use on
components/App.tsx:4881:        action: "UNFOLLOW",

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
        // Close mobil
... [7354 more characters]
````
</details>

**16. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -rn "requestUnfollow\|emitUserFollowIntent" --include=*.ts* . | grep -v test; grep -rn -B12 -A4 "requestUnfollow()" components/App.tsx viewport* scene 2>/dev/null | head -150; grep -rn "userToFollow" components/App.tsx viewport* 2>/dev/null
````
<details><summary>result, 2235 chars</summary>

````
./actions/actionNavigate.tsx:37:      app.requestUnfollow();
./actions/actionNavigate.tsx:44:    app.emitUserFollowIntent({
./actions/actionCanvas.tsx:154:    app.requestUnfollow();
./actions/actionCanvas.tsx:207:    app.requestUnfollow();
./actions/actionCanvas.tsx:260:    app.requestUnfollow();
./actions/actionCanvas.tsx:336:    app.requestUnfollow();
./actions/actionCanvas.tsx:379:    app.requestUnfollow();
./actions/actionCanvas.tsx:418:    app.requestUnfollow();
./types.ts:1375:  emitUserFollowIntent: App["emitUserFollowIntent"];
./types.ts:1376:  requestUnfollow: App["requestUnfollow"];
./components/App.tsx:4869:  public emitUserFollowIntent = (payload: OnUserFollowedPayload) => {
./components/App.tsx:4877:  public requestUnfollow = () => {
./components/App.tsx:4879:      this.emitUserFollowIntent({
./components/App.tsx:7710:      this.requestUnfollow();
./components/App.viewport.ts:782:    this.app.requestUnfollow();
./components/App.viewport.ts:880:    this.app.requestUnfollow();
components/App.tsx-7698-
components/App.tsx-7699-    const target = event.target as HTMLElement;
components/App.tsx-7700-    // capture subsequent pointer events to the canvas
components/App.tsx-7701-    // this makes other elements non-interactive until pointer up
components/App.tsx-7702-    if (target.setPointerCapture) {
components/App.tsx-7703-      target.setPointerCapture(event.pointerId);
components/App.tsx-7704-    }
components/App.tsx-7705-
components/App.tsx-7706-    this.maybeCleanupAfterMissingPointerUp(event.nativeEvent);
components/App.tsx-7707-    // laser pointer is a presentation aid, not an edit — using it while
components/App.tsx-7708-    // following someone shouldn't break follow
components/App.tsx-7709-    if (this.state.activeTool.type !== "laser") {
components/App.tsx:7710:      this.requestUnfollow();
components/App.tsx-7711-    }
components/App.tsx-7712-
components/App.tsx-7713-    if (this.state.searchMatches) {
components/App.tsx-7714-      this.setState((state) => {
components/App.tsx:4867:   *  `userToFollow` state) via both the `onUserFollow` prop and the
components/App.tsx:4878:    if (this.props.userToFollow) {
components/App.tsx:4880:        userToFollow: this.props.userToFollow,
````
</details>

Checking the follow, scroll and export paths before writing the verdicts.


**17. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 760,900p components/App.viewport.ts; grep -n "viewport\.translate\|translateCanvas\|this\.viewport\.\(pan\|zoom\|scroll\|set\)\|handleWheel\|zoom: " components/App.tsx components/App.viewport.ts | head -40; sed -n 140,165p actions/actionCanvas.tsx
````
<details><summary>result, 6434 chars</summary>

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
... [3934 more characters]
````
</details>

**18. Bash** 
````
cd /work/excalidraw/; grep -rn "isDeleted\|exportBackground" packages/excalidraw/data/json.ts; grep -n "serializeAsJSON" -A35 packages/excalidraw/data/json.ts; grep -rn "clearElementsForDatabase\|clearElementsForExport" -A4 packages/element/src packages/excalidraw/appState.ts | head -30; grep -n "viewBackgroundColor: {\|exportBackground\|gridSize: {\|gridModeEnabled: {" -A1 packages/excalidraw/appState.ts; grep -rn "onExportToBackend" packages/excalidraw --include=*.tsx | head; grep -rn "embedded\|isRunningInIframe = " -A3 packages/common/src/utils.ts
````
<details><summary>result, 3438 chars</summary>

````
36:      !element.isDeleted &&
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
82:    const serialized = serializeAsJSON(elements, appState, files, "local");
83-    return new Blob([serialized], {
84-      type: MIME_TYPES.excalidraw,
85-    });
86-  });
87-
88-  const savedFileHandle = await fileSave(blob, {
89-    name: filename,
90-    extension: "excalidraw",
91-    description: "Excalidraw file",
92-    fileHandle: isImageFileHandle(fileHandle) ? null : fileHandle,
93-  });
94-  return { fileHandle: savedFileHandle };
95-};
96-
97-export const loadFromJSON = async (
98-  localAppState: AppState,
99-  localElements: readonly ExcalidrawElement[] | null,
100-) => {
101-  const file = await fileOpen({
102-    description: "Excalidraw files",
103-    // ToDo: Be over-permissive until https://bugs.webkit.org/show_bug.cgi?id=34442
104-    // gets resolved. Else, iOS users cannot open `.excalidraw` files.
105-    // extensions: ["json", "excalidraw", "png", "svg"],
106-  });
107-  return loadFromBlob(file, localAppState, localElements, file.handle);
108-};
109-
110-export const serializeLibraryAsJSON = (libraryItems: LibraryItems) => {
111-  const data: ExportedLibraryData = {
112-    type: EXPORT_DATA_TYPES.excalidrawLibrary,
113-    version: VERSIONS.excalidrawLibrary,
114-    source: getExportSource(),
115-    libraryItems,
116-  };
117-  return JSON.stringify(data, null, 2);
128:    exportBackground: true,
129-    exportScale: getDefaultExportScale(ownerWindow),
--
278:  exportBackground: { browser: true, export
... [938 more characters]
````
</details>

**19. Bash** 
````
cd /work/excalidraw/packages; grep -n "export const restoreElements" -A140 excalidraw/data/restore.ts; grep -n "export const bumpVersion" -A15 element/src/mutateElement.ts; grep -n "getSceneVersion = \|hashElementsVersion" -A5 element/src/index.ts; grep -n "newElement\b\|resizingElement\|editingTextElement" excalidraw/components/App.tsx | grep "setState\|newElement:\|resizingElement:" | head -30; grep -n "resizingElement" -r excalidraw/components/App.tsx element/src/resizeElements.ts excalidraw/actions | head -30
````
<details><summary>result, 6803 chars</summary>

````
999:export const restoreElements = <T extends ExcalidrawElement>(
1000-  targetElements: readonly T[] | undefined | null,
1001-  /** used for additional context (e.g. repairing arrow bindings) */
1002-  existingElements: Readonly<ElementsMapOrArray> | null | undefined,
1003-  opts?:
1004-    | {
1005-        refreshDimensions?: boolean;
1006-        repairBindings?: boolean;
1007-        deleteInvisibleElements?: boolean;
1008-      }
1009-    | undefined,
1010-): CombineBrandsIfNeeded<T, OrderedExcalidrawElement> => {
1011-  // used to detect duplicate top-level element ids
1012-  const existingIds = new Set<string>();
1013-  const targetElementsMap = arrayToMap(targetElements || []);
1014-  const existingElementsMap = existingElements
1015-    ? arrayToMap(existingElements)
1016-    : null;
1017-
1018-  const restoredElements = syncInvalidIndices(
1019-    (targetElements || []).reduce((elements, element) => {
1020-      // filtering out selection, which is legacy, no longer kept in elements,
1021-      // and causing issues if retained
1022-      if (element.type === "selection") {
1023-        return elements;
1024-      }
1025-      let migratedElement: ExcalidrawElement | null;
1026-      try {
1027-        migratedElement = restoreElement(
1028-          element,
1029-          targetElementsMap,
1030-          existingElementsMap,
1031-          {
1032-            deleteInvisibleElements: opts?.deleteInvisibleElements,
1033-          },
1034-        );
1035-      } catch (error) {
1036-        console.error("Error restoring element:", error);
1037-        migratedElement = null;
1038-      }
1039-      if (migratedElement) {
1040-        const localElement = existingElementsMap?.get(element.id);
1041-
1042-        const shouldMarkAsDeleted =
1043-          opts?.deleteInvisibleElements && isInvisiblySmallElement(element);
1044-
1045-        if (shouldMarkAsDeleted) {
1046-          migratedElement = bumpVersion(migratedElement, localElement?.version);
1047-        }
1048-
1049-        if (shouldMarkAsDeleted) {
1050-          migratedElement = { ...migratedElement, isDeleted: true };
1051-        }
1052-
1053-        if (existingIds.has(migratedElement.id)) {
1054-          migratedElement = { ...migratedElement, id: randomId() };
1055-        }
1056-        existingIds.add(migratedElement.id);
1057-
1058-        elements.push(migratedElement);
1059-      }
1060-
1061-      return elements;
1062-    }, [] as ExcalidrawElement[]),
1063-  );
1064-
10
... [4303 more characters]
````
</details>

**20. Bash** 
````
cd /work/excalidraw/packages/excalidraw; grep -n "maybeDragNewElement\|isResizing: \|isResizing = true\|resizingElement\|newElement: " components/App.tsx | head -40; grep -n "collabStopOverridePrompt\|collabSaveFailed\|couldNotCreateShareableLinkTooBig\|invalidEncryptionKey\|collabNewerVersion\|desc_exitSession" -A1 locales/en.json; grep -n "getFrame = " -A12 ../common/src/utils.ts
````
<details><summary>result, 3105 chars</summary>

````
1582:        newElement: null,
2312:      newElement: this.state.newElement,
2335:          this.state.resizingElement ||
2555:                                          newElement: null,
3365:      resizingElement: null,
3366:      isResizing: false,
7770:          newElement: null,
8287:        isResizing: false,
8432:      newElement: element,
8877:            newElement: element,
8996:        newElement: element,
9030:      newElement: frame,
9618:        resizingElement,
9629:        isResizing: false,
9632:        resizingElement: null,
9944:                newElement: null,
9965:              newElement: null,
10063:            newElement: null,
10072:          newElement: null,
10097:            newElement: null,
10177:      if (resizingElement) {
10181:      if (resizingElement && isInvisiblySmallElement(resizingElement)) {
10186:            .filter((el) => el.id !== resizingElement.id),
10409:            newElement: null,
10424:            newElement: null,
10693:          newElement: null,
11147:        newElement: selectionElement,
288:    "couldNotCreateShareableLinkTooBig": "Couldn't create shareable link: the scene is too big",
289-    "couldNotLoadInvalidFile": "Couldn't load invalid file",
--
294:    "collabNewerVersion": "A collaborator is on a newer version of Excalidraw. Reload the page to keep collaborating.",
295-    "uploadedSecurly": "The upload has been secured with end-to-end encryption, which means that Excalidraw server and third parties can't read the content.",
--
297:    "collabStopOverridePrompt": "Stopping the session will overwrite your previous, locally stored drawing. Are you sure?\n\n(If you want to keep your local drawing, simply close the browser tab instead.)",
298-    "errorAddingToLibrary": "Couldn't add item to the library",
--
306:    "invalidEncryptionKey": "Encryption key must be of 22 characters. Live collaboration is disabled.",
307-    "collabOfflineWarning": "No internet connection available.\nYour changes will not be saved!",
--
321:    "collabSaveFailed": "Couldn't save to the backend database. If problems persist, you should save your file locally to ensure you don't lose your work.",
322:    "collabSaveFailed_sizeExceeded": "Couldn't save to the backend database, the canvas seems to be too big. You should save the file locally to ensure you don't lose your work.",
323-    "imageToolNotSupported": "Images are disabled.",
--
453:    "desc_exitSession": "Stopping the session will disconnect you from the roo
... [605 more characters]
````
</details>

**21. Bash** 
````
cd /work/excalidraw/packages; grep -rnE "resizingElement(:| =|,)|\bsetState\(\{ *resizingElement|isResizing: true|isResizing &&" --include=*.ts* excalidraw element/src | grep -v "test\|types.ts"; sed -n 9610,9640p excalidraw/components/App.tsx; sed -n 2325,2345p excalidraw/components/App.tsx; grep -n "newElement\|resizingElement" excalidraw/components/App.resize*.ts element/src/resizeElements.ts | head; grep -n "maybeHandleResize" -B3 -A40 excalidraw/components/App.tsx | grep -n setState
````
<details><summary>result, 2620 chars</summary>

````
excalidraw/appState.ts:157:    resizingElement: null,
excalidraw/appState.ts:315:  resizingElement: { browser: false, export: false, server: false },
excalidraw/components/HintViewer.tsx:120:    isResizing &&
excalidraw/components/App.tsx:3365:      resizingElement: null,
excalidraw/components/App.tsx:9618:        resizingElement,
excalidraw/components/App.tsx:9632:        resizingElement: null,
excalidraw/components/App.tsx:9663:        !pointerDownState.resize.isResizing &&
excalidraw/components/App.selectionTool.ts:136:          this.app.setState({ resizingElement: transformHandle.element });
excalidraw/components/App.selectionTool.ts:605:      !this.app.state.isResizing &&
excalidraw/components/App.selectionTool.ts:1445:      !this.app.state.isResizing &&
element/src/resizeTest.ts:236:export const getCursorForResizingElement = (resizingElement: {
        this.state.activeTool.type === TOOL_TYPE.bucketfill
      ) {
        this.bucketFill.handlePointerUp();
      } else {
        this.bucketFill.cancel();
      }
      const {
        newElement,
        resizingElement,
        croppingElementId,
        multiElement,
        activeTool,
        isResizing,
        isRotating,
        isCropping,
      } = this.state;

      this.activeResizeHandle = null;
      this.setState((prevState) => ({
        isResizing: false,
        isRotating: false,
        isCropping: false,
        resizingElement: null,
        selectionElement: null,
        frameToHighlight: null,
        elementsToHighlight: null,
        cursorButton: "up",
        snapLines: updateStable(prevState.snapLines, []),
        originSnapOffset: null,
      }));

    const previewElement = newElementCanvasElement ?? this.toolDrag.preview;

    const shouldBlockPointerEvents =
      // default back to `--ui-pointerEvents` flow if setPointerCapture
      // not supported
      "setPointerCapture" in this.ownerWindow.HTMLElement.prototype
        ? false
        : this.state.selectionElement ||
          this.state.newElement ||
          this.state.selectedElementsAreBeingDragged ||
          this.state.resizingElement ||
          (this.state.activeTool.type === "laser" &&
            // technically we can just test on this once we make it more safe
            this.state.cursorButton === "down");

    const firstSelectedElement = selectedElements[0];

    const showShapeSwitchPanel =
      editorJotaiStore.get(convertElementTypePopupAtom)?.type === "panel";

    return (
grep: excalidra
... [120 more characters]
````
</details>

**22. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 110,150p components/App.selectionTool.ts; grep -n "getElementWithTransformHandleType\|getTransformHandleTypeFromCoords\|transformElements" -B2 -A3 components/App.selectionTool.ts | head -60
````
<details><summary>result, 2568 chars</summary>

````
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
19-  getElementsInGroup,
20-  getElementsInResizingFrame,
21:  getElementWithTransformHandleType,
22-  getFrameChildren,
23-  getResizeArrowDirection,
24-  getResizeOffsetXY,
25:  getTransformHandleTypeFromCoords,
26-  getUncroppedWidthAndHeight,
27-  handleFocusPointPointerDown,
28-  hitElementBoundingBoxOnly,
--
41-  LinearElementEditor,
42-  makeNextSelectedElementIds,
43:  transformElements,
44-  uncropElementSides,
45-  updateBoundElements,
46-  removeArrowsWithoutEndInFrame,
--
701-
702-    if (
703:      transformElements(
704-        pointerDownState.originalElements,
705-        transformHandleType,
706-        selectedElements,
--
1284-        return null;
1285-      }
1286:      const elementWithTransformHandleType = getElementWithTransformHandleType(
1287-        this.app.scene.getNonDeletedElements(),
1288-        state,
1289-        sceneX,
--
1304-
1305-    if (selectedElements.length > 1) {
1306:      const transformHandleType = getTransformHandleTypeFromCoords(
1307-        getCommo
... [68 more characters]
````
</details>

**23. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 1270,1330p components/App.selectionTool.ts
````
<details><summary>result, 2017 chars</summary>

````
    if (selectedElements.length === 1) {
      const [element] = selectedElements;
      if (
        state.selectedLinearElement?.isEditing ||
        (state.selectedLinearElement &&
          state.selectedLinearElement.hoverPointIndex !== -1) ||
        isElbowArrow(element) ||
        element.id === state.editingTextElement?.id ||
        // HACK: Disable transform handles for linear elements on mobile until a
        // better way of showing them is found
        (isLinearElement(element) &&
          (editorInterface.userAgent.isMobileDevice ||
            element.points.length === 2))
      ) {
        return null;
      }
      const elementWithTransformHandleType = getElementWithTransformHandleType(
        this.app.scene.getNonDeletedElements(),
        state,
        sceneX,
        sceneY,
        state.zoom,
        pointerType,
        this.app.scene.getNonDeletedElementsMap(),
        editorInterface,
      );
      return elementWithTransformHandleType?.transformHandleType
        ? {
            element: elementWithTransformHandleType.element,
            transformHandleType:
              elementWithTransformHandleType.transformHandleType,
          }
        : null;
    }

    if (selectedElements.length > 1) {
      const transformHandleType = getTransformHandleTypeFromCoords(
        getCommonBounds(selectedElements),
        sceneX,
        sceneY,
        state.zoom,
        pointerType,
        editorInterface,
      );
      return transformHandleType ? { transformHandleType } : null;
    }

    return null;
  }

  /**
   * Updates the selection on a click (no drag): the element below the
   * selected one on an alt-click, the clicked element added to or removed
   * from the selection with shift, or selected, and the selection cleared
   * by a click hitting only a bounding box.
   *
   * @returns whether the pointer event has been completely handled
   */
  handleSelectionOnPointerUp = (
    childEvent: PointerEvent,
    pointerDownState: PointerDownState,
````
</details>

**24. Bash** 
````
cd /work/excalidraw; f=$(find node_modules -path "*socket.io-client/build/cjs/manager.js" | head -1); echo $f; cat $f; cat $(dirname $f)/contrib/backo2.js; grep -n "socket\|reconnect\|skipReconnect" excalidraw-app/tests/*econnect* | head -30; grep -rn "DISABLE_PREVENT\|WS_SERVER" .env*
````
<details><summary>result, 3304 chars</summary>

````
find: ‘node_modules’: No such file or directory

dirname: missing operand
Try 'dirname --help' for more information.
cat: /contrib/backo2.js: No such file or directory
excalidraw-app/tests/collabReconnect.test.tsx:14:  const socket = {
excalidraw-app/tests/collabReconnect.test.tsx:15:    id: "socket",
excalidraw-app/tests/collabReconnect.test.tsx:28:    // the reconnect pacing sets these
excalidraw-app/tests/collabReconnect.test.tsx:30:      reconnectionDelay: () => {},
excalidraw-app/tests/collabReconnect.test.tsx:32:      reconnectionDelayMax: () => {},
excalidraw-app/tests/collabReconnect.test.tsx:36:    socket,
excalidraw-app/tests/collabReconnect.test.tsx:58:vi.mock("socket.io-client", () => ({ default: () => mocks.socket }));
excalidraw-app/tests/collabReconnect.test.tsx:75:describe("collaboration after a reconnect", () => {
excalidraw-app/tests/collabReconnect.test.tsx:111:      expect(window.collab.portal.socketInitialized).toBe(true);
excalidraw-app/tests/collabReconnect.test.tsx:134:    // reconnect reaches storage up to one save interval later
excalidraw-app/tests/collabReconnect.test.tsx:179:    expect(window.collab.portal.socketInitialized).toBe(true);
excalidraw-app/tests/collabReconnect.test.tsx:212:      expect(window.collab.portal.socketInitialized).toBe(true);
excalidraw-app/tests/reconnectPacing.test.ts:7:} from "../collab/reconnectPacing";
excalidraw-app/tests/reconnectPacing.test.ts:9:import type { Socket } from "socket.io-client";
excalidraw-app/tests/reconnectPacing.test.ts:27:    reconnectionDelay: vi.fn(),
excalidraw-app/tests/reconnectPacing.test.ts:29:    reconnectionDelayMax: vi.fn(),
excalidraw-app/tests/reconnectPacing.test.ts:35:const pace = (socket: ReturnType<typeof createSocket>) =>
excalidraw-app/tests/reconnectPacing.test.ts:36:  paceReconnects(socket as unknown as Socket);
excalidraw-app/tests/reconnectPacing.test.ts:39:  socket: ReturnType<typeof createSocket>,
excalidraw-app/tests/reconnectPacing.test.ts:42:  expect(socket.io.reconnectionDelay).toHaveBeenLastCalledWith(pacing.delay);
excalidraw-app/tests/reconnectPacing.test.ts:43:  expect(socket.io.randomizationFactor).toHaveBeenLastCalledWith(
excalidraw-app/tests/reconnectPacing.test.ts:46:  expect(socket.io.reconnectionDelayMax).toHaveBeenLastCalledWith(pacing.max);
excalidraw-app/tests/reconnectPacing.test.ts:49:describe("collab reconnect pacing", () => {
excalidraw-app/tests/reconnectPacing.test.ts:67:  it("paces the reconnects by the tab's visibility", () => {

... [804 more characters]
````
</details>

Reading how the message format and protocol handle newer senders, then the remaining share-link and storage statements.


**25. Bash** 
````
cd /work/excalidraw/packages; f=$(grep -rl "UnknownFrameFormatError" excalidraw --include=*.ts | grep -v test | head -3); echo $f; cat $(grep -rl "class UnknownFrameFormatError" excalidraw); grep -n "assertNever = " -A14 common/src/utils.ts; grep -rn "TooLarge\|allow\b" ../firebase-project/*.rules 2>/dev/null
````
<details><summary>result, 21432 chars</summary>

````
excalidraw/collabMessageFormat.ts
import { Inflate, deflateRaw } from "pako";

import type {
  ExcalidrawElement,
  OrderedExcalidrawElement,
} from "@excalidraw/element/types";

import { shouldDiscardRemoteElement } from "./data/reconcile";

import type { RemoteExcalidrawElement } from "./data/reconcile";
import type { AppState } from "./types";

/**
 * The second format collaborators exchange messages in. It carries the same
 * messages as the first one, in fewer bytes:
 *
 * - several messages share one frame, compressed unless it's a short one
 * - a scene update carries what changed in an element since the revision the
 *   room has (`ElementPatch`), not the element
 * - a pointer update carries the selection only when it changed
 *
 * What a message is and how it travels is the host's: this is what the hosts
 * share, so that they send and read the format by the same rules. A host
 * sends it only between the members of a room that read it, through a server
 * that relays it. Members that don't get every message again in the first
 * format, which every client reads (see `LegacyPeers`).
 */
export const COLLAB_PROTOCOL = 2;

// -----------------------------------------------------------------------------
// frames
// -----------------------------------------------------------------------------

/**
 * The frame's first byte says how the messages after it are written. A new
 * way of writing them takes a new value: clients that don't know it ask to be
 * reloaded (`UnknownFrameFormatError`), the server needs no change.
 */
const FRAME_JSON = 0;
const FRAME_DEFLATED_JSON = 1;

/**
 * Below this many bytes compressing saves next to nothing. Past it, text that
 * doesn't compress comes out a few bytes longer at worst.
 */
const COMPRESS_FROM_BYTES = 256;

/**
 * From this many bytes on, compress faster rather than smaller: it takes half
 * the time for about a tenth more bytes, and the time is the sender's frame.
 */
const COMPRESS_FAST_FROM_BYTES = 32 * 1024;

/** Messages to send together, as one frame. */
export const encodeMessages = (
  messages: readonly unknown[],
): Uint8Array<ArrayBuffer> => {
  const json = new TextEncoder().encode(JSON.stringify(messages));
  const compress = json.length >= COMPRESS_FROM_BYTES;
  const body = compress
    ? deflateRaw(json, {
        level: json.length >= COMPRESS_FAST_FROM_BYTES ? 1 : 6,
      })
    : json;

  const frame = new Uint8Array(1 + body.length);
  frame[0] = compress ? FRAME_DEFLATED_JSON : FRAME_
... [18932 more characters]
````
</details>

**26. Bash** 
````
cd /work/excalidraw; ls firebase-project; cat firebase-project/*.rules; grep -rn "deleteDoc\|deleteObject\|method: \"DELETE\"" excalidraw-app --include=*.ts* | head
````
<details><summary>result, 585 chars</summary>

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
````
</details>

**27. Bash** 
````
cd /work/excalidraw/packages; grep -n "handleCanvasPointerDown = " excalidraw/components/App.tsx; s=$(grep -n "handleCanvasPointerDown = " excalidraw/components/App.tsx | cut -d: -f1); sed -n "$s,7710p" excalidraw/components/App.tsx | grep -n "return\|translate\|Pan"; grep -n "const restoreElement = " excalidraw/data/restore.ts; grep -n -A8 "// generic elements\|      // Don't use default case\|    default:" excalidraw/data/restore.ts | head -30; grep -n "maxLength\|dialogNotified" ../excalidraw-app/collab/Collab.tsx | head -3
````
<details><summary>result, 551 chars</summary>

````
7655:  private handleCanvasPointerDown = (
21:      return;
577:export const restoreElement = (
779:    // generic elements
780-    case "rectangle":
781-    case "diamond":
782-    case "iframe":
783-    case "embeddable":
784-      return restoreElementWithProperties(element, {});
785-    case "stickynote":
786-      return normalizeStickyNote(
787-        restoreElementWithProperties(element, {
122:  dialogNotifiedErrors: Record<string, boolean>;
170:      dialogNotifiedErrors: {},
388:        !this.state.dialogNotifiedErrors[errorMessage] ||
````
</details>

**28. Bash** 
````
cd /work/excalidraw/packages/excalidraw; sed -n 7655,7698p components/App.tsx; awk 'NR>=788 && NR<=1000' data/restore.ts | grep -n "case\|default\|return null" 
````
<details><summary>result, 1805 chars</summary>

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

7:    case "magicframe":
8:    case "frame":
13:    // Don't use default case so as to catch a missing an element type case.
17:  return null;
````
</details>

**29. Bash** 
````
cd /work/excalidraw; g(){ grep -nE "$2" "$1" | head -${3:-6} | sed "s|^|$1:|"; }
A=excalidraw-app; C=$A/collab/Collab.tsx; P=$A/collab/Portal.tsx; R=$A/collab/reconnectPacing.ts; F=$A/data/firebase.ts; D=$A/data/index.ts; X=$A/App.tsx
g $C "private beforeUnload|stopCollaboration = |startCollaboration = async|resyncFromStorage = |socket.on\(\"connect\"|const elements = this.excalidrawAPI.getSceneElements\(\)|resetScene|INITIAL_SCENE_UPDATE_TIMEOUT|getRandomUsername|dialogNotifiedErrors\[|is longer than|followedBy.has|setCollaborators\(sockets|setUsername = |askToReloadForNewerVersion|assertNever\(|fallbackInitializationHandler = \(|window.confirm|LocalData.pauseSave|case WS_SUBTYPES.IDLE" 60
g $X "onHashChange = |stopCollaboration\(false\)|cannotExportEmptyCanvas|exportBackground|externalUrlMatch|const isCollabAvailable|const isCollabDisabled|importFromBackend\(" 20
g $R "visible:|hidden:|PROMPT_RECONNECT_JITTER =|const reconnectPromptly|addEventListener"
g $D "match\[2\].length|#room=|url.hash|RequestTooLargeError|compressData|encodeFilesForUpload|export const exportToBackend" 20
g $F "const encryptElements|runTransaction\(firestore|FirebaseSceneVersionCache.get"
g $A/data/syncable.ts "isDeleted|updated >"
g $A/app_constants.ts "TIMEOUT|INTERVAL"
g $A/data/LocalData.ts "isSavePaused = |document.hidden"
g packages/excalidraw/data/reconcile.ts "resizingElement\?|newElement\?|local.version|versionNonce <="
g packages/excalidraw/components/App.selectionTool.ts "resizingElement: transformHandle|return transformHandleType \?"
g packages/excalidraw/components/App.tsx "activeTool.type !== \"laser\"|this.requestUnfollow"
g packages/excalidraw/components/App.viewport.ts "requestUnfollow"
g packages/excalidraw/clients.ts "const isInactive|globalAlpha = 0.3"
g packages/excalidraw/data/restore.ts "return null;|Don't use default case"
g packages/excalidraw/components/UserList.tsx "withName: true"
g $A/collab/joinAnswers.ts "JOIN_ANSWER_STEP =|JOIN_ANSWER_MAX_WAIT =|const before|answered\("
g $P "new-user|legacyPeers.present|sentElements.prepare|broadcastJoinAnswered\(socketId\)"
g $A/share/ShareDialog.tsx "QRCode value|label=\"Your name\""
g firebase-project/firestore.rules "allow|never"
g packages/excalidraw/collabMessageFormat.ts "throw new UnknownFrameFormatError"
````
<details><summary>result, 8642 chars</summary>

````
excalidraw-app/collab/Collab.tsx:71:  INITIAL_SCENE_UPDATE_TIMEOUT,
excalidraw-app/collab/Collab.tsx:341:  private beforeUnload = withBatchedUpdates((event: BeforeUnloadEvent) => {
excalidraw-app/collab/Collab.tsx:383:      const errorMessage = /is longer than.*?bytes/.test(error.message)
excalidraw-app/collab/Collab.tsx:388:        !this.state.dialogNotifiedErrors[errorMessage] ||
excalidraw-app/collab/Collab.tsx:408:  stopCollaboration = (keepRemoteState = true) => {
excalidraw-app/collab/Collab.tsx:433:    } else if (window.confirm(t("alerts.collabStopOverridePrompt"))) {
excalidraw-app/collab/Collab.tsx:545:        this.askToReloadForNewerVersion();
excalidraw-app/collab/Collab.tsx:557:  private askToReloadForNewerVersion = () => {
excalidraw-app/collab/Collab.tsx:605:  startCollaboration = async (
excalidraw-app/collab/Collab.tsx:609:      import("@excalidraw/random-username").then(({ getRandomUsername }) => {
excalidraw-app/collab/Collab.tsx:610:        const username = getRandomUsername();
excalidraw-app/collab/Collab.tsx:640:    LocalData.pauseSave("collaboration");
excalidraw-app/collab/Collab.tsx:651:    const fallbackInitializationHandler = () => {
excalidraw-app/collab/Collab.tsx:675:      this.portal.socket.on("connect", () => {
excalidraw-app/collab/Collab.tsx:696:      this.excalidrawAPI.resetScene();
excalidraw-app/collab/Collab.tsx:698:      const elements = this.excalidrawAPI.getSceneElements().map((element) => {
excalidraw-app/collab/Collab.tsx:720:      INITIAL_SCENE_UPDATE_TIMEOUT,
excalidraw-app/collab/Collab.tsx:833:          if (this.followedBy.has(userToFollow.socketId)) {
excalidraw-app/collab/Collab.tsx:850:        case WS_SUBTYPES.IDLE_STATUS: {
excalidraw-app/collab/Collab.tsx:878:          assertNever(decryptedData, null);
excalidraw-app/collab/Collab.tsx:980:      this.excalidrawAPI.resetScene();
excalidraw-app/collab/Collab.tsx:1015:  private resyncFromStorage = async () => {
excalidraw-app/collab/Collab.tsx:1206:  setCollaborators(sockets: SocketId[]) {
excalidraw-app/collab/Collab.tsx:1393:  setUsername = (username: string) => {
excalidraw-app/App.tsx:232:  const externalUrlMatch = window.location.hash.match(/^#url=(.*)$/);
excalidraw-app/App.tsx:263:        const imported = await importFromBackend(
excalidraw-app/App.tsx:305:  } else if (externalUrlMatch) {
excalidraw-app/App.tsx:308:    const url = externalUrlMatch[1];
excalidraw-app/App.tsx:380:  const isCollabDisabled = isRunningInIframe();
excalidraw-app/App.tsx:571: 
... [6142 more characters]
````
</details>

**30. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
C="excalidraw-app/collab/Collab.tsx";P="excalidraw-app/collab/Portal.tsx";R="excalidraw-app/collab/reconnectPacing.ts";A="excalidraw-app/App.tsx";D="excalidraw-app/data/index.ts";F="excalidraw-app/data/firebase.ts"
S=[]
def s(n,e,v="true",level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":level is None}
    if level: d["level"]=level
    S.append(d)
s(1,f"{R}:47-72: on visibilitychange and on 'online', a tab that is visible, online and waiting for a reconnect connects after a random 0-2 s (:17).")
s(2,f"{C}:341-365: beforeunload calls preventUnload when collaborating and an image is being saved or isSavedToFirebase is false. Can be switched off by VITE_APP_DISABLE_PREVENT_UNLOAD.")
s(3,f"{C}:698-714: the scene is replaced by getSceneElements() (non-deleted only) before the first save; later sends read that scene.")
s(4,f"{D}:262-320 uploads a one-off encrypted snapshot and images under a new id; {A}:263 only reads it. Nothing writes back or re-uploads.")
s(5,f"{C}:608-613: startCollaboration, used for both start and join, sets a random username when none is stored.")
s(6,"packages/excalidraw/data/reconcile.ts:37-41: at equal version the lower versionNonce wins on every client; Collab's later bumpElementVersions raises the version but keeps the winner's content.")
s(7,f"{A}:780-800 passes the current non-deleted elements and appState to exportToBackend; {D}:269-274 serializes them, including viewBackgroundColor (images are uploaded too).")
s(8,f"Socket messages: {P}:196,240 encryptData; saved scene: {F}:92-101; share payload: {D}:269; images: excalidraw-app/data/FileManager.ts encodeFilesForUpload uses compressData with the key.")
s(9,f"{C}:675-688 on 'connect' calls resyncFromStorage (now and again after 25 s); {C}:1015-1040 reconciles the stored elements with local ones and queues a save.")
s(10,"packages/excalidraw/data/reconcile.ts:34-35 protects only newElement and resizingElement. resizingElement is set only when the transform handle has an element (packages/excalidraw/components/App.selectionTool.ts:135-137), which is the single-selection case; for a multi-selection resize the handle has none (:1305-1314), so newer remote copies overwrite the elements being resized.","false")
s(11,f"{C}:697-717 keeps the current elements and saves them; :640-650 makes the room link; excalidraw-app/share/ShareDialog.tsx:95-134 shows the link and a QRCode. Images go along too.")
s(12,"No role, password, kick or revoke code in excalidraw-app; the link's id and key are all that is checked, and firebase-project/firestore.rules:5 allows get/write to anyone. The relay server isn't in the repository.")
s(13,f"{C}:381-401: a failed save opens an error dialog and sets the indicator; an error matching 'is longer than ... bytes' gives the 'canvas seems to be too big' text.")
s(14,"Stop: viewport frame onClose / avatar click (excalidraw-app/App.tsx, actions/actionNavigate.tsx:33-37). Leave: Collab.ts
... [5846 more characters]
````
<details><summary>result, 7 chars</summary>

````
48 True
````
</details>

I checked all 48 statements and wrote the verdicts to `/work/handoff/judge.json`: 46 are true, 2 are false and none are unclear. I changed nothing in the repository. This was done by reading the code, without running tests or the app.

**False:**
- **10, "An element you are just drawing or resizing isn't overwritten":** resizing several selected elements at once isn't protected. `resizingElement` is only set for a single element (`packages/excalidraw/components/App.selectionTool.ts:135-137`), so a newer remote copy overwrites the others mid-resize (`packages/excalidraw/data/reconcile.ts:34-35`).
- **16, "A newer version asks you to reload":** you're only asked when the message frame format is unknown. An unknown message type is ignored silently (`excalidraw-app/collab/Collab.tsx:877-878`), and an unknown element type is dropped (`packages/excalidraw/data/restore.ts:800-804`).

**Wrong level:**
- **33, the key after the `#`:** this is how it's built, and it already stands as a decision in `technical/general.md`. The product rule would only need to say the server never gets the key.
- **42, saved drawings can't be listed:** it protects other people's data, so I'd make it a rule or constraint rather than a decision. This one is a judgement call.

**True, with limits worth knowing:**
- **41:** each further member waits longer only up to the fifth; after that they all wait 2.5 seconds.
- **28:** another tab of the same browser that isn't in a session can still overwrite the stored drawing.
- **15:** the retry timing relies on how `socket.io-client` backs off. The library isn't installed, so I didn't read its code.
