#!/usr/bin/env python3
"""Make Museeqa's spoken voice clips with Piper TTS.

Reads voice/phrases.json and writes one MP3 per phrase to voice/<lang>/<key>.mp3.

    python3 tools/make_voice.py                 # every phrase, every language
    python3 tools/make_voice.py --only ar       # Arabic only
    python3 tools/make_voice.py do re           # just these keys (both languages)
    python3 tools/make_voice.py --models ~/piper-models --only en welldone
    python3 tools/make_voice.py --rate 22050 --bitrate 40k up down    # smaller clips

Needs: `pip install piper-tts`, ffmpeg (with libmp3lame), and the Piper voice
files (<model>.onnx and <model>.onnx.json) in the models folder. The models
folder is --models, else $MUSEEQA_PIPER_MODELS, else ./piper-models.

Size: --rate and --bitrate set the MP3's sample rate and bit rate (the
defaults, 44100 Hz and 64k, are how the first clips were made). The clips of
the learning journey (loud ... theend in phrases.json) are 22050 Hz at 40k,
and the story lines s1 ... s8 22050 Hz at 32k, which keeps index.html small.
Remake a clip with the options it was made with.

Spelling tips: write the Arabic with full diacritics (tashkeel). For a word
ending in ة at the very end of a phrase, write ـهْ instead (جَمِيلَهْ) so it
is said "jameela" and not "jameelat". One short word on its own can come out
weak: give it a second word (صَوْتٌ قَوِيّ!) or say it twice. A consonant at
the very end can be lost (غَلِيظْ came out as غَلِي): end on a vowel (غَلِيظٌ)
or add a word (نَصْعَدِ الدَّرَجْ). A shadda at the start of a word joins it to
the word before (أَيْنَ رِّي was said "aynar ri"), so use it only on a word
said alone. In English, "Shh" is read as letters: write "Shush". Piper adds a
little randomness, so each run sounds slightly different: remake only the
keys you changed.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

try:  # piper-tts 1.4+ calls the package piper_tts; older versions call it piper
    from piper_tts import PiperVoice, SynthesisConfig
except ImportError as e:
    try:
        from piper import PiperVoice, SynthesisConfig
    except ImportError:
        sys.exit(f"make_voice.py needs Piper: pip install piper-tts\n({e})")

ROOT = Path(__file__).resolve().parent.parent
PHRASES_FILE = ROOT / "voice" / "phrases.json"
HF_BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main"

SENTENCE_GAP = 0.2  # seconds of silence Piper adds between two sentences
MAX_PAUSE = 0.3  # seconds; any longer pause inside a phrase is shortened to this
SILENCE_DB = -45  # quieter than this counts as silence
KEEP_SILENCE = 0.04  # seconds of silence kept before and after the voice
FADE_IN, FADE_OUT = 0.015, 0.04  # seconds; soft edges so clips never click
TARGET_RMS_DB = -20.0  # every clip is made this loud on average...
PEAK_LIMIT_DB = -3.0  # ...and its loudest sample is kept below this (MP3 can add ~1 dB)

MP3_RATES = (8000, 11025, 12000, 16000, 22050, 24000, 32000, 44100, 48000)  # Hz

# Arabic marks: tanween, short vowels and sukun; and shadda (the doubling mark).
HARAKAT = "\u064b\u064c\u064d\u064e\u064f\u0650\u0652"
SHADDA = "\u0651"


def bit_rate(value):
    """An MP3 bit rate as ffmpeg takes it, such as 40k or 64k."""
    if not re.fullmatch(r"[1-9]\d*k?", value):
        raise argparse.ArgumentTypeError(f"a bit rate such as 40k or 64k, not {value!r}")
    return value


def model_urls(name):
    """Hugging Face download links for a voice such as 'ar_JO-kareem-medium'."""
    locale, speaker, quality = name.split("-")
    folder = f"{HF_BASE}/{locale.split('_')[0]}/{locale}/{speaker}/{quality}"
    return [f"{folder}/{name}.onnx", f"{folder}/{name}.onnx.json"]


def prepare_arabic(voice, text):
    """Get Arabic text ready for the kareem voice.

    Our phrases are written with full diacritics (tashkeel), so we read them
    exactly as written. Piper's own automatic diacritiser is only switched on
    for text that has no diacritics at all (it guesses, and sometimes guesses
    the masculine form or the wrong ending).
    The voice was trained on text where shadda comes before the vowel mark,
    so we put it there; otherwise a doubled letter can lose its vowel.
    """
    voice.use_tashkeel = not any(ch in HARAKAT + SHADDA for ch in text)
    return re.sub(f"([{HARAKAT}]){SHADDA}", SHADDA + r"\1", text)


def ffmpeg(*args):
    """Run ffmpeg quietly and return what it printed (its stats go to stderr)."""
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-y", *args],
        capture_output=True, text=True, check=True,
    )
    return result.stderr


def loudness(wav_path):
    """Average (RMS) and peak level of a clip, in dBFS."""
    log = ffmpeg("-i", str(wav_path), "-af", "volumedetect", "-f", "null", "-")
    rms = float(re.search(r"mean_volume: (-?[\d.]+) dB", log).group(1))
    peak = float(re.search(r"max_volume: (-?[\d.]+) dB", log).group(1))
    return rms, peak


def make_clip(voice, length_scale, text, out_path, tmp, rate=44100, bitrate="64k"):
    """Speak one phrase and save it as a tidy, level-matched MP3 (rate in Hz)."""
    raw, trimmed = Path(tmp) / "raw.wav", Path(tmp) / "trimmed.wav"

    # 1. Speak the text with Piper (mono, the voice's own sample rate).
    config = SynthesisConfig(length_scale=length_scale, sentence_silence=SENTENCE_GAP)
    with wave.open(str(raw), "wb") as wav_file:
        voice.synthesize_wav(text, wav_file, syn_config=config)

    # 2. Cut the silence at both ends (keeping a little), shorten long pauses
    #    between sentences, add short fades and convert to the clip's rate.
    #    The end is trimmed by reversing the clip, trimming its start, and
    #    reversing it back.
    trim = (f"silenceremove=start_periods=1:start_threshold={SILENCE_DB}dB"
            f":start_silence={KEEP_SILENCE}")
    pauses = (f"silenceremove=stop_periods=-1:stop_threshold={SILENCE_DB}dB"
              f":stop_silence={MAX_PAUSE}")
    ffmpeg("-i", str(raw), "-af",
           f"{trim},{pauses},areverse,{trim},afade=t=in:d={FADE_OUT},areverse,"
           f"afade=t=in:d={FADE_IN},aresample={rate}:resampler=soxr",
           "-c:a", "pcm_f32le", str(trimmed))

    # 3. Measure, then turn the clip up or down so it averages TARGET_RMS_DB.
    #    If that would push the loudest moment past PEAK_LIMIT_DB, a gentle
    #    limiter holds just those moments down.
    rms, peak = loudness(trimmed)
    gain = TARGET_RMS_DB - rms
    level = f"volume={gain:.2f}dB"
    if peak + gain > PEAK_LIMIT_DB:
        level += (f",alimiter=limit={10 ** (PEAK_LIMIT_DB / 20):.4f}"
                  ":attack=2:release=40:level=0:latency=1")

    # 4. Save as MP3: mono, at the clip's rate and bit rate (44.1 kHz and
    #    64 kb/s unless asked), no tags.
    ffmpeg("-i", str(trimmed), "-af", level, "-ac", "1", "-ar", str(rate),
           "-c:a", "libmp3lame", "-b:a", bitrate, "-map_metadata", "-1",
           "-fflags", "+bitexact", str(out_path))


def main():
    parser = argparse.ArgumentParser(description="Make Museeqa's voice clips with Piper TTS.")
    parser.add_argument("--models", help="folder with the Piper .onnx voice files")
    parser.add_argument("--only", choices=["ar", "en"], help="make one language only")
    parser.add_argument("--rate", type=int, default=44100, choices=MP3_RATES, metavar="HZ",
                        help="sample rate of the MP3s in Hz (default 44100)")
    parser.add_argument("--bitrate", type=bit_rate, default="64k",
                        help="bit rate of the MP3s, such as 40k (default 64k)")
    parser.add_argument("keys", nargs="*", help="phrase keys to (re)make; default: all")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("make_voice.py needs ffmpeg (with MP3 support). On a Mac: brew install ffmpeg")

    models = Path(args.models or os.environ.get("MUSEEQA_PIPER_MODELS") or "piper-models")
    data = json.loads(PHRASES_FILE.read_text(encoding="utf-8"))
    langs = [args.only] if args.only else list(data)

    unknown = [k for k in args.keys if not any(k in data[lang]["phrases"] for lang in langs)]
    if unknown:
        sys.exit(f"Unknown phrase key(s): {', '.join(unknown)}")

    # Stop early, with download links, if a voice model is missing.
    missing = [data[lang]["model"] for lang in langs
               if not (models / f"{data[lang]['model']}.onnx").exists()
               or not (models / f"{data[lang]['model']}.onnx.json").exists()]
    if missing:
        print(f"Missing Piper voice files in {models.resolve()}. Download them with:", file=sys.stderr)
        print(f"  mkdir -p {models}", file=sys.stderr)
        for name in missing:
            for url in model_urls(name):
                print(f"  curl -L -o {models / Path(url).name} {url}", file=sys.stderr)
        sys.exit(1)

    for lang in langs:
        settings = data[lang]
        voice = PiperVoice.load(models / f"{settings['model']}.onnx")
        out_dir = ROOT / "voice" / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        for key, text in settings["phrases"].items():
            if args.keys and key not in args.keys:
                continue
            if lang == "ar":
                text = prepare_arabic(voice, text)
            out_path = out_dir / f"{key}.mp3"
            with tempfile.TemporaryDirectory() as tmp:
                make_clip(voice, settings["length_scale"], text, out_path, tmp,
                          rate=args.rate, bitrate=args.bitrate)
            print(f"{lang}/{key}.mp3  {text}")


if __name__ == "__main__":
    main()
