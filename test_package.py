import os
from pathlib import Path
import plistlib
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
UPSTREAM = Path(os.environ.get('LOCALPIN_TEST_IPA', BASE / 'Locus-1.0.3.ipa'))
PLIST = 'Payload/Locus.app/Info.plist'
SIGNING = {'Payload/Locus.app/embedded.mobileprovision',
           'Payload/Locus.app/_CodeSignature/',
           'Payload/Locus.app/_CodeSignature/CodeResources'}


class PackageTest(unittest.TestCase):
    def run_packager(self, source, target):
        return subprocess.run([sys.executable, str(BASE / 'package_localpin.py'),
                               str(source), str(target)],
                              capture_output=True, text=True, check=False)

    def test_release_can_be_repackaged_without_modifying_app_code(self):
        with tempfile.TemporaryDirectory(dir=BASE) as tmp:
            dest = Path(tmp) / 'LocalPin.ipa'
            proc = self.run_packager(UPSTREAM, dest)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with ZipFile(UPSTREAM) as original, ZipFile(dest) as custom:
                self.assertIsNone(custom.testzip())
                self.assertEqual(set(custom.namelist()), set(original.namelist()) - SIGNING)
                old = plistlib.loads(original.read(PLIST))
                new = plistlib.loads(custom.read(PLIST))
                self.assertEqual(new, {**old, 'CFBundleDisplayName': 'LocalPin',
                                       'CFBundleName': 'LocalPin',
                                       'CFBundleIdentifier': 'local.connor.localpin'})
                for member in (set(custom.namelist()) - {PLIST}):
                    self.assertEqual(custom.read(member), original.read(member), member)
                    self.assertEqual(custom.getinfo(member).external_attr,
                                     original.getinfo(member).external_attr, member)

    def test_rejects_a_modified_release_without_writing_output(self):
        with tempfile.TemporaryDirectory(dir=BASE) as tmp:
            source = Path(tmp) / 'wrong.ipa'
            data = bytearray(UPSTREAM.read_bytes())
            data[len(data) // 2] ^= 1
            source.write_bytes(data)
            dest = Path(tmp) / 'LocalPin.ipa'
            proc = self.run_packager(source, dest)
            self.assertEqual(proc.returncode, 1)
            self.assertIn('does not match', proc.stderr)
            self.assertFalse(dest.exists())

    def test_does_not_overwrite_an_existing_output(self):
        with tempfile.TemporaryDirectory(dir=BASE) as tmp:
            dest = Path(tmp) / 'LocalPin.ipa'
            dest.write_bytes(b'existing')
            proc = self.run_packager(UPSTREAM, dest)
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(dest.read_bytes(), b'existing')


if __name__ == '__main__':
    unittest.main()
