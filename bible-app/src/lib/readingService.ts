import { Capacitor, registerPlugin } from "@capacitor/core";

interface ReadingServicePlugin {
  start(options: { text: string }): Promise<void>;
  update(options: { text: string }): Promise<void>;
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
// anywhere near done). No title is ever passed -- the native side falls
// back to the real app name itself, so this never needs its own
// localization.
//
// iOS needs none of this: its background-audio support is pure native
// config (AppDelegate's AVAudioSession + the "audio" UIBackgroundModes
// entry), already active for every native speak() call, with no per-play
// JS-side bookkeeping required.
const isAndroid = Capacitor.getPlatform() === "android";

export function startReadingService(text: string): void {
  if (!isAndroid) return;
  ReadingService.start({ text }).catch(() => {});
}

export function updateReadingService(text: string): void {
  if (!isAndroid) return;
  ReadingService.update({ text }).catch(() => {});
}

export function stopReadingService(): void {
  if (!isAndroid) return;
  ReadingService.stop().catch(() => {});
}
