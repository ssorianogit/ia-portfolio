# IA Portfolio

Static site (Astro) listing what I build with AI. One Markdown file per project in `src/content/projects/`.

```bash
npm install
npm run dev                  # http://localhost:4321, shows drafts
npm run build                # production build, drafts skipped
docker compose up -d --build # http://localhost:8081, shows drafts (SHOW_DRAFTS=1)
```

For a build that contains only published entries: `docker build --build-arg SHOW_DRAFTS=0 .`

Design: blueprint (blue sheet, drawing grid, registration marks). Fonts are self-hosted through `@fontsource`, so the site makes no third-party requests.

## Adding a project

Create `src/content/projects/<slug>.md`. Frontmatter fields are defined in `src/content.config.ts`.

- `track: makers` is published in full. `track: work` describes the pattern only: no product, cluster, account or customer names, no screenshots with real data.
- `draft: true` (the default) keeps the entry out of the production build. Set `draft: false` once the "How AI was used" section is written and the media is in place.
- Put a photo or short clip's poster image in `public/media/` and set `cover`.

## Cover media and the lightbox

Clicking a cover opens it in a dialog (Esc, the close button or a click outside closes it). What opens depends on the frontmatter, first match wins:

1. `video`: a short clip, played muted and looping. `video: { src: /media/<slug>/clip.mp4, poster: <slug>/poster.webp }` (poster is relative to `public/media/`).
2. `cycle`: the same-framed photos shown as a cross-fading loop (see Yellow Watch).
3. `cover`: a single photo.

Cards with only the generated drawing open nothing.

Phone videos are usually HEVC `.mov`, which not every browser plays. Convert to H.264 first (needs `brew install ffmpeg`):

```bash
ffmpeg -i clip.mov -vf scale=-2:720 -c:v libx264 -crf 24 -an -movflags +faststart public/media/<slug>/clip.mp4
```

Keep clips under about 10 seconds and 3 MB.

## Never publish

Firewall configs and keys, `secrets.yaml`, vendor firmware dumps, IPTV lists, anything from private employer repositories.

## License

The code and text are MIT licensed (see `LICENSE`). The photographs, videos and drawings under `public/media` are not covered by it. The EleksTube entry shows fan art of characters owned by their respective rights holders.
