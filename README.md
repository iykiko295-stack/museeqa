# موسيقى · Museeqa

A calm first music app for a 3‑year‑old. She taps seven big coloured xylophone bars and hears
**Do Re Mi Fa Sol La Si** (دو ري مي فا صول لا سي). A little bird teaches her the notes a few at a
time, and a gentle game asks her to find the note the bird sings. The app works in Arabic and
English, on screen and spoken.

It is built the same way as **Horoofi** and **Alwani**: one `index.html` file with plain HTML, CSS and
JavaScript. There is no framework, no build step and no internet needed. The voice clips and the
font are inside that file. Alwani's `sw.js`, `manifest.webmanifest` and icons are copied over, so it
can be added to a tablet's home screen and opened offline.

## Run it

- **Quickest:** open `index.html` in a browser.
- **On the tablet, like Alwani:** put the files in a GitHub repository and turn on GitHub Pages
  (Settings → Pages → Deploy from a branch → `main`, folder `/`). Open the address on the iPad in
  Safari, then Share → **Add to Home Screen**. Open it once from the new Home Screen icon while the
  iPad is online and wait a few seconds; after that the icon opens without internet. (The icon keeps
  its own copy and its own progress, separate from Safari.) On a slow connection it opens the saved
  copy after 3 seconds.
- **Testing on a computer with the offline part working:** the service worker only runs over http,
  so start a small server in this folder:

  ```bash
  python3 -m http.server 8000
  ```

  Then open <http://localhost:8000>.

Sound starts after the first tap, because browsers require that. The app asks Safari to treat it as
music playback, so on recent iPadOS versions it plays even when the iPad is set to silent.

## What is where

| File | What it is |
|---|---|
| `index.html` | The whole app. The parts you are likely to edit are at the top of the main `<script>`: `NOTES`, `STEPS`, `TEXT`, then `GAMES` further down. |
| `sw.js` | Keeps the app on the device for offline use (copied from Alwani). |
| `manifest.webmanifest`, `icon-*.png` | Home‑screen name and icons. |
| `voice/phrases.json` | The words the voice says, in both languages. |
| `voice/ar/*.mp3`, `voice/en/*.mp3` | The voice clips (the source files that get embedded). |
| `tools/make_voice.py` | Makes the clips again from `phrases.json` with Piper (a free text‑to‑speech program). |
| `tools/embed_voice.py` | Copies the clips from `voice/` into `index.html`. |

## The screens

1. **Home**: one big start button and the language switch (عربي / English).
2. **The path**: round stepping stones, one per step. The bird sits on the step she is on. Done
   steps get a gold star, and locked steps are grey with a padlock. The big card at the side opens
   free play.
3. **Free play**: all seven bars. Each tap plays the note, shows a little ripple and a floating note,
   and the bird says the note's name. When she taps quickly, the name waits until she pauses, so
   only the last bar is named. She can also slide a finger along the bars; the bar she stops on is
   named.
4. **A step**: the bird first plays and names the new notes, then sings one note per round. She taps
   the matching bar; an answer counts as soon as she has heard the note, even while the bird is
   still talking. A right answer gets a soft happy chime, a little burst of colour and a kind word.
   A wrong answer only makes the bird tilt its head and sing the note again (if she finds the right
   bar meanwhile, that counts). There is no buzzer, no cross and nothing to lose. After two wrong
   tries the right bar glows gently. If she does nothing for a while, the bird sings again, twice at
   most; then the right bar just glows and the bird waits (tap the bird to hear the note again).
   After a few right answers (5 or 6) a "well done" card appears.
5. **Grown‑ups area**: press and **hold** the gear button for about 1.5 seconds (a short tap only
   shows a hint). There you can change the language, turn sound on or off, pick soft or normal
   volume, turn talking on or off, see which steps are done (and how many times), open any step,
   and clear progress.

Each note keeps its colour everywhere: Do red, Re orange, Mi yellow, Fa green, Sol light blue,
La dark blue, Si purple. Low notes are on the left and high notes on the right in both languages,
because a real instrument is laid out that way. Long bars are low and short bars are high.

## Add or change a learning step

The steps are plain data in `index.html`: search for `const STEPS`. Each line is one stone on the
path, in order:

```js
{ id: 'fa-sol', game: 'find-note', notes: ['do', 're', 'mi', 'fa', 'sol'], new: ['fa', 'sol'], choices: 2, rounds: 5 },
```

| Field | Meaning |
|---|---|
| `id` | A short unique name. Progress is saved under it, so don't rename a step she has already done. |
| `game` | Which game this step uses. Today there is `find-note`. |
| `notes` | The notes in this step (`do re mi fa sol la si`). |
| `new` | The notes that are new here. The bird introduces them first and asks them a bit more often. Use `[]` (or leave it out) for a practice step. |
| `choices` | How many bars she picks from in each round (2 or 3). If left out: 2. |
| `rounds` | How many right answers before "well done". Keep it short: 4 to 6. If left out: 5. |

To add a step, add a line where you want it on the path. The path re‑draws itself for any number
of steps. Each step opens when the one before it is done, and grown‑ups can open any step. The
bird never asks the same note twice in a row (in a two‑note step, never three times in a row). If a
step names a game that does not exist, or two steps share an id, the browser console says so.

