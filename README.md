# LocalPin for iPhone

LocalPin is a personal Windows-to-iPhone package based on the MIT-licensed Locus 1.0.3 release. It uses Apple's developer location simulation through an on-device LocalDevVPN tunnel—the same general approach Vanish Mobile describes, not Vanish's app or installer.[1][2] The original native executable and map assets were not changed. The Home Screen name and bundle ID were changed, and the old distribution profile and detached signature resources were removed for personal signing. Some screens, the icon, and the developer pairing host still say **Locus**. LocalPin also keeps the `locus://` callback: if both apps are installed, open LocalDevVPN and return to LocalPin manually to avoid the callback opening the other app. The upstream release was built with the iOS 27.2 SDK; this package has not been run on your iOS 27.2.1 device.[4]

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
