package com.inkverse.bible;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.IBinder;
import android.support.v4.media.MediaMetadataCompat;
import android.support.v4.media.session.MediaSessionCompat;
import android.support.v4.media.session.PlaybackStateCompat;
import androidx.media.session.MediaButtonReceiver;
import androidx.annotation.Nullable;
import androidx.core.app.NotificationCompat;
import androidx.core.content.ContextCompat;

// A foreground service with a MediaSessionCompat-backed notification --
// started while the chapter/page reader is speaking, stopped the moment it
// isn't. Two separate jobs, both only needed while something's actually
// playing:
// - Keeping the app process alive (see the class comment this had before
//   the media session existed): without it, Android can suspend the app
//   fairly quickly once nothing's visibly in the foreground, well before
//   the current chapter is anywhere near done. The actual speech plays
//   through Android's own android.speech.tts.TextToSpeech engine (see
//   @capacitor-community/text-to-speech), a separate system service that
//   keeps producing audio for an utterance already queued to it; this
//   service's job is purely to keep the calling app process itself alive
//   long enough to queue the next one.
// - Giving the reader a real Play/Pause/Next/Previous control from the
//   lock screen, Control Center-equivalent, or even a Bluetooth headset --
//   not just a static "still reading" indicator. MediaSessionCompat.Callback
//   is what both the notification's own action buttons (via
//   MediaButtonReceiver) and the system's own lock-screen transport
//   controls call into; ReadingServicePlugin is the other half of this,
//   forwarding those calls on to JS as plain events.
public class ReadingForegroundService extends Service {

    public static final String CHANNEL_ID = "reading_playback";
    private static final int NOTIFICATION_ID = 7201;

    public static final String EXTRA_TITLE = "title";
    public static final String EXTRA_TEXT = "text";
    public static final String EXTRA_PLAYING = "playing";
    public static final String ACTION_STOP = "com.inkverse.bible.action.STOP_READING_SERVICE";

    // Forwards MediaSessionCompat.Callback events to JS -- set once by
    // ReadingServicePlugin.load(), read here regardless of whether that
    // exact plugin instance is still the one Capacitor currently holds
    // (there's only ever one, for this app's lifetime).
    public interface ActionListener {
        void onPlay();
        void onPause();
        void onNext();
        void onPrevious();
    }

    public static ActionListener listener;

    private MediaSessionCompat mediaSession;
    // Decoded once and reused -- R.mipmap.ic_launcher resolves to an
    // AdaptiveIconDrawable on modern Android, not a flat Bitmap, so this
    // renders it onto a canvas itself rather than trying to decode the
    // resource directly as image bytes (which only works for older,
    // non-adaptive launcher icon formats).
    private Bitmap appIconBitmap;

