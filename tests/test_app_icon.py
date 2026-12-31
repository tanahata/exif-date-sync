"""Offline regression tests for the approved icon; never touch local hosts."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('assets/icons/exif_date_sync_icon_v3_corners_clean.png')
SCRIPT = Path('scripts/apply_app_icon.py')


class AppIconTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for relative in (SOURCE, SCRIPT):
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)
        self.manifest = self.root / 'android/app/src/main/AndroidManifest.xml'
        self.manifest.parent.mkdir(parents=True)
        self.manifest.write_text(
            '<manifest xmlns:android="http://schemas.android.com/apk/res/android">'
            '<application android:icon="@mipmap/ic_launcher" '
            'android:roundIcon="@mipmap/ic_launcher_round" /></manifest>'
        )
        self.catalog = self.root / 'macos/Runner/Assets.xcassets/AppIcon.appiconset'
        self.catalog.mkdir(parents=True)
        entries = [dict(idiom='mac', size=f'{n}x{n}', scale='1x',
                        filename=f'icon_{n}.png') for n in (16, 32, 64, 128, 256, 512, 1024)]
        (self.catalog / 'Contents.json').write_text(json.dumps({'images': entries}))

    def run_helper(self, platform, *, success=True):
        result = subprocess.run([sys.executable, str(self.root / SCRIPT), platform],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def assert_png(self, path, size):
        with Image.open(path) as image:
            self.assertEqual((image.format, image.size), ('PNG', (size, size)))

    def generated(self):
        return {p: p.read_bytes() for p in self.root.rglob('*.png')
                if p != self.root / SOURCE}

    def test_android_sizes_and_manifest(self):
        self.run_helper('android')
        for density, size in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96),
                              ('xxhdpi', 144), ('xxxhdpi', 192)]:
            self.assert_png(self.manifest.parent / 'res' / f'mipmap-{density}' /
                            'exif_date_sync_icon.png', size)
        res = self.manifest.parent / 'res'
        self.assert_png(res / 'drawable-nodpi/exif_date_sync_v3_art.png', 432)
        self.assertIn('@drawable/exif_date_sync_v3_art', (res / 'mipmap-anydpi-v26/exif_date_sync_icon.xml').read_text())
        for attr in ('icon', 'roundIcon'):
            self.assertIn(f'android:{attr}="@mipmap/exif_date_sync_icon"',
                          self.manifest.read_text())

    def test_macos_sizes_and_repeatability(self):
        self.run_helper('android')
        self.run_helper('macos')
        for size in (16, 32, 64, 128, 256, 512, 1024):
            self.assert_png(self.catalog / f'icon_{size}.png', size)
        before = self.generated()
        self.assertEqual(len(before), 13)
        manifest = self.manifest.read_bytes()
        self.run_helper('android')
        self.run_helper('macos')
        self.assertEqual(self.generated(), before)
        self.assertEqual(self.manifest.read_bytes(), manifest)

    def test_hash_mismatch_preserves_generated_files(self):
        self.run_helper('android')
        self.run_helper('macos')
        before = self.generated()
        manifest = self.manifest.read_bytes()
        (self.root / SOURCE).write_bytes(b'not the approved PNG')
        for platform in ('android', 'macos'):
            result = self.run_helper(platform, success=False)
            self.assertIn('SHA-256 mismatch', result.stderr)
        self.assertEqual(self.generated(), before)
        self.assertEqual(self.manifest.read_bytes(), manifest)


if __name__ == '__main__':
    unittest.main()
