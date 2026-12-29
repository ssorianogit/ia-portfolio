---
title: EleksTube custom themes
summary: "A repeatable pipeline from AI-generated digit art to custom themes on a Nixie-style ESP32 clock."
track: makers
type: hardware
stack: [ESP32, PlatformIO, LittleFS, ImageMagick]
year: 2026
draft: false
links:
  - { label: Themes and conversion script on GitHub, url: "https://github.com/ssorianogit/elekstube-themes" }
  - { label: EleksTubeHAX firmware, url: "https://github.com/aly-fly/EleksTubeHAX" }
cover: elekstube/cover.webp
video: { src: /media/elekstube/clip.mp4, poster: elekstube/clip-poster.webp }
---
Custom themes for the EleksMaker EleksTube IPS Classic, a six-digit clock (ESP32-PICO-D4, 4 MB flash) running the community firmware EleksTubeHAX. The original vendor firmware was dumped first, since it is locked to the device MAC.

## Pipeline

1. Generate ten digit images from one base prompt, varying only the digit or pose (vertical 9:16).
2. Convert each to a 135x240, 24-bit, uncompressed BMP version 3 with ImageMagick. The firmware parses nothing else.
3. Copy the ten files into the firmware's LittleFS `data/` folder in the next free decade (theme 8 is `80.bmp` to `89.bmp`), and add the name to `clockfaces.txt`.
4. Flash the filesystem image.

## How AI was used

ChatGPT (DALL-E) generated the ten digit images. It was trial and error, and I kept no prompt log. Getting ten different images in one consistent style was the slow part, and a few of them still differ in style from the rest.

Claude helped find existing projects to start from, dump the original firmware, convert the images to BMP and flash the clock. The conversion is now a script in the repo, and I checked that it reproduces my original BMP files with zero pixel difference.

The theme is fan art of One Piece characters, among them Chopper, Luffy in Gear 5 and Zoro. Those characters belong to Eiichiro Oda, Shueisha and Toei Animation. I made the theme for my own clock, not for sale.

![The ten digits of the Gear5Luffy theme](/media/elekstube/gear5-digits.webp)

Gemini also generated the video in the Media section, from a still of a phone recording of the clock.

## Media

The clip is a Gemini-generated video, made from one still of my own recording of the clock (the digits are the real ones, 19:01:27). Gemini kept the digits and added the slow camera move, but it also invented a black studio background and simplified the tubes. Two of its dissolves left ghosted double digits, so I cut them out and joined the clean parts, which is why the camera jumps twice. It is a render of the clock, not footage of it, so the clip carries a label.
