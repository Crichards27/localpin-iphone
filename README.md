# LocalPin for iPhone

LocalPin is a personal iPhone app based on the MIT-licensed Locus 1.0.3 release, with an Xcode project and a separate prebuilt IPA for Windows signing. It uses Apple's developer location simulation through an on-device LocalDevVPN tunnel—the same general approach Vanish Mobile describes, not Vanish's app or installer.[1][2] The Windows IPA keeps the upstream native executable and map assets unchanged. The Home Screen name and bundle ID were changed, and the old distribution profile and detached signature resources were removed for personal signing. Some screens, the icon, and the developer pairing host still say **Locus**. LocalPin also keeps the `locus://` callback: if both apps are installed, open LocalDevVPN and return to LocalPin manually to avoid the callback opening the other app. The upstream IPA was built with the iOS 27.2 SDK. For an iPhone updated to **iOS 27.3.1**, use the Xcode source build below. A device build is not an on-device compatibility or rollback test.[4][10][11]

## Install from a Mac with Xcode (iOS 27.3.1)

1. Use **Xcode 27.3** on a supported Mac (Apple lists macOS Tahoe 26.6 or newer).[10] Download this private repo's ZIP on your own computer and transfer it to the Mac, or clone the repo if you already have access there. Open **`Xcode/LocalPin.xcodeproj`**. The project and its native library are included; don't open the Windows IPA in Xcode. You don't need XcodeGen.
2. In Xcode, add your own Apple Account under **Xcode → Settings → Accounts**. Select the **LocalPin** target → **Signing & Capabilities**, enable **Automatically manage signing**, and choose your **Personal Team**. If Xcode says the bundle ID isn't available, replace it with a unique reverse-DNS ID under the target's bundle identifier. Don't use your friend's signing team.[5][12]
3. Plug in and unlock your iPhone, accept **Trust This Computer** if prompted, and pick your iPhone as the destination for the **LocalPin** scheme. If prompted, turn on **Settings → Privacy & Security → Developer Mode** and complete the restart and confirmation on the iPhone. Press **Run (⌘R)**. Once LocalPin opens, stop the Xcode debug session, disconnect USB and reopen LocalPin from the Home Screen. This keeps Xcode's debugger out of the test.[6][7][12]
4. Complete **Get started → Connect this iPhone → Start pairing**, then **Developer Mode → Pair with Host → Locus** in iPhone Settings. Confirm the code on your device. Install and enable **LocalDevVPN**, return to LocalPin and tap **I’ve connected it — continue**. Xcode installs and signs the app; LocalDevVPN still handles the on-device connection.[2][9]
5. **Check on iOS 27.3.1:** on Wi-Fi, first confirm your real location in Apple Maps. With the USB cable disconnected, set a nearby test pin in LocalPin, tap **Teleport** and check that Apple Maps moves there. In LocalPin tap **Stop** while LocalDevVPN is still connected; confirm that Maps returns to your real location. If not, disconnect LocalDevVPN and restart the iPhone, then verify again. Rebooting is a fallback, not a passing result for the **Stop** test. Don't rely on the app until both checks pass.

On a borrowed Mac, use a separate macOS user account if possible and remove your Apple Account from Xcode when you're done. Don't save pairing records or provisioning profiles in the repo. If you use a free Personal Team, the installed app still needs to be signed again after the provisioning profile expires.[5]

## Install from Windows over USB

1. Use a Windows IPA signer you have independently verified and trust. Sideloadly and AltStore Classic document Windows setup, but the installers checked for this package had no Authenticode signature and were not run or bundled.[3][8] Stop if you don't have a signer you trust. Never share your Apple Account password with an unverified application or in chat.
2. Connect the iPhone with a USB data cable, unlock it, and accept **Trust This Computer** on the phone if prompted. Use your trusted signer to sign and install **`LocalPin.ipa`** under your Apple developer account. Do not use ad-hoc signing or injected tweaks. A free Personal Team provisioning profile expires after seven days; re-sign the same package to refresh it.[5][6]
3. If iOS asks you to trust a developer, go to **Settings → General → VPN & Device Management** and trust only the developer tied to your own signing account. Enable **Settings → Privacy & Security → Developer Mode**, restart when prompted and confirm on the iPhone. Developer Mode is required; the setup does not jailbreak the phone.[1][7]
4. Open LocalPin and tap **Get started**. On **Connect this iPhone**, tap **Start pairing** and allow **Local Network**. Switch to **iPhone Settings → Privacy & Security → Developer Mode → Pair with Host** and choose **Locus**. Enter your device passcode on the iPhone and the temporary pairing code shown by LocalPin when prompted. Don't export or share the resulting pairing record. For later pairing, use **LocalPin → Settings → Pair on this iPhone**.[2][9]
5. On the next setup screen, install **LocalDevVPN** from the App Store if needed, enable its local tunnel with the default settings, and return to LocalPin. Tap **I’ve connected it — continue**. Start the first simulation on a trusted Wi-Fi network: drop a pin and tap **Teleport**. Verify that Apple Maps shows the test location before relying on phone-only operation.[2][9]

