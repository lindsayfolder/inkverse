package com.inkverse.bible;

import android.Manifest;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import com.getcapacitor.JSObject;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;

// Starts/updates/stops ReadingForegroundService, and forwards its
// MediaSessionCompat.Callback events (see ReadingForegroundService.ActionListener)
// on to JS as plain plugin events -- see that class for why. A small local
// plugin rather than an npm package, same reasoning as SaveImagePlugin on
// iOS: this is tailored to exactly one app-specific need, not a
// general-purpose capability worth its own package.
@CapacitorPlugin(
    name = "ReadingService",
    permissions = {
        @Permission(strings = { Manifest.permission.POST_NOTIFICATIONS }, alias = "notifications")
    }
)
public class ReadingServicePlugin extends Plugin implements ReadingForegroundService.ActionListener {

    @Override
    public void load() {
        ReadingForegroundService.listener = this;
    }

    @Override
    public void onPlay() {
        notifyListeners("play", new JSObject());
    }

    @Override
    public void onPause() {
        notifyListeners("pause", new JSObject());
    }

    @Override
    public void onNext() {
        notifyListeners("next", new JSObject());
    }

    @Override
    public void onPrevious() {
        notifyListeners("previous", new JSObject());
    }

    @PluginMethod
    public void start(PluginCall call) {
        startOrUpdate(call);
        // The foreground service above is already running at this point
        // regardless of notification permission -- this only governs
        // whether its notification is actually visible to the reader, so
        // it's fine to resolve either way once asked.
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU
            && getPermissionState("notifications") != PermissionState.GRANTED) {
            requestPermissionForAlias("notifications", call, "notificationPermissionCallback");
            return;
        }
        call.resolve();
    }

    @PermissionCallback
    private void notificationPermissionCallback(PluginCall call) {
        call.resolve();
    }

    @PluginMethod
    public void update(PluginCall call) {
        startOrUpdate(call);
        call.resolve();
    }

    @PluginMethod
    public void stop(PluginCall call) {
        Intent intent = new Intent(getContext(), ReadingForegroundService.class);
        intent.setAction(ReadingForegroundService.ACTION_STOP);
        getContext().startService(intent);
        call.resolve();
    }

    private void startOrUpdate(PluginCall call) {
        String title = call.getString("title", "");
        String text = call.getString("text", "");
        boolean playing = Boolean.TRUE.equals(call.getBoolean("playing", true));
        Context context = getContext();
        Intent intent = new Intent(context, ReadingForegroundService.class);
        intent.putExtra(ReadingForegroundService.EXTRA_TITLE, title);
        intent.putExtra(ReadingForegroundService.EXTRA_TEXT, text);
        intent.putExtra(ReadingForegroundService.EXTRA_PLAYING, playing);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            context.startForegroundService(intent);
        } else {
            context.startService(intent);
        }
    }
}