    @Override
    public void onCreate() {
        super.onCreate();
        mediaSession = new MediaSessionCompat(this, "InkverseReadingSession");
        mediaSession.setCallback(
            new MediaSessionCompat.Callback() {
                @Override
                public void onPlay() {
                    if (listener != null) listener.onPlay();
                }

                @Override
                public void onPause() {
                    if (listener != null) listener.onPause();
                }

                @Override
                public void onSkipToNext() {
                    if (listener != null) listener.onNext();
                }

                @Override
                public void onSkipToPrevious() {
                    if (listener != null) listener.onPrevious();
                }
            }
        );
        mediaSession.setActive(true);
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        // A notification action tap (or a hardware/Bluetooth media button)
        // arrives here as a plain media-button Intent, forwarded by
        // MediaButtonReceiver -- hand it to the session so its Callback
        // above fires, exactly like a lock-screen tap would.
        if (intent != null && MediaButtonReceiver.handleIntent(mediaSession, intent) != null) {
            return START_NOT_STICKY;
        }

        if (intent != null && ACTION_STOP.equals(intent.getAction())) {
            mediaSession.setActive(false);
            mediaSession.release();
            stopForeground(true);
            stopSelf();
            return START_NOT_STICKY;
        }

        String title = intent != null ? intent.getStringExtra(EXTRA_TITLE) : null;
        String text = intent != null ? intent.getStringExtra(EXTRA_TEXT) : null;
        boolean playing = intent == null || intent.getBooleanExtra(EXTRA_PLAYING, true);

        updateSession(title, text, playing);
        Notification notification = buildNotification(title, text, playing);

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK);
        } else {
            startForeground(NOTIFICATION_ID, notification);
        }
        return START_NOT_STICKY;
    }

    private Bitmap getAppIconBitmap() {
        if (appIconBitmap != null) return appIconBitmap;
        Drawable drawable = ContextCompat.getDrawable(this, R.mipmap.ic_launcher);
        if (drawable == null) return null;
        int width = Math.max(drawable.getIntrinsicWidth(), 1);
        int height = Math.max(drawable.getIntrinsicHeight(), 1);
        Bitmap bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888);
        Canvas canvas = new Canvas(bitmap);
        drawable.setBounds(0, 0, canvas.getWidth(), canvas.getHeight());
        drawable.draw(canvas);
        appIconBitmap = bitmap;
        return appIconBitmap;
    }

    private void updateSession(String title, String text, boolean playing) {
        mediaSession.setMetadata(
            new MediaMetadataCompat.Builder()
                .putString(MediaMetadataCompat.METADATA_KEY_TITLE, title != null && !title.isEmpty() ? title : getString(R.string.app_name))
                .putString(MediaMetadataCompat.METADATA_KEY_ARTIST, text != null ? text : "")
                .putBitmap(MediaMetadataCompat.METADATA_KEY_ALBUM_ART, getAppIconBitmap())
                .build()
        );
        mediaSession.setPlaybackState(
            new PlaybackStateCompat.Builder()
                .setActions(
                    PlaybackStateCompat.ACTION_PLAY
                        | PlaybackStateCompat.ACTION_PAUSE
                        | PlaybackStateCompat.ACTION_PLAY_PAUSE
                        | PlaybackStateCompat.ACTION_SKIP_TO_NEXT
                        | PlaybackStateCompat.ACTION_SKIP_TO_PREVIOUS
                )
                .setState(playing ? PlaybackStateCompat.STATE_PLAYING : PlaybackStateCompat.STATE_PAUSED, 0, 1.0f)
                .build()
        );
    }

    private Notification buildNotification(String title, String text, boolean playing) {
        createChannelIfNeeded();

        Intent openIntent = new Intent(this, MainActivity.class);
        openIntent.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            flags |= PendingIntent.FLAG_IMMUTABLE;
        }
        PendingIntent contentIntent = PendingIntent.getActivity(this, 0, openIntent, flags);

        NotificationCompat.Action previousAction = new NotificationCompat.Action(
            R.drawable.ic_action_previous,
            "Previous",
            MediaButtonReceiver.buildMediaButtonPendingIntent(this, PlaybackStateCompat.ACTION_SKIP_TO_PREVIOUS)
        );
        NotificationCompat.Action playPauseAction = new NotificationCompat.Action(
            playing ? R.drawable.ic_action_pause : R.drawable.ic_action_play,
            playing ? "Pause" : "Play",
            MediaButtonReceiver.buildMediaButtonPendingIntent(this, PlaybackStateCompat.ACTION_PLAY_PAUSE)
        );
        NotificationCompat.Action nextAction = new NotificationCompat.Action(
            R.drawable.ic_action_next,
            "Next",
            MediaButtonReceiver.buildMediaButtonPendingIntent(this, PlaybackStateCompat.ACTION_SKIP_TO_NEXT)
        );

        return new NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_stat_reading)
            .setLargeIcon(getAppIconBitmap())
            .setContentTitle(title != null && !title.isEmpty() ? title : getString(R.string.app_name))
            .setContentText(text != null ? text : "")
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setPriority(NotificationCompat.PRIORITY_LOW)
            .setCategory(NotificationCompat.CATEGORY_TRANSPORT)
            .setContentIntent(contentIntent)
            .addAction(previousAction)
            .addAction(playPauseAction)
            .addAction(nextAction)
            .setStyle(
                new androidx.media.app.NotificationCompat.MediaStyle()
                    .setMediaSession(mediaSession.getSessionToken())
                    .setShowActionsInCompactView(0, 1, 2)
            )
            .build();
    }

    private void createChannelIfNeeded() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationManager manager = getSystemService(NotificationManager.class);
            if (manager != null && manager.getNotificationChannel(CHANNEL_ID) == null) {
                NotificationChannel channel = new NotificationChannel(
                    CHANNEL_ID,
                    "Reading playback",
                    NotificationManager.IMPORTANCE_LOW
                );
                channel.setDescription("Shown while Inkverse is reading a passage aloud");
                manager.createNotificationChannel(channel);
            }
        }
    }

    @Override
    public void onDestroy() {
        if (mediaSession != null) {
            mediaSession.setActive(false);
            mediaSession.release();
        }
        super.onDestroy();
    }

    @Nullable
    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }
}