The VPN is for the connection to your own device, not for masking your public IP. Map tiles, search and route planning use Apple Maps. Signing requires internet access. Do not use simulated location while relying on navigation, safety alerts, or location sharing. A reset cannot undo location data already recorded by other apps.

## Stop and undo

1. **With LocalDevVPN still connected**, tap **Stop** on the LocalPin map. Confirm that the blue dot in Apple Maps returns to your real location. If it doesn't, disconnect LocalDevVPN and **restart the iPhone**; check Maps again before relying on location.
2. To uninstall, open LocalPin → **Settings → Remove pairing file**, then delete LocalPin. Disconnect LocalDevVPN and remove **only its** profile under **Settings → General → VPN & Device Management → VPN**; delete LocalDevVPN if you installed it for this. Turn off Developer Mode if you enabled it for LocalPin and don't use it for anything else. Don’t remove unrelated developer or VPN profiles.
3. If you enabled a refresh for this app in Sideloadly, remove that refresh entry. If you also want the iPhone to forget the USB trust you granted, iOS offers **Settings → General → Transfer or Reset iPhone → Reset → Reset Location & Privacy**; that resets permissions and trust for **other** apps and computers too, so skip it unless you want that effect.[6]

## Reproduce the package

Download `Locus-1.0.3.ipa` from the pinned release below. `package_localpin.py` checks the upstream SHA-256 before opening the archive. It never signs an app, opens a network connection, or overwrites a file. On Windows with Python installed:

```powershell
python package_localpin.py .\Locus-1.0.3.ipa .\LocalPin-rebuilt.ipa
python -B -m unittest -v
Get-FileHash -Algorithm SHA256 .\LocalPin.ipa, .\LocalPin-rebuilt.ipa
```

Both hashes should match `SHA256.txt`. License notices are in `LICENSE-Locus.txt` and `LICENSE-idevice.txt`. This is an unsigned-for-install package: re-signing on Windows will change the installed copy. Source for the unmodified native app is available at the Locus release below, pinned to commit `bd0c1c39509ddc76ffe2c295624df903132b556f`. Neither the iOS installation nor the restore-to-real-location flow has yet been tested on this iPhone.

## Sources

[1] https://getvanish.app/iphone-location-spoofer-without-computer — Vanish Mobile method and setup
[2] https://github.com/ChrisMack32/Locus/blob/v1.0.3/SETUP.md — Locus v1.0.3 setup
[3] https://sideloadly.io — Sideloadly for Windows
[4] https://github.com/ChrisMack32/Locus/releases/tag/v1.0.3 — Locus v1.0.3 release and iOS SDK
[5] https://developer.apple.com/support/compare-memberships — Apple Personal Team provisioning and expiry
[6] https://support.apple.com/en-us/109054 — Apple: Trust This Computer
[7] https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device — Apple: Enable Developer Mode
[8] https://faq.altstore.io/altstore-classic/how-to-install-altstore-windows — AltStore Classic: Install on Windows
[9] https://github.com/ChrisMack32/Locus/blob/bd0c1c39509ddc76ffe2c295624df903132b556f/Locus/Features/Setup/SetupFlowView.swift — Locus v1.0.3 first-run setup flow
[10] https://developer.apple.com/support/xcode — Apple: Xcode and SDK device support
[11] https://support.apple.com/en-us/100100 — Apple security releases: iOS 27.3.1
[12] https://developer.apple.com/documentation/xcode/running-your-app-in-simulator-or-on-a-device — Apple: Run your app on a device
