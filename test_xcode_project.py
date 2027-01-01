"""Structural checks for the checked-in LocalPin Xcode project."""

import hashlib
from pathlib import Path
import plistlib
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent / 'Xcode'
PROJECT = ROOT / 'LocalPin.xcodeproj'


class XcodeProjectTest(unittest.TestCase):
    def test_project_bundles_a_shared_physical_device_scheme(self):
        project = (PROJECT / 'project.pbxproj').read_text(encoding='utf-8')
        scheme = ET.parse(PROJECT / 'xcshareddata/xcschemes/LocalPin.xcscheme')
        ref = scheme.find('./BuildAction/BuildActionEntries/BuildActionEntry/BuildableReference')
        self.assertIsNotNone(ref)
        self.assertEqual(ref.get('ReferencedContainer'), 'container:LocalPin.xcodeproj')
        self.assertEqual(ref.get('BuildableName'), 'LocalPin.app')
        self.assertIn(ref.get('BlueprintIdentifier') + ' /* LocalPin */', project)
        self.assertEqual(project.count('SUPPORTED_PLATFORMS = iphoneos;'), 2)
        self.assertIn('lastKnownFileType = folder.iconcomposer.icon; path = AppIcon.icon;', project)
        self.assertEqual(project.count('CODE_SIGN_STYLE = Automatic;'), 2)
        self.assertEqual(project.count('PRODUCT_BUNDLE_IDENTIFIER = local.connor.localpin;'), 2)
        self.assertNotIn('CODE_SIGN_ENTITLEMENTS =', project)
        self.assertEqual(project.count('DEVELOPMENT_TEAM = "";'), 4)

    def test_app_retains_the_pairing_and_vpn_permissions(self):
        with (ROOT / 'Locus/Resources/Info.plist').open('rb') as handle:
            info = plistlib.load(handle)
        self.assertEqual(info['CFBundleDisplayName'], 'LocalPin')
        self.assertEqual(info['CFBundleURLTypes'][0]['CFBundleURLSchemes'], ['locus'])
        self.assertIn('localdevvpn', info['LSApplicationQueriesSchemes'])
        self.assertIn('_remotepairing-pairable-host._tcp', info['NSBonjourServices'])
        self.assertTrue(info['NSLocalNetworkUsageDescription'])

    def test_native_library_matches_the_published_source_tree(self):
        lib = ROOT / 'Vendor/idevice/libidevice_ffi.a'
        # Git blob ID at the pinned Locus commit; this checks the actual vendored archive.
        object_hash = hashlib.sha1(usedforsecurity=False)
        object_hash.update(f'blob {lib.stat().st_size}\0'.encode('ascii'))
        with lib.open('rb') as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b''):
                object_hash.update(chunk)
        self.assertEqual(object_hash.hexdigest(), '1ff0cf88fcd35ae2feee3882982c10015414b946')


if __name__ == '__main__':
    unittest.main()
