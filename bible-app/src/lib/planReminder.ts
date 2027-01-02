import { Capacitor } from "@capacitor/core";
import { LocalNotifications } from "@capacitor/local-notifications";
import { NativeSettings, AndroidSettings, IOSSettings } from "capacitor-native-settings";

// Daily local reminder for reading plans -- native builds only. A real
// push notification needs a server to send it from; this is the
// device-scheduled kind instead, which needs none and works fully offline,
// matching the rest of this app. There's no reliable equivalent on the PWA
// (iOS Safari's web-notification support is too inconsistent to build on),
// so the Settings control for this stays hidden there entirely rather than
// offering a toggle that silently does nothing.
//
// @capacitor/local-notifications used to be imported dynamically here, to
// keep its code out of the PWA bundle (every other native plugin in this
// app -- Share, Filesystem, Media -- is a static import instead, and is
// folded into the main bundle regardless of platform). That dynamic
// import() never resolved or rejected inside Capacitor's iOS WKWebView --
// confirmed on-device: "loading plugin..." logged, then nothing, forever,
// silently eating the permission request and leaving the reminder toggle
// looking like it does nothing. Reverted to a static import, matching
// every other plugin here, to actually work.
const REMINDER_ID = 1001;

// "granted" actually scheduled it; "denied" means the OS-level notification
// permission isn't there (the toggle itself gives no sign of this, since it's
// just a stored preference, so the caller needs this to warn the reader
// instead of leaving a reminder that silently never fires); "unavailable"
// covers the PWA and any other case where there's nothing to schedule.
export type ScheduleResult = "granted" | "denied" | "unavailable";

export async function scheduleReminder(time: string, title: string, body: string): Promise<ScheduleResult> {
  if (!Capacitor.isNativePlatform()) return "unavailable";
  try {
    const perm = await LocalNotifications.requestPermissions();
    if (perm.display !== "granted") return "denied";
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
    return "granted";
  } catch {
    // The native plugin genuinely isn't available -- reading plans still
    // work fine without the reminder.
    return "unavailable";
  }
}

export async function cancelReminder(): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  try {
    await LocalNotifications.cancel({ notifications: [{ id: REMINDER_ID }] });
  } catch {
    // Nothing to cancel, or the plugin isn't available -- either is fine.
  }
}

// Once the OS has recorded an answer to the notification-permission prompt
// (granted or denied), no app can make it ask again -- that's an iOS/Android
// platform restriction, not something this code can work around. The one way
// back is the reader changing it by hand in system Settings, so this checks
// the current answer without prompting (unlike scheduleReminder's call to
// requestPermissions, this never shows a dialog) so Settings can offer a
// direct link there instead of leaving a denied toggle looking broken.
export async function isReminderPermissionDenied(): Promise<boolean> {
  if (!Capacitor.isNativePlatform()) return false;
  try {
    const perm = await LocalNotifications.checkPermissions();
    return perm.display === "denied";
  } catch {
    return false;
  }
}

export async function openNotificationSettings(): Promise<void> {
  try {
    await NativeSettings.open({
      optionAndroid: AndroidSettings.AppNotification,
      optionIOS: IOSSettings.AppNotification,
    });
  } catch {
    // Nothing to do if the native settings screen can't be opened.
  }
}