Example: an easy two‑note warm‑up before everything else:

```js
{ id: 'do-sol', game: 'find-note', notes: ['do', 'sol'], new: ['do', 'sol'], choices: 2, rounds: 4 },
```

## Add a new kind of game (high/low, loud/quiet, short/long …)

Games live in `const GAMES`. A game makes one round at a time:

```js
round(step, past) → { answer, options, play?, say? }
```

`past` holds the answers of the rounds so far in this step, oldest first.

- `answer`: the bar that is right.
- `options`: the bars shown this round.
- `play()` (optional): makes its own sound for the question. If it is missing, the app plays the
  answer's note.
- `say` (optional): the voice clips to say after the sound. If it is missing, the app says the
  answer's name. `say: []` says nothing, so she has to listen.

She may answer as soon as the question has sounded. If `play()` makes more than one sound, let it
return its length in seconds; the bars count after that.

For example, a "listen only" game, where the bird does not say the name, is a few lines:

```js
'by-ear': {
  round(step, past) {
    const r = GAMES['find-note'].round(step, past);
    return { ...r, say: [] };          // play the note, say nothing
  }
},
```

Then use `game: 'by-ear'` in a step.

A "which is higher?" step cannot simply reuse the note bars: the bars are always drawn low to high
(long to short, left to right), so the right answer would always be the right‑hand bar. Like
loud/quiet and short/long, it needs its own kind of button on the step screen, which is a small
change in `setBars` / `onGameBar`, not only in the data. In its `play()`, play the two sounds one
after the other with a delay and return how long that takes, for example
`play() { Sound.note(a); Sound.note(b, { when: .7 }); return .9; }` (without `when` they sound at
the same moment), and return `say: []` so the bird does not say the answer.

New words on screen go in `TEXT` (both `ar` and `en`). New spoken words go in
`voice/phrases.json` (see below).

## The voice

The spoken words were made with **Piper**, a free text‑to‑speech program that runs offline. The
voices are "kareem" (Arabic, Jordanian, male) and "jenny_dioco" (English, British, female). Piper
has no female Arabic voice, so the Arabic is male. The Arabic always talks to her in the feminine
(اسمعي، دورك، أحسنتِ), the way Alwani does.

Credits and licences:
- **English voice:** "Jenny (Dioco)", made with Piper. Its dataset licence allows any use. It asks
  for credit when software speaks on demand, but not for ready‑made clips like these. The credit is
  given here anyway.
- **Arabic voice:** "kareem" (`ar_JO-kareem-medium`) from the Piper voices collection. That
  collection is MIT, but the Arabic recordings it was trained on state no licence. That is fine for
  a family app. If Museeqa is ever published more widely, replacing these clips with your own
  recordings (below) removes the doubt.

**To use your own voice (recommended if you can):** record each phrase as a short MP3 and save it
over the file with the same name, for example `voice/ar/welldone.mp3`. Then run:

```bash
python3 tools/embed_voice.py
```

A clip that is missing is simply not said.

To make the Piper clips again, or add a phrase, edit `voice/phrases.json`. You need Piper and
ffmpeg (with MP3 support). On a Mac:

```bash
pip install piper-tts
```

```bash
brew install ffmpeg
```

Then:

```bash
python3 tools/make_voice.py --models /path/to/piper-models
```

If the voice files are not in that folder yet, the script prints the commands that download them.
To remake only some clips, name them, for example `--only ar yes1 welldone`. Piper sounds a little
different on every run, so remake only what you changed, and listen before you keep it.


```bash
python3 tools/embed_voice.py
```

The note names in English are spelled the way they sound (Doh, Ray, Me …) so the voice says them
like the song. The Arabic is written with full vowel marks, because Piper needs them to pronounce
the words correctly. A few spellings are there on purpose: a shadda on رِّي and رَّائِع makes the r
heard; "الْآنَ دَوْرُكِ" is clearer than "دَوْرُكِ" alone; أَحْسَنْتِ is never a sentence on its own
(it came out garbled), so it is "نَعَمْ، أَحْسَنْتِ!"; and a final ـهْ (جَمِيلَهْ) is said "jameela".

Clip names the app uses: the seven note ids, plus `listen`, `again`, `yourturn`, `yes1`,
`yes2`, `yes3`, `welldone`, `letsplay`, `newnotes`.

## The sound

No sound files are used for the music. Each bar is made by the browser (Web Audio) as a soft
wooden xylophone (marimba‑like) tone with a little room echo. A gentle compressor keeps many taps
at once from getting loud. All notes are in one octave, middle C to B (C4–B4), and are exactly in tune: equal
temperament with A = 440, checked to within a quarter of a cent. `DO_HZ` at the top of the data
moves the whole octave. The "soft" volume, the default, is quiet on purpose.

## After changing files

- `index.html`: nothing else to do. Tablets fetch the newest version the next time they are online.
- Any other file (`sw.js`, icons, manifest): change `CACHE` in `sw.js` (`museeqa-v2`, `v3` …) so
  tablets fetch it again.

Progress and settings are saved on the device only (`localStorage`, key `museeqa.v1`). Nothing is
sent anywhere. There are no links out of the app, no purchases and no adverts.
