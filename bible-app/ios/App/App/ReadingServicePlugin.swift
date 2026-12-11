import Foundation
import Capacitor
import MediaPlayer

// System media controls (lock screen / Control Center "Now Playing") for
// the chapter/page reader -- a local, non-npm Swift file for the same
// reason as the Android equivalent (ReadingServicePlugin.java): tailored to
// exactly this one app-specific need.
//
// Unlike Android, this needs no foreground-service-style keep-alive of its
// own -- the "audio" UIBackgroundMode + AVAudioSession category already set
// up in AppDelegate are what keep AVSpeechSynthesizer actually speaking in
// the background; this plugin's only job is the Now Playing UI and routing
// its Play/Pause/Next/Previous taps back to JS as plain events, the same
// "stop, remember position, restart from there" pause/resume JS already
// implements for native (see lib/tts.ts's own comment on why: neither
// platform's native TTS plugin exposes a real pause/resume of its own).
@objc(ReadingServicePlugin)
public class ReadingServicePlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "ReadingServicePlugin"
    public let jsName = "ReadingService"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "start", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "update", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "stop", returnType: CAPPluginReturnPromise)
    ]

    public override func load() {
        let center = MPRemoteCommandCenter.shared()

        center.playCommand.isEnabled = true
        center.playCommand.addTarget { [weak self] _ in
            self?.notifyListeners("play", data: [:])
            return .success
        }

        center.pauseCommand.isEnabled = true
        center.pauseCommand.addTarget { [weak self] _ in
            self?.notifyListeners("pause", data: [:])
            return .success
        }

        center.nextTrackCommand.isEnabled = true
        center.nextTrackCommand.addTarget { [weak self] _ in
            self?.notifyListeners("next", data: [:])
            return .success
        }

        center.previousTrackCommand.isEnabled = true
        center.previousTrackCommand.addTarget { [weak self] _ in
            self?.notifyListeners("previous", data: [:])
            return .success
        }
    }

    @objc func start(_ call: CAPPluginCall) {
        updateNowPlayingInfo(call)
        call.resolve()
    }

    @objc func update(_ call: CAPPluginCall) {
        updateNowPlayingInfo(call)
        call.resolve()
    }

    @objc func stop(_ call: CAPPluginCall) {
        MPNowPlayingInfoCenter.default().nowPlayingInfo = nil
        MPNowPlayingInfoCenter.default().playbackState = .stopped
        call.resolve()
    }

    // Looked up once and reused -- UIImage(named:) can't load an app icon
    // directly by a fixed name (app icons are their own special asset
    // catalog entry, not a normal named image); this is the standard
    // documented dance to get it anyway via the Info.plist's own icon list.
    private static let appIconImage: UIImage? = {
        guard
            let icons = Bundle.main.infoDictionary?["CFBundleIcons"] as? [String: Any],
            let primary = icons["CFBundlePrimaryIcon"] as? [String: Any],
            let files = primary["CFBundleIconFiles"] as? [String],
            let lastFile = files.last
        else { return nil }
        return UIImage(named: lastFile)
    }()

    private func updateNowPlayingInfo(_ call: CAPPluginCall) {
        let title = call.getString("title") ?? ""
        let text = call.getString("text") ?? ""
        let playing = call.getBool("playing") ?? true
        let appName = Bundle.main.object(forInfoDictionaryKey: "CFBundleDisplayName") as? String ?? "Bible"

        var info = MPNowPlayingInfoCenter.default().nowPlayingInfo ?? [:]
        info[MPMediaItemPropertyTitle] = title.isEmpty ? appName : title
        info[MPMediaItemPropertyArtist] = text
        if let icon = ReadingServicePlugin.appIconImage {
            info[MPMediaItemPropertyArtwork] = MPMediaItemArtwork(boundsSize: icon.size) { _ in icon }
        }
        // No real elapsed/duration tracking exists for narrated speech the
        // way it would for an audio file, so this is presented the same
        // way a live radio stream is -- no scrub bar, no "time remaining".
        info[MPNowPlayingInfoPropertyIsLiveStream] = true
        info[MPNowPlayingInfoPropertyPlaybackRate] = playing ? 1.0 : 0.0
        MPNowPlayingInfoCenter.default().nowPlayingInfo = info
        // Required (iOS 13+) for a non-AVPlayer "now playing" app like this
        // one -- without it Control Center won't surface the widget at all,
        // even with valid nowPlayingInfo and an active audio session.
        MPNowPlayingInfoCenter.default().playbackState = playing ? .playing : .paused
    }
}
