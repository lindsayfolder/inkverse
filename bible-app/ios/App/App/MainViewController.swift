import Capacitor

// Capacitor's own cap-sync-generated plugin registration (ios/App/App/
// capacitor.config.json's packageClassList) only ever covers npm-installed
// plugins -- it has no way to discover a local, non-npm Swift file like
// ReadingServicePlugin.swift. Manually registering it here instead, in
// capacitorDidLoad, is Capacitor's own supported path for exactly this
// case, and (unlike the generated config file) survives every future
// `cap sync` untouched.
class MainViewController: CAPBridgeViewController {
    override func capacitorDidLoad() {
        super.capacitorDidLoad()
        bridge?.registerPluginInstance(ReadingServicePlugin())
    }
}
