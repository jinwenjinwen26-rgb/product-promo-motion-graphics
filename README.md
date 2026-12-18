# Product Promo Motion Graphics

A reusable skill + starter template for making **premium product promo films** —
the clean, restrained 2D UI motion-graphics style: warm cream canvas, one accent
color, floating interface cards, simulated real interactions (typing, dragging,
rolling counters), shared-element transitions, silent-readable, cover first frame.

It is **code-driven animation** (HTML/CSS/JS rendered frame by frame), not AI
video generation — so interface text stays pixel-sharp and every number is exact.

## What it makes

A ~60s, 1920×1080 product film structured as one story: a single protagonist
(a file, a user, a problem) is handed from scene to scene and resolved.

```
Cover → Problem → Feature 1 → Feature 2 → Feature 3 → Dark scene → CTA
```

Example scene structure with timings: [`references/storyboard-example.md`](references/storyboard-example.md)

## Use it with an AI assistant

**Option A — install as a skill:** copy this folder into your assistant's skills
directory (e.g. `~/.muse/skills/` or your workspace `custom-skills/`), then ask
for a product promo video. The assistant reads `SKILL.md` and follows the workflow:
storyboard → confirm → 10s test → full film.

**Option B — paste it:** paste the contents of `SKILL.md` into any AI assistant
chat, then use the quick-start prompt below.

### Quick-start prompt

```
Make me a 60-second product promo film as code-driven 2D UI motion graphics,
not AI video generation. Style: warm cream background, one accent color, clean
floating UI cards, virtual camera push/pull, shared-element transitions,
simulated real interactions (typing / dragging / counting), monospace eyebrow +
bold headline with accent keyword, silent-readable, cover first frame.
Product: [name]. Protagonist: [one file / one user problem].
Features in order: [feature 1, feature 2, feature 3, ...].
Brand accent color: [hex]. Logo: [path].
Storyboard first for my approval, then a 10-second test, then the full film.
```

## Build it yourself

Requirements: Python 3, [Playwright](https://playwright.dev/python/) with
Chromium (`pip install playwright && playwright install chromium`), and ffmpeg.

1. Edit `template/promo-template.html` — search for `CUSTOMIZE` comments:
   product name, accent color (`--accent`), logo, scene copy, numbers.
2. Render:

   ```bash
   python template/render.py template/promo-template.html --duration 48 --fps 30 --out promo.mp4
   ```

   The renderer screenshots `window.render(t)` for each frame in headless
   Chromium and assembles the MP4 with ffmpeg.
3. Add music/voiceover with ffmpeg; duck music ~14 dB under voice; target
   -16 LUFS. Keep the file under 10 MB for GitHub README embeds.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill: principles, workflow, design system, pitfalls, checklist |
| `template/promo-template.html` | Working starter animation with placeholder scenes |
| `template/render.py` | Deterministic frame renderer (HTML → MP4) |
| `references/storyboard-example.md` | 60s scene-by-scene example structure |

## License

MIT — use it, remix it, ship your film.
