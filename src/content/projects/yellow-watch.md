---
title: Yellow Watch
summary: "Custom ESPHome firmware for a Wi-Fi mini display, with dot-matrix pages for time, weather, moon, air quality and world clocks."
track: makers
type: firmware
stack: [ESPHome, C++, ESP8266, ST7789]
year: 2026
draft: false
links:
  - { label: Source code on GitHub, url: "https://github.com/ssorianogit/yellow-watch" }
video: { src: /media/yellow-watch/clip-live.mp4, poster: yellow-watch/clip-live-poster.webp }
cycle:
  - { src: /media/yellow-watch/01-time.webp, label: "Time" }
  - { src: /media/yellow-watch/02-weather.webp, label: "Weather" }
  - { src: /media/yellow-watch/03-forecast.webp, label: "Forecast" }
  - { src: /media/yellow-watch/04-rain.webp, label: "Rain 24h" }
  - { src: /media/yellow-watch/05-sun-moon.webp, label: "Sun and moon" }
  - { src: /media/yellow-watch/06-air.webp, label: "Air quality" }
  - { src: /media/yellow-watch/07-world-clocks.webp, label: "World clocks" }
  - { src: /media/yellow-watch/08-countdown.webp, label: "Countdown" }
---
Replaces the stock firmware of a GeekMagic SmallTV-Ultra (ESP8266, 240x240 ST7789 display). The device rotates through dot-matrix pages: time, weather, forecast, rain, sun and moon, air quality, world clocks, a countdown and an optional pushed message. Everything runs on the device over Wi-Fi; no computer has to stay on.

## Constraints that shaped it

- The ESP8266 has about 80 KB of RAM. The build uses 44% of static RAM and 46% of flash, with 20 to 25 KB of free heap at runtime.
- The USB-C port is power only, with no USB-serial chip. Updates go over Wi-Fi (OTA).
- The dot font, icons, moon phases and one `render_*` function per page are plain C++ in `dotclock.h`.

## How AI was used

One working session of about an hour (17 November 2026): 31 prompts from me, 85 tool calls from the assistant.

**Starting point.** I plugged the clock into my Mac and asked the assistant to find it on the network. It identified the hardware (ESP-12F, 4 MB flash, 240x240 ST7789) and found that the stock firmware accepts a `.bin` upload over HTTP, so no soldering and no UART adapter. It laid out the options (ESPHome, a community firmware, other open firmwares, a custom build) with their trade-offs, and I picked ESPHome.

**What I decided.** The dot-matrix look, from a reference image I gave it. That the clock must work without the Mac, so all fetching and drawing runs on the device. The list of pages, the cities in World clocks (Atlanta in, London and New York out) and the countdown.

**Safety net.** Before touching the device the assistant downloaded the stock firmware from the vendor repository, the same version the clock ran, so there is a way back through the same `/update` page. I have not tested that rollback.

**The loop.** The assistant could compile but could not see the screen, and said so. Every change followed the same cycle: it built the firmware, showed the exact upload command and waited for my approval, I looked at the clock and reported page by page ("forecast no data, rain no data, sun and moon no data, air ok"). Uploads over Wi-Fi took seconds.

**A bug it would not guess at.** Three pages showed "no data" after boot. Rather than try fixes blind, the assistant proposed a diagnostic build: log the HTTP status, the parse result and the free heap, plus a Refresh button on the device's web page. That ruled out the two obvious suspects: the request worked (status 200, 1204 bytes, parsed) and memory was enough (about 20 KB free). It added a retry every minute so a failed first request no longer leaves pages empty for 15 minutes.

**Not solved.** Why the first request after boot fails or never fires is still undiagnosed. The assistant's hypothesis (an unstable network right after time sync) is unconfirmed. The clock recovers by itself in one to two minutes, so I left it.

**Last step.** I asked for the documentation, which became this project's README: how it works, how to build, upload and change things.
