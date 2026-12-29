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
video: { src: /media/nocth/clip.mp4, poster: nocth/clip-poster.webp }
---
A round robot that lives on top of your windows. It is the whole interface: no Dock icon, no menu bar. Double click it for a bubble menu (weather, time, dress up, timer, screenshot, nap).

## What it does

**Things you can ask it** (double click it, or right click, for the bubble menu):

- **Weather** for a saved city, from Open-Meteo, no API key.
- **Time.**
- **Timer** of 5, 15 or 25 minutes, or a Pomodoro (25 minutes of work, 5 of break). It announces when time is up.
- **Screenshot** of an area, a window or the whole screen, saved to your screenshot folder or copied to the clipboard only.
- **Nap**, which sends it to sleep.
- **Dress up:** a random look, 8 hats (party, top, wizard, beanie, crown, santa, chef, propeller) and 6 costumes (cat, bunny, pirate, superhero, astronaut, Bender). It can also change its look on its own every few minutes.
- **Stats**, the bytes it has saved so far.

**Files you drop on it:** it offers the actions that make sense for the file type and runs the default one after 8 seconds.

- Recompresses images (JPEG, HEIC) and videos (HEVC, up to 1920x1080), and keeps the result only if it is smaller by a minimum margin.
- Zips and unzips.
- Can move the originals to the Trash after compressing.

**What it does on its own**, through 12 moods (neutral, happy, sad, sleepy, asleep, surprised, curious, busy, dizzy, floating, dancing, stressed):

- **Dances** while your Mac is playing audio.
- **Sleeps:** its energy drains until it falls asleep, and it also goes to sleep after 5 minutes idle with no audio. Compressing a file counts as a meal, and interacting wakes it.
- **Gets dizzy** if you shake it hard, and **opens a parachute** if you throw it or drop it from a height.
- **Perches** on the top edge of other windows and follows them. If the window moves away, it falls.
- **Gets sad** after about 5 minutes without interaction, or when the network has been offline for more than 5 seconds.
- **Gets stressed** when the CPU stays above 80% for 8 seconds, and names the process using the most.
- **Warns** about low battery (20% and not charging) and low free disk space (under 10 GB).
- **Talks:** a random line every 20 to 45 seconds, depending on the time of day, its outfit and the battery.

Dancing, perching and changing looks can each be turned off.

## How it works

One borderless, transparent, always-on-top `NSPanel` hosts a SwiftUI view. All logic lives in a single `Pet` object that ticks 30 times per second. No third-party dependencies, and the probes use system APIs that need no permissions (only Screenshot needs Screen Recording). The app icon is drawn by the app itself at build time.

## How AI was used

I started on 5 November 2026 with a reference image and one sentence: an app that lives on my Mac desktop, keeps moving, gets sleepy, happy or sad, and compresses a file when I drag it onto it. The first version looked a bit lifeless to me, so I asked for rounder, cuter shapes.

Most features came from short requests. Dizzy when shaken, a parachute when thrown from a height, a simple question about the time, hats and costumes that rotate, a menu on double click and right click, a lower frame rate when it is idle. I also asked the assistant what else would be useful, said yes to three of its ideas (dancing to audio and perching on windows among them) and turned down calendar integration, because my calendar is in Outlook and it looked complicated.

The Bender costume is where it went wrong. On 10 November I sent 28 messages in about 50 minutes, with seven screenshots of the cartoon, to get the proportions right: the head was huge, there were no arms, the body was too fat, the feet too big, and the eyes read as flat instead of sitting in a box. Several attempts were worse than the one before. I ended up almost keeping the first version it made. What shipped is a simplified silver cylinder head with a visor, a grille and a cigar.

One problem is still open: the app uses more CPU than a pet should, about 7% right after launch and 10 to 17% after 15 hours, and the cause is unidentified. Another one I caught myself: the first build had no way to quit except killing the process, and it now has Quit in the More menu. Before closing the session I asked for a README, which is where the limits are written down.

**Cost.** My usage dashboard recorded the whole project as one session: about 25.7 USD and 91.6 million tokens. The model was Claude, most likely Sonnet 5.5, but I did not keep a per-session model record. The figure comes from a snapshot taken in late November, after the build ended on 11 November.

## Iterations

**Design.** The first version was judged lifeless and was redrawn with rounder, cuter shapes. After that came smaller size, fewer frames per second when idle, more speech, outfits that rotate and a menu on double click. The Bender costume went through 28 messages and was reviewed from screenshots each time. Some attempts were worse than the one before and I went back to an earlier one.

**Functionality.** It started as a pet that compresses files. Dizzy and parachute came next, then simple questions such as the time, then hats and costumes. I then asked the assistant what else would be useful and picked from its ideas (dancing and perching on windows among them), added a screenshot and later a way to quit.

**Code quality and QA.**

- In the first hours I asked for the dead code to be cleaned out.
- The app has end-to-end self tests that use synthetic mouse events (menu, timer, file drop, zip, perch, dance), and one that watches the mood under real CPU load.
- Every mood, every outfit and the menu pages can be rendered to a contact sheet from the command line, which is how the drawing was reviewed without running the app. The two sheets in the Media section come from there.
- I asked why the app uses so much CPU. The answer is in the README with the numbers, and so is the part that was not verified on a real desktop: the low disk warning, offline detection and real screen capture.
- The `leaks` tool found about 20 KB, so the memory growth is retained SwiftUI allocations rather than leaks. The cause of the growth is still unknown.

**Review on review.** The pattern was to build, look at it on screen, check it with the self tests where they exist, and then write the README. The README is the last review: it lists what the earlier ones could not cover.

## Media

The clip is a 20 second screen recording of my Mac, cropped to follow the robot. It falls with its parachute, gets picked up, opens its menu (weather, time, dress up, timer, screenshot, nap) and changes costume: Bender, the default robot, cat, pirate, and Bender again with a party hat. I did not drop a file on it in this take, so file compression is not shown.

The two sheets below are rendered by the app itself with its `--snapshot` flags, so they show the real drawing code and nothing retouched.

Every mood:

![Nocth in all twelve moods](/media/nocth/moods.webp)

The Bender costume as shipped:

![Nocth with the Bender costume in all twelve moods](/media/nocth/bender.webp)
