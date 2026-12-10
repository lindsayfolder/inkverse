import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.inkverse.bible',
  appName: 'Inkverse',
  webDir: 'dist',
  // Capacitor disables pinch-to-zoom by default on both platforms (it's off
  // in a WKWebView/Android WebView unless asked for) -- this is the one flag
  // that turns it back on, matching the PWA's normal mobile-browser behavior.
  zoomEnabled: true
};

export default config;
