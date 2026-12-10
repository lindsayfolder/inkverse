import { Capacitor, registerPlugin } from "@capacitor/core";

interface ReadingServicePlugin {
  start(options: { title: string; text: string }): Promise<void>;
  update(options: { title: string; text: string }): Promise<void>;
  stop(): Promise<void>;
}

const ReadingService = registerPlugin<ReadingServicePlugin>("ReadingService");

// Android-only: keeps the chapter/page reader actually speaking once the
// reader has left the app (switched apps, locked the screen, or is just
// looking at a different in-app screen) by running a small foreground
// service with a plain "now reading" notification for as long as either
// player is active -- see android/.../ReadingForegroundService.java for why
// this is needed at all (without it, Android can suspend the app process,
// and with it, fairly quickly, well before the current utterance is
// anywhere near done). title is a short, localized verb (t.readingNotification-
// Label, "Reading") rather than the app name -- the notification already
// shows the app name/icon on its own, so repeating it as the title too just
// read as redundant.
//
// iOS needs none of this: its background-audio support is pure native
// config (AppDelegate's AVAudioSession + the "audio" UIBackgroundModes
// entry), already active for every native speak() call, with no per-play
// JS-side bookkeeping required.
const isAndroid = Capacitor.getPlatform() === "android";

export function startReadingService(title: string, text: string): void {
  if (!isAndroid) return;
  ReadingService.start({ title, text }).catch(() => {});
}

export function updateReadingService(title: string, text: string): void {
  if (!isAndroid) return;
  ReadingService.update({ title, text }).catch(() => {});
}

export function stopReadingService(): void {
  if (!isAndroid) return;
  ReadingService.stop().catch(() => {});
}
