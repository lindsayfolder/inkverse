package com.inkverse.bible;

import android.Manifest;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;

// Starts/updates/stops ReadingForegroundService -- see that class for why.
// A small local plugin rather than an npm package, same reasoning as
// SaveImagePlugin on iOS: this is tailored to exactly one app-specific need
// (a silent "keep playing" indicator while the chapter/page reader speaks),
// not a general-purpose capability worth its own package.
@CapacitorPlugin(
    name = "ReadingService",
    permissions = {
        @Permission(strings = { Manifest.permission.POST_NOTIFICATIONS }, alias = "notifications")
    }
)
public class ReadingServicePlugin extends Plugin {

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
        Context context = getContext();
        Intent intent = new Intent(context, ReadingForegroundService.class);
        intent.putExtra(ReadingForegroundService.EXTRA_TITLE, title);
        intent.putExtra(ReadingForegroundService.EXTRA_TEXT, text);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            context.startForegroundService(intent);
        } else {
            context.startService(intent);
        }
    }
}
