import Foundation
import Capacitor
import Photos
import UIKit

// A small local plugin, not an SPM/CocoaPods dependency -- @capacitor-community/media
// (used for this same feature on Android) only ships a legacy CocoaPods podspec for
// iOS, no Package.swift, and this project's iOS side is SPM-only, so that plugin can't
// be compiled in here at all. Saving a verse card to Photos only needs one native call
// (PHPhotoLibrary's own asset-creation API), so a tiny local plugin avoids migrating
// the whole iOS build off SPM just for one feature.
@objc(SaveImagePlugin)
public class SaveImagePlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "SaveImagePlugin"
    public let jsName = "SaveImage"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "savePhoto", returnType: CAPPluginReturnPromise)
    ]

    @objc func savePhoto(_ call: CAPPluginCall) {
        guard let path = call.getString("path"), let commaIndex = path.firstIndex(of: ",") else {
            call.reject("Missing or invalid data URI")
            return
        }
        let base64String = String(path[path.index(after: commaIndex)...])
        guard let data = Data(base64Encoded: base64String), let image = UIImage(data: data) else {
            call.reject("Could not decode image data")
            return
        }

        // .addOnly, not full library access -- matches NSPhotoLibraryAddUsageDescription
        // in Info.plist, and is all this ever needs: it only ever adds one new photo,
        // never reads or lists existing ones.
        PHPhotoLibrary.requestAuthorization(for: .addOnly) { status in
            guard status == .authorized || status == .limited else {
                call.reject("Permission denied")
                return
            }
            PHPhotoLibrary.shared().performChanges({
                PHAssetChangeRequest.creationRequestForAsset(from: image)
            }, completionHandler: { success, error in
                if success {
                    call.resolve()
                } else {
                    call.reject("Failed to save image", nil, error)
                }
            })
        }
    }
}
