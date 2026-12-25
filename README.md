# موسيقى · Museeqa

A calm first music app for a 3‑year‑old. She taps seven big coloured xylophone bars and hears
**Do Re Mi Fa Sol La Si** (دو ري مي فا صول لا سي). A little bird leads her along a path of 20
stepping stones in four stages. It teaches her the notes a few at a time, and short games ask her to
find the note the bird sings, climb the note stairs, hear loud and quiet, low and high, slow and
fast, find a note from its name alone or from its sound alone, and finish a song she knows. Four
Garden games stand on the path too: Hide and Seek by ear, Paint a Tune, Garden Band and a Sound
Story. Four short songs let her listen and then play along, with the bars lighting up, or play them
with one finger on a big star. There is also a "which song is hiding?" game, a big drum that says
"dum" and "tek", and a calm goodnight in which the notes fall asleep one by one. The app works in
Arabic and English, on screen and spoken.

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
| `index.html` | The whole app. The parts you are likely to edit are plain data near the top: `NOTES`, `STEPS`, `STAGES`, `SONGS` and `TEXT`. `GAMES` (the kinds of learning step) and `ACTS` (the Garden games) are further down. The file is divided into marked regions (`@part:` … `@end:`), one for each part of the app. |
| `sw.js` | Keeps the app on the device for offline use (started from Alwani's; see **After changing files**). |
| `manifest.webmanifest`, `icon-*.png` | Home‑screen name and icons. |
| `voice/phrases.json` | The words the voice says, in both languages. |
| `voice/ar/*.mp3`, `voice/en/*.mp3` | The voice clips, 51 in each language (the source files that get embedded). |
| `tools/make_voice.py` | Makes the clips again from `phrases.json` with Piper (a free text‑to‑speech program). |
| `tools/embed_voice.py` | Copies the clips from `voice/` into `index.html`. |
| `tools/merge_parts.py` | Copies one part's marked regions from a working copy of `index.html` into the app, after checking that the copy changed nothing outside them (`--list` lists the regions). |

## The screens

1. **Home**: one big start button and the language switch (عربي / English).
2. **The path**: round stepping stones, one per step, one stage at a time (see **The journey**
   below). Each stone shows its number and a small picture of its kind. The bird sits on the stone
   she is on. Done stones get a gold star, and locked stones are grey with a padlock; a tap on a
   locked stone gives a soft knock, and the bird's stone hops to show where to go. The big
   xylophone card at the side opens free play. The other cards appear as she is given them: a blue
   card with two music notes opens the songs (below the xylophone card when the iPad is on its
   side, next to it when it is upright), an orange drum opens **the drum**, a sleepy moon on a dark
   blue card opens **Goodnight**, and a hedge with a flower and Kitty's ears peeping over opens **the
   Garden**. When the iPad is on its side, the Garden, drum and goodnight cards sit one above the
   other at the far end of the path, after the stones; when it is upright, all the cards share the
   top row. Grown‑ups can hide the songs, drum and goodnight cards, and each Garden game.
3. **Free play**: all seven bars. Each tap plays the note, shows a little ripple and a floating note,
   and the bird says the note's name. When she taps quickly, the name waits until she pauses, so
   only the last bar is named. She can also slide a finger along the bars; the bar she stops on is
   named.
4. **A step**: the bird first plays and names the new notes, then asks one question per round. In a
   find‑the‑note step it sings one note and she taps the matching bar; an answer counts as soon as
   she has heard the note, even while the bird is still talking. (The other kinds are in **The
   journey**.) A right answer gets a soft happy chime, a little burst of colour and a kind word. A
   wrong answer only makes the bird tilt its head and ask again (if she finds the right answer
   meanwhile, that counts). There is no buzzer, no cross and nothing to lose. After two wrong tries
   the right answer glows gently. If she does nothing for a while, the bird asks again, twice at
   most (the second time the right answer glows); then it waits (tap the bird to hear the question
   again). A dot at the top fills for each right answer. After a few (3 to 6) a "well done" card
   appears and plays a little tune of the step's notes (a happy chime for a stone with no notes).
   Its big button shows the next stone's picture and goes on to it. When a present or a new flower
   is waiting, the big button shows that instead and goes to the path, and when every stone is done
   there is no big button. The small buttons play the step again and go to the path.
5. **Songs**: one big picture card for each song she has been given (a star, a lamb, a bun, a
   bell), with the song's name in small letters underneath for the grown‑up, and after them, once
   she has it, a purple card with a present and a question mark: **Which song?** (screen 7). A new
   card pops in once with a few sparkles; until she has seen it, a small gold star sits on the
   Songs card on the path. The back arrow returns to the path; the little xylophone button at
   the other side goes straight to free play.
6. **A song**: the whole xylophone, the song's picture at the top, and three big picture buttons: the
   **bird** (listen), the **mallet** (play along) and the **star** (one finger).
   - **Listen** starts by itself when the song opens. The bird says "listen", then plays the song,
     slowly; each bar lights up as its note sounds. If she taps a bar meanwhile, it joins in
     softly, without talking over the music.
   - A short celebration follows (the song's picture pops up with a little burst of colour), the
     bird says "your turn", and **play along** begins. The bar whose turn it is glows and waits.
     Every tap plays that note and the next bar lights up. The bird says the note's name after
     the tap (when she taps quickly, only when she pauses). Several fingers at once count as one
     tap. There is no buzzer, no score, no timer and nothing to get wrong.
   - At the end: the last name, the happy chime, the picture and "well done". Then the xylophone
     rests: every bar plays its own note and name, and the mallet button breathes gently to invite
     another go. Tap the bird to hear the song again.
   - **One finger** (the star button): the xylophone makes way for one big star. Each tap plays
     the next note of the song, so the song goes at her speed and waits when she stops. That is
     how she feels the rhythm of a tune she knows. The star takes the colour of the note that
     comes next and sings with a little ripple. No names are said during the tune; at the end come
     the picture, the happy chime and "well done", and the star is ready to play the song again
     from the start. Tap the bird and it sings the song on the star. Her choice stays for the
     next song, until she taps the mallet, which brings the xylophone back.
   - If the iPad hides the app, or pauses the sound (Siri, an alarm, a call), while a song is playing,
     the song stops and the xylophone rests (or the star waits). Tap the bird to hear it again.
7. **Which song is hiding?** Two song pictures, for example the star and the lamb. The bird asks
   "which song is this?" and sings the start of one of the songs (its first phrase or two, about
   five seconds). She taps a picture:
   - **The right one:** a kind "yes", and the picture plays the whole song, its ring lighting up in
     each note's colour. Then the next song hides.
   - **The other one:** it plays its own start, so she hears that it is different. Then the bird
     says "listen again" and sings the hidden start again. The right picture always wins, even
     while the other one is still playing.

   Each song she has been given hides once in a set. At the end all the pictures come together with
   "well done"; tap the bird for another set. If she does nothing, the bird sings the start again
   after a while, twice at most, and then waits (tap the bird to hear it). Mary Had a Little Lamb
   and Hot Cross Buns both start Mi Re Do, so at first they are never the two pictures together.
   Once she has found twice as many songs as the game has (two whole sets: 8 with all four songs),
   any two songs can be paired. Clearing progress starts this count again. This is a listening
   game, so its card is shown only while the sound is on (and only once she has two songs). If the
   iPad hides the app, the music stops. When she is back, the bird asks again, or waits for her if
   she has already heard the start. (If the iPad keeps the sound paused, the bird asks after her
   first tap.)
8. **The drum**: one big drum, seen from above, fills the screen. Tapping the middle gives a deep
   **"dum"** and tapping the edge a light **"tek"**: the two basic sounds of Arabic drumming on a
   darbuka. The word floats up from her finger, and the bird says it softly just after (when she
   drums quickly, only the last one, once she pauses). A slap with the whole hand counts as one
   hit.
9. **Goodnight, notes**: a calm ending. The seven notes lie in little beds, Do low on the left up
   to Si high on the right, like the xylophone. A soft voice says it is bedtime, and Si yawns. She taps
   it: it sings its name softly and falls asleep, the room gets a little darker, and the next note
   down yawns, from Si to Do. (Going down sounds like an ending, and Do sounds finished.) If she
   taps another note, it hums (softly, if it is already asleep), and the sleepy one yawns again.
   When Do is asleep the stars come out, a soft lullaby ends on Do, and a soft voice says
   "goodnight". Tap the moon to hear the lullaby again. If she does nothing, the sleepy note yawns
   again after a while, three times at most. If the iPad hides the app, nothing plays while it is
   away: a note that was falling asleep is asleep when she is back, and the next one is sleepy
   (after Do, the room is dark and starry, without the lullaby; tap the moon to hear it).
10. **The Garden**: a big tile for each Garden game she has finished once (and that is shown), each
    on its own soft colour. A game she has not opened yet has a gold ring that breathes gently. A
    tile opens its game, and the game's back arrow returns to the Garden; the Garden's back arrow
    returns to the path. (A game opened from its stone on the path goes back to the path.)
11. **Grown‑ups area**: hold the gear button on Home or on the path (see **The grown‑ups area**
    below).

Each note keeps its colour everywhere: Do red, Re orange, Mi yellow, Fa green, Sol light blue,
La dark blue, Si purple. Low notes are on the left and high notes on the right in both languages,
because a real instrument is laid out that way. Long bars are low and short bars are high. The
stairs climb from left to right too, and on the picture cards Bear, Frog and Tortoise are on the
left, Mouse, Bird and Rabbit on the right.

## The journey

The path has 20 stones in four stages. It shows one stage at a time, the stage of the bird's
stone, on a panel in that stage's soft colour. Each stone opens when the one before it is done (or
skipped by a grown‑up).

| Stone | Stage | What it is |
|---|---|---|
| 1 | 1 · Do Re Mi | Find the note: Do Re Mi, all new, from two bars |
| 2 | | The stairs: Do Re Mi |
| 3 | | Loud or quiet? (Bear and Mouse) |
| 4 | | **Hide and Seek** |
| 5 | | Find the note: Do Re Mi, from three bars |
| 6 | 2 · Fa Sol | Find the note: Do to Sol, Fa and Sol new, from two bars |
| 7 | | Where is it? Do Re Mi |
| 8 | | Low or high? (Frog and Bird) |
| 9 | | **Paint a Tune** |
| 10 | | Find the note: Do to Sol, from three bars |
| 11 | 3 · La Si | Find the note: all seven, La and Si new, from two bars |
| 12 | | The stairs: all seven, up to high Do |
| 13 | | Finish the song: Hot Cross Buns and Mary |
| 14 | | **Garden Band** |
| 15 | | Find the note: all seven, from three bars |
| 16 | 4 · All the notes | Slow or fast? (Tortoise and Rabbit) |
| 17 | | **Sound Story** |
| 18 | | Which of two? All seven, by ear |
| 19 | | Where is it? All seven, from three bars (two at first) |
| 20 | | Finish the song: Twinkle, Frère Jacques and Mary |

What each kind of stone does:

| Kind (`game`) | What happens |
|---|---|
| Find the note (`find-note`) | The bird sings a note and she taps the matching bar; then the bird says its name. |
| The stairs (`stairs`) | The notes stand as stairs, low on the left. The bird hops up them ("Up we go!"), and each stair plays and is named. Then she climbs up, down and up again by tapping the stair that glows; each one plays and is named, and a climb ends with a quick run over all the stairs. |
| Two cards (`contrast`) | Two characters: Bear and Mouse (loud or quiet), Frog and Bird (low or high), Tortoise and Rabbit (slow or fast). First each one plays its way and says its word ("Loud!", "Quiet!"). Then the bird plays one way, and she taps the character it belongs to. If she taps the other one, it plays its own way softly and says its word. |
| Where is it? (`where`) | First every bar plays and is named, low to high. Then the bird says only a name ("Where is Mi?"), and she finds the bar. A wrong bar says its own name. |
| Finish the song (`finish`) | "Finish the song!" A phrase of a song she knows plays and stops before its last note, and she plays that note on one of two bars. Then the song's picture pops up and the note is named. |
| Which of two? (`ear`) | Two bars far apart: the low one plays ("Low!"), then the high one ("High!"). Then one of them plays with no name; she finds it, and then hears its name. |
| Garden game (`seek`, `paint`, `band`, `story`) | A game of its own (see **The Garden games**). |

A kind she has never finished starts with "A new game!", and in its first round the right answer
glows from the start (find‑the‑note stones play as they always have). The stairs, two‑card, where
and which‑of‑two stones start every visit with the bird's little show; on the stairs and on a
where stone, a tap on the bird skips it. Until she has finished a finish stone, it first plays its
first phrase whole. On the stairs, if she waits 9 seconds (twice a climb at most), taps three other
stairs, or taps the bird, the glowing stair plays its note, says its name and pulses.

**A stage turns into a flower.** When every stone of a stage is done or skipped, the path folds that
stage the next time she comes to it: the stones shrink into the first place, where a flower in the
stage's note colours grows, the colour behind the stones changes, and the new stage's stones pop in
one by one. A tap on a stone during the fold shows the new stage at once. (With reduced motion the
new stage is simply there, with the happy chime.) The flowers stand in a little flower bed at the
start of her stage. A tap on a flower shows that stage again, so she can play its stones again. A
closed bud in her own stage's colours then stands at the start, with the bird on it; a tap on the
bud brings her stage back (and so does going Home).

**One new thing at a time.** Each visit to the path brings at most one new thing, and none on the
visit when a stage turns into its flower. The songs, the drum and Goodnight come as **presents**: a
pink box with a gold bow stands in the card's place, with a gold ring breathing around it. When she
taps it, the lid flips off with sparkles, the card's picture rises out of the box, the bird says "A
new game!", and it opens. A present she does not open waits for her. The other new things are
simply there: a new song (or **Which song?**) brings the gold star to the Songs card, and the Garden
card pops in once and keeps a breathing gold ring until she has opened the Garden page. After a
step, the well‑done card leads her to a present or a new flower when one is waiting.

After **Clear progress** they come in this order (a new install already has the songs, Which song?,
the drum and Goodnight: see **Her progress and the one‑time update**):

| What comes | Ready after |
|---|---|
| The songs, as a present with the first song whose notes she has met inside (Hot Cross Buns) | stone 1, once she has met all the notes of a song |
| The drum, as a present | stone 2, the Do Re Mi stairs |
| The Garden card | her first Garden game (Hide and Seek, stone 4) |
| Mary Had a Little Lamb | stone 6, once she has met Sol |
| Twinkle, Twinkle and Frère Jacques | stone 11, once she has met La |
| Goodnight, as a present | stone 12, the stairs of all seven |
| **Which song?** | her third song (while the sound is on) |

The notes she has met are the notes of every stone she has passed (done or skipped). When two
things are ready at once they come on two visits, in this order: the songs, the drum, the Garden,
Goodnight, each song (Twinkle, Mary, Hot Cross Buns, Frère Jacques), Which song?. A card the
grown‑ups have hidden comes once it is shown again.

**Welcome back.** The first time the path shows after the app starts, when nothing new is waiting,
no stage is folding and the sound is on, the bird greets her after a moment: in stages 1 to 3 it
sings her stage's new notes (Do Re Mi, Fa Sol or La Si), each with its name; in stage 4 it plays
Do Mi Sol and high Do. Any touch on the path stops it.

**When the app goes to the background** in the middle of a stone (the Home button, a call, the iPad
locking), the stone waits. When she is back, the bird says again what she missed: "A new game!",
the new notes, "Your turn!" or the question. An iPad may keep the sound paused until her next touch,
and the stone waits for that too, so nothing is said while it cannot be heard.

## The Garden games

Four stones are Garden games (stones 4, 9, 14 and 17): open play, with no score and no end. Each has
its own screen, with the back arrow and the bird at the top. Until she has finished a game once, it
starts with "A new game!"; in Hide and Seek, Paint a Tune and Garden Band the bird then shows how it
goes (a touch stops the show; the second tap of a double tap that opened the game does not, and
does nothing else either). When she has played enough in a visit, the game gives a soft "done":
the bird at the top hops, a few sparkles fly and the happy chime sounds. The first time, its stone
gets its star. She can go on playing as long as she likes, and the game then waits for her in the
Garden.

**Hide and Seek by Ear** ("Hide and Seek", أين القطة؟, stone 4). Kitty hides behind one of the
bushes while leaves come down over the garden. While a finger touches the garden, Kitty hums her
note: quiet and muffled far away, louder and clearer as the finger gets near, with a purr when it
is very close (with headphones, the hum also comes from her side). The screen shows only a small
dot under the finger, never how near it is. She is found when a finger stays on her bush for a
moment, or lifts there: her note plays, she peeps out with a collar in the note's colour, a bubble
shows the note friend and its name, and the bird says the name and "You found Kitty!". A set is
three hides, each a different note she knows. It starts with Kitty's hello hum and "Where is Kitty?
Listen!". If nobody touches the garden, Kitty calls "mm‑mm" every 8 seconds, three times at most a
hide; tap the bird to make her call. The longer a search takes, the more help comes: after 20 and
40 seconds a finger can be a little further away, after 25 seconds her bush rustles, after 45 her
tail pokes out, and after 70 her ears. At the end of a set Kitty walks to the middle, curls up and
purrs, and the bird says "Well done!" (the first set of a visit is the soft done). A touch on the
garden or on the bird starts another set. There are 6 bushes until she has finished a set on two
visits, then 12. With the sound off there are no calls and no late hints: a ring under the finger
grows and turns gold as it gets near, and her bush shakes every 3 seconds.

**Paint a Tune** (ارسم لحنًا, stone 9). Coloured lanes run across the screen, one for each note she
knows of Do Re Mi Sol La (3 to 5 lanes, Do at the bottom; never Fa or Si, so every scribble sounds
pleasant), with the note friends at the left edge. She draws a line with one finger, and each lane
plays its note softly as the line crosses into it. When she lifts her finger (from a line at least
60 px long), the bird flies along the line and sings it: high where the line is high, low where it
is low, one note for about every 70 px of line (2 to 24 notes, 0.3 seconds apart). Where it lands,
it says the last note's name. A tap on a lane plays its note and says its name. A new line makes
the old one fade, and a new touch stops a flight. Each visit opens with the bird flying its own wave
(Do Mi Sol Mi Do, or Do Re Mi Re Do before she knows Sol); until she has finished the game once, it
says "A new game!" before the wave and "Draw a line, and the bird will sing it!" after it. Tap the
bird to hear her last line again; after 12 seconds with no touch it does that once by itself. The
soft done comes the second time one of her lines flies. With the sound or talking off, the note
friend and its name show in a bubble; with reduced motion the bird does not fly, and dots light up
along the line instead.

**Garden Band** (فرقة الحديقة, stone 14). Four sleeping animals stand in a row (two by two on an
upright screen), the same way round in both languages: Bear with a darbuka, Frog with an oud, Kitty
with a hand bell and the songbird with a nay (a reed flute). A tap wakes an animal. It joins in at
once, in time, and plays its own part at 96 beats a minute: the drum plays maqsum (dum tek – tek dum
– tek –), the oud a low Do and Sol (with a Mi that leads back to Do), the bell high Do and Sol, and
the flute the song she knows best (Twinkle once she knows La, Mary once she knows Sol, otherwise Hot
Cross Buns). Another tap puts it back to sleep with a soft "mm‑mm"; a slap with the whole hand counts
as one tap. Tap the bird and it wakes the next sleeping animal. The first time in a visit that all
four are awake, sparkles fly; having woken all four is the soft done. Each visit opens with "The
animals are asleep. Let's wake them up!"; until she has finished the game once, the bird says "A new
game!" first, then flies down to the Bear and wakes it. No voice ever plays over the band. After 3
minutes with no touch they fall asleep one a bar, the flute first and the drum last. The little
xylophone at the top shows the flute's notes. With the sound off they still play in time, silently;
with reduced motion the animals keep still, and a dot under each awake animal lights on its notes.

**Sound Story** (قصة بالأصوات, stone 17). A short picture book that the voice reads aloud, the same
story every time. Each page waits for her taps, and each tap makes one sound, so she sets the pace:
Big Bear's loud steps (5 taps); his quiet steps while Little Mouse sleeps (4); the rain falling
slowly (6) and then fast (10); the bird singing high in the tree (5) and the frog singing low in the
pond (5); a rainbow with one grey arc for each note she knows, which take their colours from the
outside in, each with its note (the one she stops on says its name softly); and a sleepy Big Bear
who yawns twice, hears a lullaby and falls asleep. Then comes "The end!" (the soft done), and the
bird invites her to read it again. Her taps count even while the line is read (a little quieter
then). Once her taps are made and the line is read, the page turns by itself, sliding in from the
left in Arabic and from the right in English. If she does not tap, a finger shows one tap 1.5
seconds after the line (on the first page almost at once, until she has finished the story once);
after 9 seconds the line is read again, and after 18 the picture wiggles. Tap the bird to hear the
line again. The words show on the page only when they cannot be heard (sound or talking off, or a
clip missing).

**Their switches.** Each game has a row in the grown‑ups area with an **Open** button and a
**Shown / Hidden** switch. A hidden game leaves the path (the stones on either side join up) and the
Garden, and its row says "Hidden". Shown again, it is back in its place; if she has not played it
yet, the bird goes back to it.

## The grown‑ups area

Press and **hold** the gear button (on Home and on the path) for about 1.5 seconds (a short tap only
shows a hint). Opening it stops anything the bird was saying or playing, and a present that was
being unwrapped waits on its card until the area is closed. From top to bottom:

- **Language**, **sound** on or off, **soft** or **normal** volume, **talking** on or off, **songs**
  on or off (off hides the Songs card), how **playing along** works (shown while the songs are on),
  and the **drum** and **goodnight** cards shown or hidden. Playing along:
  - **Any bar** (the default, best for the youngest): whichever bar she taps, the song plays its
    next note and moves on, so she always makes the tune.
  - **Lit bar only**: the song waits for the glowing bar. Other bars are welcome too; they play
    their own note softly and say its name, and the song carries on when she taps the lit one.
- **Garden games**: a row for each game with its picture, its name, where she is with it ("She has
  it", "After step 4" and so on, or "Hidden"), an **Open** button that opens it at once, a line on
  what it does, and its **Shown / Hidden** switch.
- **What she knows**: the seven note friends (the ones she has met in colour, the others grey),
  "She knows: Do · Re · Mi …", and "Sounds: loud and quiet · low and high · slow and fast", with a
  star by each one she has done.
- **Learning steps**, grouped by stage ("Stage 1 · Do Re Mi" …). Each row shows the stone's number
  and picture, its name (its notes, the game's name, or "Loud or quiet?" and so on), for most stones
  a short line on what she does there (with how many bars she chooses from), and where she is:
  ★ Done (with ×2, ×3 … when she has done it more than once), Next, Skipped or Not open yet.
  **Open** plays any stone now. **Skip** counts a stone as passed without playing it (she can still
  play it): the stone after it opens, and if it was the bird's stone, the bird moves on. **Undo**
  takes a skip back. Under the Next row is a tip for playing it together.
- **Open everything now**, then **Yes, open**: every step, card, song and Garden game opens at once;
  the bird stays on her next step, and no presents come while it is on. **Undo** closes them again,
  and a present she had not opened then waits on the path again.
- **Clear progress and start again**, then **Yes, clear**: every star and skip goes, and so do the
  cards and songs she was given; the Which song? count starts again. The settings stay. The note
  under it says: "The app cannot tell a new install from an old one, so the older cards stay after
  the update. After clearing, the cards arrive as presents, one at a time."
- At the bottom: "Progress and settings are saved on this device only."

After a skip or a switch, the path shows the bird's stage at once, without the flower fold (the fold
is for a stage she finishes herself).

## Her progress and the one‑time update

Progress and settings are saved under the same key as before, so the update keeps them. The first
time the new version opens, it changes the saved progress once:

- Every step she had done keeps its star and its count. The six old steps are now stones 1, 5, 6,
  10, 11 and 15, with the same names.
- Every old step that was open for her stays open, even where new stones now come before it.
- The bird sits on the first stone she has not done, which can be a new stone before her old place.
  (For a child who had done the first old step, that is the Do Re Mi stairs, stone 2.) The stones
  after it open one at a time, as usual.
- She keeps every card she had: the songs (all four), Which song?, the drum and Goodnight, with no
  presents.
- The Garden card comes after her first Garden game, as it does for everyone.
- The settings and the Which song? count are not touched, and the first visit shows her stage
  without a fold.

The app cannot tell a new install from an old one that never saved anything, so a new install also
starts with all the old cards. To give her the cards as presents along the path, one at a time and
in order, use **Clear progress** once in the grown‑ups area.

## Add or change a learning step

The steps are plain data in `index.html`: search for `const STEPS`. Each line is one stone on the
path, in order. `D3`, `D5` and `D7`, just above the list, are short for Do Re Mi, Do to Sol, and all
seven:

```js
{ id: 'fa-sol', stage: 2, game: 'find-note', notes: D5, new: ['fa', 'sol'], choices: 2, rounds: 5 },
```

| Field | Meaning |
|---|---|
| `id` | A short unique name. Progress is saved under it, so don't rename a step she has already done. A Garden game's stone uses the game's own name (`seek`, `paint`, `band`, `story`) as both `id` and `game`, because the game saves its progress under that name. |
| `stage` | Which stage the stone is in, 1 to 4. If left out: 4. The path shows the stage of the bird's stone, so keep each stage's stones together and the stages in order. |
| `game` | Which kind of game the stone is: `find-note`, `stairs`, `contrast`, `where`, `finish`, `ear`, or a Garden game. |
| `notes` | The notes in this step (`do re mi fa sol la si`). Once she has passed the stone she has met them: they decide when each song comes, what "What she knows" shows, and the notes of Hide and Seek, Paint a Tune, the band's tune and the rainbow. The well‑done tune plays them. Use `[]` for a stone with no notes (two cards, and the Garden games). If left out: `[]`. |
| `new` | The notes that are new here. The bird says "New notes!" and plays and names each one first, and a find‑the‑note step asks them a bit more often. Use `[]` (or leave it out) for a practice step. |
| `choices` | How many bars she picks from in each round (2 or 3), in `find-note` and `where`. If left out: 2. `finish` and `ear` always show two bars. |
| `rounds` | How many right answers before "well done" (one dot each at the top). Keep it short: 3 to 6. If left out: 5. On the stairs a round is one climb. In `contrast` each card is the right one about equally often, and never three times in a row. `finish` has one round for each phrase it can play instead. |
| `pair` | `contrast`: `'loud'` (Bear and Mouse), `'pitch'` (Frog and Bird: low or high) or `'speed'` (Tortoise and Rabbit: slow or fast). Anything else plays loud or quiet. |
| `top` | `stairs`: `true` adds high Do at the top. |
| `phrases` | `finish`: the bits of songs she finishes. `'lamb:2'` is the second phrase of Mary (a phrase is a part between two `|` in the song's `tune`); `'lamb:3-4'` joins phrases 3 and 4. |
| `gap` | `ear`: the least distance between the two notes, in semitones. If left out: 5. |
| `start` | `ear`: the two notes of the first two rounds. |
| `easy` | `where`: how many bars in the first two rounds. |

One line of each kind, as they are in the app:

```js
{ id: 'do-re-mi',      stage: 1, game: 'find-note', notes: D3, new: D3, choices: 2, rounds: 5 },
{ id: 'la-si-up',      stage: 3, game: 'stairs',    notes: D7, top: true, rounds: 3 },
{ id: 'loud-quiet',    stage: 1, game: 'contrast',  notes: [], pair: 'loud', rounds: 5 },
{ id: 'all-where',     stage: 4, game: 'where',     notes: D7, easy: 2, choices: 3, rounds: 5 },
{ id: 'do-re-mi-song', stage: 3, game: 'finish',    notes: D3, phrases: ['buns:1', 'lamb:1', 'buns:3', 'lamb:3-4'], choices: 2 },
{ id: 'all-ear',       stage: 4, game: 'ear',       notes: D7, gap: 5, start: ['do', 'la'], choices: 2, rounds: 5 },
{ id: 'paint',         stage: 2, game: 'paint',     notes: [] },
```

To add a step, add a line where you want it on the path. The path re‑draws itself for any number
of steps. Each step opens when the one before it is done (or skipped), and grown‑ups can open or
skip any step. In a find‑the‑note step the bird never asks the same note twice in a row (in a
two‑note step, never three times in a row). If a step names a game that does not exist, or two
steps share an id, the browser console says so; a step with a game that does not exist is left out
of the path.

In a `finish` step, the bar that is not the answer is another note of `notes`: never the note just
before the answer, and if it can be, at least three semitones away from it. A phrase that does not
exist, or has fewer than two notes, is left out, and so is a phrase of a song she has not been
given yet (unless fewer than two phrases would be left). If no phrase can be used, the step plays
as a find‑the‑note step.

Two stones also bring presents: the drum comes after the stone called `do-re-mi-up`, and Goodnight
after `la-si-up`. Keep those two ids (or change them in `NEWS` too).

`STAGES`, just below `STEPS`, gives each of the four stages its `tint` (the colour behind its stones)
and its `notes`: the colours of its flower's petals, and what the bird sings to welcome her back.
The stages' names for the grown‑ups are `stage1` … `stage4` in `TEXT`.

Example: an easy two‑note warm‑up before everything else:

```js
{ id: 'do-sol', stage: 1, game: 'find-note', notes: ['do', 'sol'], new: ['do', 'sol'], choices: 2, rounds: 4 },
```

## Add or change a song

The songs are plain data in `index.html`: search for `const SONGS`. Each line is one song card, in
order:

```js
{ id: 'twinkle', pic: 'star', ar: 'النجمة الصغيرة', en: 'Twinkle, Twinkle, Little Star', beat: .66,
  tune: 'do do sol sol la la sol:2 | fa fa mi mi re re do:2' },
```

| Field | Meaning |
|---|---|
| `id` | A short unique name. The finish‑the‑song stones and the Garden Band find songs by it, so keep the ids of the four songs. |
| `pic` | The picture on the card: `star`, `lamb`, `bun` or `bell`. The pictures are drawn in `SONG_PICS` (a few lines of SVG each), so a new one can be added there. |
| `ar`, `en` | The song's name, shown small under the picture. |
| `beat` | Seconds per beat when the bird plays it. Bigger is slower; `.55` to `.7` is calm. |
| `tune` | The notes in order, with spaces between them (`do re mi fa sol la si`). A note lasts one beat; add `:2` for two beats, `:4` for four, `:.5` for half a beat. Put a `|` at the end of each phrase: it makes the tune easy to read, **Which song?** plays a song's start as whole phrases, until it has at least 8 beats, and the finish‑the‑song stones name phrases by their number. |

Only the seven bars exist, one octave from Do to Si, so a tune has to fit inside it. That is why
Frère Jacques stops after "morning bells are ringing": its "ding, dang, dong" needs a note lower
than Do. Keep songs short, because in play‑along she taps once per note (the four songs have
14 to 26 notes and last 10 to 18 seconds). A note that is not one of the seven is left out and
reported in the browser console. A new song comes to the Songs page by itself once she has met all
its notes (as one visit's new thing, with the gold star on the Songs card), and then it joins
**Which song?** and the star. If it starts with the same three notes as another song, the game
keeps the two apart at first, as it does with Mary and Hot Cross Buns.

Example, Ode to Joy (public domain):

```js
{ id: 'joy', pic: 'star', ar: 'نشيد الفرح', en: 'Ode to Joy', beat: .6,
  tune: 'mi mi fa sol | sol fa mi re | do do re mi | mi:1.5 re:.5 re:2' },
```

## Add a new kind of game

A stone is either a **learning step**, which asks questions and ends with "well done" (its kinds
live in `const GAMES`), or a **Garden game**, which is open play on its own screen (those live in
`ACTS`).

**A new kind of learning step.** A kind makes one round at a time:

```js
round(step, past) → { answer, options, … }
```

`past` holds the answers of the rounds so far in this step, oldest first.

- `answer`: the bar (or card) that is right.
- `options`: the bars shown this round (or the cards).

Everything else is optional, and `find-note` uses none of it:

- `play()`: makes its own sound for the question. If it makes more than one sound, let it return
  its length in seconds; she can answer after that. If it is missing, the app plays the answer's
  note.
- `say`: the voice clips to say after the sound. If it is missing, the app says the answer's name.
  `say: []` says nothing, so she has to listen.
- `first`: the clips said before the first round (if missing: "Listen!").
- `ask: 'name'`: the question is the spoken `say` ("Where is Mi?"). With talking or sound off, or no
  clip yet, the note plays instead.
- `reveal`: the clips said after a right answer.
- `ownName`: a wrong bar says its own name, and the question comes again without "listen again".
- `glow`: the right one glows from the start. The app sets it for the first round of a kind she has
  not finished yet.
- `face: 'cards'`: the options are the picture cards, not bars. With `early: true` a right card
  counts while the question still sounds.
- `pic`: what the bubble shows when the sound is off (otherwise the note's colour and name).
- `onWrong(el, live, soft)` and `onRight(el)`: what a wrong or a right choice does besides.

A kind can also have `intro(step, tok)`, the bird's show before "Your turn!", and `run(step, tok)`,
its own flow instead of rounds (the stairs use it). To use a new kind, put its name as `game` in a
step.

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

A "which is higher?" question cannot use the note bars: the bars are always drawn low to high (long
to short, left to right), so the right answer would always be the right‑hand bar. That is why the
two‑sound questions use the picture cards. A `contrast` step takes its two cards from its `pair` in
`P2_PAIRS` (the two characters, their words and their names) and their sounds from
`Sound.versus`, which plays the left card's way or the right card's. A new pair, say short and long,
needs an entry in `P2_PAIRS`, its two words in `voice/phrases.json`, its sounds in `Sound.versus`
(which knows `'pitch'` and `'speed'`, and plays loud or quiet for anything else), and its title,
word and tip for the grown‑ups area in `PAR_PAIR`.

**A new Garden game** adds itself to `ACTS` from its own part of the file:

```js
ACTS.seek = { open(o), leave(), hidden(), shown(), art(o) }
```

- `open(o)`: its screen has just opened. `o.from` says where its back arrow goes (the path or the
  Garden).
- `leave()`: she has left: every sound, timer and flow stops.
- `hidden()`: the app went to the background, so its sound stops at once (the app has already
  stopped the voice and faded the sounds). `shown()`: the app is back.
- `art(o)`: its picture. (The app does not call it yet: the pictures are drawn from `actArt` and
  `stepArt`, below.)

`S.actFirst` is true until she has finished the game once, for "A new game!" and the bird's show.
When she has played enough, the game calls `markDone('seek')` (with its own name). That counts once
a visit, gives the stone its star the first time, makes the bird at the top hop with a few sparkles
and the happy chime, and never stops her playing. Its back arrow calls `actBack()`, and its sounds
go through a `Sound.bus()`, so they stop when she leaves.

A Garden game needs more than its `ACTS` entry: a screen of its own (`<section id="seek"
class="screen">`, with a bird button), its name in `ACT_KINDS` and `ACT_NAME`, its picture in
`actArt` and `stepArt` (the Garden, the grown‑ups rows and the stones draw it from there), a tile
colour in `GARDEN_BG`, its words in `TEXT`, and a row with a switch in the grown‑ups area (with its
default in `store` and in the list of switches checked just below it, and its line and tip in
`PAR_KIND`). Search the file for `seek` to see every place Hide and Seek is named.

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

A clip that is missing is simply not said. ("Where is …?" then plays the note instead, and the
story shows its words on the page.)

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
different on every run, so remake only what you changed, and listen before you keep it. The newer
clips are smaller: the journey's clips are made with `--rate 22050 --bitrate 40k`, and the story
lines `s1` ... `s8` with `--rate 22050 --bitrate 32k` (the defaults, 44,100 Hz and 64k, are how the
first clips were made). Remake a clip with the options it was made with, for example
`--rate 22050 --bitrate 40k up down`. Then copy the clips into the app:

```bash
python3 tools/embed_voice.py
```

The note names in English are spelled the way they sound (Doh, Ray, Me …) so the voice says them
like the song. The Arabic is written with full vowel marks, because Piper needs them to pronounce
the words correctly. A few spellings are there on purpose: a shadda on رِّي and رَّائِع makes the r
heard; "الْآنَ دَوْرُكِ" is clearer than "دَوْرُكِ" alone; أَحْسَنْتِ is never a sentence on its own
(it came out garbled), so it is "نَعَمْ، أَحْسَنْتِ!"; a final ـهْ (جَمِيلَهْ) is said "jameela"; and the
drum words are "دُمّ!" (a doubled m) and "تَّكْ!" (a shadda on the t), because without them the one‑syllable
words came out weak (heard as "دو" and "تف"). The English "dum" is spelled "Doom!" for the same reason.
The newer clips follow the same lessons: "loud" and "quiet" get a second word in Arabic
(صَوْتٌ قَوِيّ! and صَوْتٌ هَادِئ!), and "slow" and "fast" are said twice (بِبُطْءٍ، بِبُطْء! and
بِسُرْعَةٍ، بِسُرْعَهْ!); a consonant at the very end can be lost, so "low" and "high" end on a vowel
(صَوْتٌ غَلِيظٌ! and صَوْتٌ رَفِيعٌ!) and "up" and "down" name the stairs (هَيَّا نَصْعَدِ الدَّرَجْ! and
هَيَّا نَنْزِلِ الدَّرَجْ!); the shadda on رِّي is only for the name said alone, because in أَيْنَ رِي؟
it joined the r to the word before ("aynar ri"); and in English "Shh" is read as the letters S, H,
H, so the story says "Shush!".

Clip names the app uses: the seven note ids, plus `listen`, `again`, `yourturn`, `yes1`,
`yes2`, `yes3`, `welldone`, `letsplay`, `newnotes`, and for the newer screens `which`, `dum`,
`tek`, `bedtime`, `goodnight`; for the journey `loud`, `quiet`, `slow`, `fast`, `low`, `high`, `up`,
`down`, `where-do` ... `where-si`, `finish`, `newgame`, `seek`, `found`, `paint` and `wake`; and the
story's lines `s1` ... `s8` and `theend`. To read the story in your own voice, record each page's
line over `voice/ar/s1.mp3` ... `s8.mp3` (or `voice/en/`), then run `python3 tools/embed_voice.py`.
The words shown when a line cannot be heard are `st1` … `st8` and `stEnd` in `TEXT`, so change them
too if you change a line.

## The sound

No sound files are used for the music. Each bar is made by the browser (Web Audio) as a soft
wooden xylophone (marimba‑like) tone with a little room echo. A gentle compressor keeps many taps
at once from getting loud. A bar struck again while it still rings is now damped first, as a mallet
does, so fast taps on one bar no longer build up (before, La tapped every 0.3 seconds grew about
8 dB louder than one tap). Fingers that land together on one bar make one strike (five fingers on
Si were about 12 dB louder than one), and in a hand across several bars each bar after the first is
a little softer (a palm across five bars was about 5 dB louder than one bar; now it is under 2 dB).
The seven bars are in one octave, middle C to B (C4–B4), and are exactly
in tune: equal temperament with A = 440, checked to within a quarter of a cent. `DO_HZ` at the top
of the data moves every note. The "soft" volume, the default, is quiet on purpose.

The drum and the goodnight sounds are made the same way, with no recordings. The drum is a
darbuka played with the hand: a few ringing tones that are not in tune with each other (that is
what makes a drum sound like a drum) plus a short, soft noise for the hand. **Dum** is low and
rings for about half a second; **tek** is short and bright. Fingers that land at the same moment
count as one hand, so a slap with the whole hand is not much louder than one finger. Both are
about as loud as a xylophone note. In Goodnight, a note tapped in bed **hums** at its own pitch,
the sleepy note **yawns** (its voice slides down while a breath sighs out), and a note falling
asleep makes a soft, low "mm‑mm". These three are much quieter than a note.

The newer sounds are made the same way too:

- **The two cards** play the same sound two ways. Loud or quiet: three deep drum beats or Do Re Mi,
  strong or soft (about 13 dB apart). Low or high: the same little tune an octave below the bars
  (Frog) or above them (Bird). Slow or fast: the same notes 0.62 or 0.16 seconds apart, on the bars
  or on the drum. Low and high, and slow and fast, are equally loud (within 1 dB), so only the idea
  differs.
- **The stairs** are the bars' own notes, with high Do an octave above Do. A climb ends with a
  quick, soft run over all the stairs. The other learning stones (find the note, where is it?,
  finish the song, which of two?) use the bars.
- **Hide and Seek**: Kitty's hum, her own note, muffled far away and clear near her, with a purr
  when very close; and a soft rustle of leaves.
- **Paint a Tune** sings with the bars' own notes.
- **Garden Band**: the darbuka; an oud (the Arabic lute), plucked, an octave below the bars; a small
  hand bell; and a nay, a breathy reed flute that plays the tune.
- **Sound Story**: heavy footsteps, raindrops, the bird's high notes (Sol and La, an octave up), the
  frog's low croak (Do and Mi, an octave down), the bars for the rainbow, and Goodnight's yawn,
  sleepy "mm‑mm" and lullaby.

Each screen's sounds go through their own channel, which fades within a tenth of a second when she
leaves the screen or the iPad hides the app.

## Size and checks

`index.html` is now about 1.8 MB (the version before was about 0.8 MB). Most of it is the voice:
the clips take about 1.15 MB, and the font about 0.23 MB. That is why the newer clips are made
smaller (see **The voice**).

How this version was checked (the test scripts are not part of the repo): touch tests in Chromium
for every kind of stone and every Garden game; screenshots at 8 screen sizes (1180×820, 1366×1024,
1024×768, 820×1180, 1024×1366, 768×1024, 390×844 and 844×390) in both languages; a sound‑level
bench that measured the new sounds against a xylophone bar; an offline check; and a review from
four sides (the journey, the look, the sound and the code), each finding checked again before it
was fixed. It has not been tried on a real iPad, and no Arabic speaker has listened to the new
Arabic clips yet.

## After changing files

- When you publish a change, also change `CACHE` in `sw.js`. It is `museeqa-v4` now, so the next
  change makes it `museeqa-v5` (then `museeqa-v6` …). That tells every tablet to fetch all the files
  again, and it removes the old offline copy. (For a change to `index.html` alone the tablets would
  find it anyway, but changing the name is the sure way.) The songs, pictures and sounds are all
  inside `index.html`, so there are no extra files to list in `sw.js`.
- Each time the app is opened online it asks GitHub for the newest page (a quick check when nothing
  has changed), so an update shows up straight away rather than after GitHub's 10‑minute browser
  cache. Without internet, or when the network has not answered within 3 seconds, it opens the
  saved copy. If GitHub answers with an error page instead (the repository renamed, made private or
  Pages switched off), it opens the saved copy too, so she never sees GitHub's page and its links.
  Only the app's own page is saved as the app.
- **To get an update onto an iPad** where Museeqa is on the Home Screen: make sure the iPad is
  online, open Museeqa from the Home Screen and wait about ten seconds, then close it fully (swipe
  up from the bottom edge and hold to see the open apps, then swipe Museeqa away) and open it
  again. The first open fetches the new version in the background; the second open shows it.
  Progress and settings stay.

Progress and settings are saved on the device only (`localStorage`, key `museeqa.v1`). Nothing is
sent anywhere. There are no links out of the app, no purchases and no adverts.
