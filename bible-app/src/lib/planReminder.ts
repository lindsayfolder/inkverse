import { Capacitor } from "@capacitor/core";

// Daily local reminder for reading plans -- native builds only. A real
// push notification needs a server to send it from; this is the
// device-scheduled kind instead, which needs none and works fully offline,
// matching the rest of this app. There's no reliable equivalent on the PWA
// (iOS Safari's web-notification support is too inconsistent to build on),
// so the Settings control for this stays hidden there entirely rather than
// offering a toggle that silently does nothing.
//
// @capacitor/local-notifications is imported dynamically, not at module
// scope, specifically so its code is never fetched by the PWA at all --
// Capacitor.isNativePlatform() is false there, so this branch never runs,
// and a dynamic import() lets the bundler split the plugin into its own
// chunk instead of folding it into the main bundle every platform pays for.
const REMINDER_ID = 1001;

async function loadPlugin() {
  const { LocalNotifications } = await import("@capacitor/local-notifications");
  return LocalNotifications;
}

export async function scheduleReminder(time: string, title: string, body: string): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    const LocalNotifications = await loadPlugin();
    const perm = await LocalNotifications.requestPermissions();
    if (perm.display !== "granted") return;
    const [hour, minute] = time.split(":").map(Number);
    await LocalNotifications.cancel({ notifications: [{ id: REMINDER_ID }] });
    await LocalNotifications.schedule({
      notifications: [
        {
          id: REMINDER_ID,
          title,
          body,
          // Leaving day/weekday/month unset on `on` is what makes this a
          // daily repeat at this hour/minute, not a one-off -- `repeats`
          // itself only applies to the separate `at`-style schedule.
          schedule: { on: { hour, minute }, allowWhileIdle: true },
        },
      ],
    });
  } catch {
    // Permission denied, or the native plugin genuinely isn't available --
    // either way, reading plans still work fine without the reminder.
  }
}

export async function cancelReminder(): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    const LocalNotifications = await loadPlugin();
    await LocalNotifications.cancel({ notifications: [{ id: REMINDER_ID }] });
  } catch {
    // Nothing to cancel, or the plugin isn't available -- either is fine.
  }
}
