---
title: Nocth
summary: "A desktop pet for macOS that reacts to what the Mac is doing and compresses files dropped on it."
track: makers
type: app
stack: [Swift, SwiftUI, SwiftPM, CoreAudio]
year: 2026
draft: false
links:
  - { label: Source code on GitHub, url: "https://github.com/ssorianogit/nocth" }
cover: nocth/cover.webp
---
A round robot that lives on top of your windows. It is the whole interface: no Dock icon, no menu bar. Double click it for a bubble menu (weather, time, dress up, timer, screenshot, nap).

## What it does

- Reacts to the system: dances while audio plays, gets stressed when CPU stays above 80% for 8 seconds and names the busiest process, warns on low battery and low disk.
- Has moods and energy: it gets sleepy, falls asleep, gets dizzy when shaken, opens a parachute when thrown.
- Compresses files dropped on it: images (JPEG, HEIC), videos (HEVC up to 1920x1080), zip and unzip. It keeps a result only if it is smaller by a minimum margin.
- Perches on the top edge of other windows and follows them.

## How it works

One borderless, transparent, always-on-top `NSPanel` hosts a SwiftUI view. All logic lives in a single `Pet` object that ticks 30 times per second. No third-party dependencies, and the probes use system APIs that need no permissions (only Screenshot needs Screen Recording). The app icon is drawn by the app itself at build time.

## How AI was used

I started on 5 November 2026 with a reference image and one sentence: an app that lives on my Mac desktop, keeps moving, gets sleepy, happy or sad, and compresses a file when I drag it onto it. The first version looked a bit lifeless to me, so I asked for rounder, cuter shapes.

Most features came from short requests. Dizzy when shaken, a parachute when thrown from a height, a simple question about the time, hats and costumes that rotate, a menu on double click and right click, a lower frame rate when it is idle. I also asked the assistant what else would be useful, said yes to three of its ideas (dancing to audio and perching on windows among them) and turned down calendar integration, because my calendar is in Outlook and it looked complicated.

The Bender costume is where it went wrong. On 10 November I sent 28 messages in about 50 minutes, with seven screenshots of the cartoon, to get the proportions right: the head was huge, there were no arms, the body was too fat, the feet too big, and the eyes read as flat instead of sitting in a box. Several attempts were worse than the one before. I ended up almost keeping the first version it made. What shipped is a simplified silver cylinder head with a visor, a grille and a cigar.

One problem is still open: the app uses more CPU than a pet should, about 7% right after launch and 10 to 17% after 15 hours, and the cause is unidentified. Another one I caught myself: the first build had no way to quit except killing the process, and it now has Quit in the More menu. Before closing the session I asked for a README, which is where the limits are written down.

**Cost.** My usage dashboard recorded the whole project as one session: about 25.7 USD and 91.6 million tokens. The model was Claude, most likely Sonnet 5.5, but I did not keep a per-session model record. The figure comes from a snapshot taken in late November, after the build ended on 11 November.

## Media

There is no screen recording yet. These two sheets are rendered by the app itself with its `--snapshot` flags, so they show the real drawing code and nothing retouched.

Every mood:

![Nocth in all twelve moods](/media/nocth/moods.webp)

The Bender costume as shipped:

![Nocth with the Bender costume in all twelve moods](/media/nocth/bender.webp)
