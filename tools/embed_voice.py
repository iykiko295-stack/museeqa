#!/usr/bin/env python3
"""Put the voice clips into index.html, so the app stays one file that works offline.

Every MP3 in voice/<language>/ becomes one clip named "<language>.<file name>",
for example voice/ar/do.mp3 -> "ar.do". The app looks clips up by those names.

    python3 tools/embed_voice.py
    python3 tools/embed_voice.py --page /path/to/a/copy/index.html   # another page

To use your own voice: record a clip (short, mono, MP3), save it over the file with
the same name (for example voice/ar/welldone.mp3), and run this script again.
A clip that is missing is simply not said.
"""
import argparse
import base64
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'index.html'
VOICE_DIR = ROOT / 'voice'


def main():
    parser = argparse.ArgumentParser(description='Put the voice clips into index.html.')
    parser.add_argument('--page', type=pathlib.Path, default=PAGE,
                        help="the page to write the clips into (default: the repo's index.html)")
    page_path = parser.parse_args().page

    clips = {}
    for lang_dir in sorted(p for p in VOICE_DIR.iterdir() if p.is_dir()):
        for mp3 in sorted(lang_dir.glob('*.mp3')):
            clips[f'{lang_dir.name}.{mp3.stem}'] = base64.b64encode(mp3.read_bytes()).decode('ascii')
    if not clips:
        sys.exit(f'No MP3 files found under {VOICE_DIR}')

    page = page_path.read_text(encoding='utf-8')
    line = 'const VOICE = ' + json.dumps(clips, separators=(',', ':')) + ';'
    new, count = re.subn(r'^const VOICE = .*;$', lambda m: line, page, flags=re.M)
    if count != 1:
        sys.exit(f'Could not find the single line "const VOICE = ...;" in {page_path}')
    page_path.write_text(new, encoding='utf-8')

    size = sum(len(v) for v in clips.values())
    by_lang = {}
    for key in clips:
        by_lang.setdefault(key.split('.')[0], []).append(key.split('.', 1)[1])
    for lang, keys in by_lang.items():
        print(f'{lang}: {len(keys)} clips ({", ".join(keys)})')
    print(f'{len(clips)} clips, {size // 1024} KB embedded in {page_path.name}')


if __name__ == '__main__':
    main()
