#!/usr/bin/env python3
"""Apply the approved V3 icon to disposable Flutter hosts."""
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'assets/icons/exif_date_sync_icon_v3_corners_clean.png'
SHA256 = 'edda9fbbd569dacfece556769597912b366fc7561ba9f29c235944e1ab6595c0'


def apply(platform):
    from PIL import Image

    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise SystemExit('Approved V3 icon SHA-256 mismatch')
    with Image.open(SOURCE) as source:
        if source.size != (1254, 1254) or source.format != 'PNG':
            raise SystemExit('Invalid approved V3 icon dimensions or format')
        image = source.convert('RGBA')

    def write(path, size):
        path.parent.mkdir(parents=True, exist_ok=True)
        image.resize((size, size), Image.Resampling.LANCZOS).save(path, 'PNG')

    if platform == 'android':
        res = ROOT / 'android/app/src/main/res'
        manifest = ROOT / 'android/app/src/main/AndroidManifest.xml'
        namespace = 'http://schemas.android.com/apk/res/android'
        application = ET.parse(manifest).getroot().find('application')
        if application is None:
            raise SystemExit('Missing Android application element')
        # Use a dedicated resource name, independent of template adaptive icons.
        icon = '@mipmap/exif_date_sync_icon'
        data = manifest.read_text()
        import re
        data, count = re.subn(r'(\bandroid:icon\s*=\s*")[^"]*(")',
                              lambda m: m[1] + icon + m[2], data, count=1)
        if count != 1 or application.get(f'{{{namespace}}}icon') is None:
            raise SystemExit('Cannot locate Android application icon')
        data = re.sub(r'(\bandroid:roundIcon\s*=\s*")[^"]*(")',
                      lambda m: m[1] + icon + m[2], data, count=1)
        for density, size in [('mdpi',48), ('hdpi',72), ('xhdpi',96),
                              ('xxhdpi',144), ('xxxhdpi',192)]:
            write(res / f'mipmap-{density}/exif_date_sync_icon.png', size)
        # Legacy bitmaps alone are shrunk inside a white disk on recent launchers.
        # Keep them for pre-O, and provide a maskable V3 layer for Android 8+.
        write(res / 'drawable-nodpi/exif_date_sync_v3_art.png', 432)
        adaptive = res / 'mipmap-anydpi-v26/exif_date_sync_icon.xml'
        adaptive.parent.mkdir(parents=True, exist_ok=True)
        adaptive.write_text('''<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/exif_date_sync_icon_gold" />
    <foreground><inset android:drawable="@drawable/exif_date_sync_v3_art" android:inset="17%" /></foreground>
</adaptive-icon>
''')
        colors = res / 'values/exif_date_sync_icon_colors.xml'
        colors.parent.mkdir(parents=True, exist_ok=True)
        colors.write_text('<resources><color name="exif_date_sync_icon_gold">#FFB000</color></resources>\n')
        manifest.write_text(data)
    elif platform == 'macos':
        directory = ROOT / 'macos/Runner/Assets.xcassets/AppIcon.appiconset'
        entries = json.loads((directory / 'Contents.json').read_text())['images']
        targets = []
        for entry in entries:
            name = entry.get('filename')
            if not name or entry.get('idiom') != 'mac':
                raise SystemExit('Unexpected macOS app icon template')
            width, height = map(int, entry['size'].split('x'))
            scale = int(entry['scale'].removesuffix('x'))
            if width != height or Path(name).name != name:
                raise SystemExit('Invalid macOS app icon entry')
            targets.append((directory / name, width * scale))
        if {size for _, size in targets} != {16,32,64,128,256,512,1024}:
            raise SystemExit('Unexpected macOS app icon sizes')
        for path, size in targets:
            write(path, size)
    else:
        raise SystemExit('Usage: apply_app_icon.py android|macos')
    print(f'Applied approved V3 icon to {platform}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: apply_app_icon.py android|macos')
    apply(sys.argv[1])
