package com.inkverse.bible;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(ReadingServicePlugin.class);
        super.onCreate(savedInstanceState);
    }
}
