import { Capacitor, registerPlugin, type PluginListenerHandle } from "@capacitor/core";

interface ReadingServicePlugin {
  start(options: { title: string; text: string; playing: boolean }): Promise<void>;
  update(options: { title: string; text: string; playing: boolean }): Promise<void>;
  stop(): Promise<void>;
  addListener(eventName: "play" | "pause" | "next" | "previous", listenerFunc: () => void): Promise<PluginListenerHandle>;
}

const ReadingService = registerPlugin<ReadingServicePlugin>("ReadingService");

// Native system media controls (iOS's lock-screen/Control Center "Now
// Playing" widget, Android's media-style notification) for the chapter/page
// reader -- running while either player is active. Each platform's own
// native side decides what "running" actually means:
// - Android: a foreground service with a MediaSession-backed notification
//   (see android/.../ReadingForegroundService.java), which is also what
//   keeps the app process alive long enough to keep queuing utterances once
//   the reader's left the app -- without it Android can suspend the
//   process well before a chapter is anywhere near done.
// - iOS: MPNowPlayingInfoCenter + MPRemoteCommandCenter (see
//   ios/App/App/ReadingServicePlugin.swift) -- no foreground-service
//   equivalent needed, since the "audio" UIBackgroundMode + AVAudioSession
//   category already keep speech going in the background on their own;
//   this plugin's only job there is the system Now Playing UI itself.
//
// Neither platform can pause/resume the actual speech engine on its own
// (confirmed from both native TTS plugins' own source -- see lib/tts.ts's
// own comment on this) -- a system control's pause/play/next/previous tap
// arrives here as a plain event, and setReadingServiceHandlers is how
// App.tsx wires that back to its real player state.
const isNative = Capacitor.isNativePlatform();

let handlers = {
  onPlay: () => {},
  onPause: () => {},
  onNext: () => {},
  onPrevious: () => {},
};

// Registered once, at module scope, rather than inside a React effect tied
// to render state -- see setReadingServiceHandlers for why the *handlers*
// themselves can still always be up to date despite that.
if (isNative) {
  ReadingService.addListener("play", () => handlers.onPlay());
  ReadingService.addListener("pause", () => handlers.onPause());
  ReadingService.addListener("next", () => handlers.onNext());
  ReadingService.addListener("previous", () => handlers.onPrevious());
}

// Called once from App.tsx with an object whose methods close over
// whatever is current at call time (a ref updated every render, same
// pattern this file already uses for chapterPlayerStateRef etc.) -- so the
// listeners registered once above, at module load, still always reach
// current behavior instead of whatever render happened to be active when
// they were first wired up.
export function setReadingServiceHandlers(next: typeof handlers): void {
  handlers = next;
}

export function startReadingService(title: string, text: string, playing: boolean): void {
  if (!isNative) return;
  ReadingService.start({ title, text, playing }).catch((err) => {
    // TEMPORARY — a reader reported seeing no Now Playing widget on iOS at
    // all; surfaces the real native error (if any) instead of swallowing
    // it, so the cause can be read off the device. Remove once diagnosed.
    const msg = err instanceof Error ? err.message : String(err);
    alert(`[reading service debug] ${msg}`);
  });
}

export function updateReadingService(title: string, text: string, playing: boolean): void {
  if (!isNative) return;
  ReadingService.update({ title, text, playing }).catch(() => {});
}

export function stopReadingService(): void {
  if (!isNative) return;
  ReadingService.stop().catch(() => {});
}
