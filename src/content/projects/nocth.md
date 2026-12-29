---
title: Nocth
summary: "A desktop pet for macOS that reacts to what the Mac is doing and compresses files dropped on it."
track: makers
type: app
stack: [Swift, SwiftUI, SwiftPM, CoreAudio]
year: 2026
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

_To fill in: what you asked for first, what the AI got wrong, what you decided yourself._

## Media

_To capture: a 10 second screen recording of a file drop and a perch._
