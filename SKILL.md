---
name: product-promo-motion-graphics
description: Make a premium SaaS/product promo film or website intro video as code-driven 2D UI motion graphics (cream canvas, one accent color, clean redrawn UI cards, simulated interactions, shared-element transitions). Use when the user wants a product promo video, website intro video, launch film, README/demo video, or asks for that clean, restrained, high-end motion-graphics style. Do NOT use AI video generation for UI scenes — text will garble.
---

# Product Promo Motion Graphics

A premium product promo is **code-driven 2D UI motion graphics**, not AI-generated
video. AI video models garble interface text and numbers; code animation keeps
text pixel-sharp and every number exact.

## Principles (why it looks premium)

1. **One narrative protagonist.** A single file, user, or problem is handed from
   scene to scene and resolved. The audience watches a story, not a feature list.
2. **Restraint.** Warm cream background + near-black text + ONE accent color.
   Generous whitespace, one idea per scene. No gradient abuse, no neon, no dark
   glow effects — that is where the cheap look comes from.
3. **Typography is the design.** Every scene uses the same formula:
   small monospace eyebrow (`* COMPRESS`, letter-spaced) → bold headline with
   words fading in one by one (keyword in accent color, occasional italic serif
   accent word) → one action inside a UI card → result held for half a beat.
4. **Simulated real interactions.** Typing character by character, cursor drags,
   rolling number counters, progress bars, sliders. Micro-interactions prove the
   product is alive.
5. **No hard cuts.** Shared-element morphs (the same card becomes the next UI)
   and slow virtual-camera push/pull/pan, as if moving over an infinite canvas.
6. **Silent-readable.** All information is carried by on-screen text, so it works
   muted (website hero, GitHub README autoplay). Voiceover/music are bonuses.
7. **Cover first frame.** Frame 1 is a designed cover (logo + tagline in a thin
   rounded frame) that doubles as the thumbnail.

## Workflow (in this order — do not skip)

1. **Storyboard first, confirm before building.** ~60s, 16:9. Pick the
   protagonist. Each scene 5–9s: eyebrow + one headline + one UI action + one
   result number. Exactly ONE dark-background scene, placed at the emotional
   peak. Get the user's approval on the storyboard.
2. **Lock the design system** (parameters below).
3. **Redraw UI as clean cards.** Never paste raw screen recordings/screenshots
   (cluttered, tiny text). Redraw the real interface keeping only key elements
   and real, verifiable numbers. Never invent numbers.
4. **Build a 10-second test** (cover + problem + first feature). Confirm style
   with the user before building the full film.
5. **Full film**, then audio, then verification.

## Design system parameters

| Token | Value | Notes |
|---|---|---|
| Background | `#FAF6EF` warm cream | dark scene: warm near-black `#171310` |
| Text | `#1D1D1B` near-black | secondary `#6E6A5E`, eyebrow `#8A8271` |
| Accent | brand color, ONE only | keywords, progress, landing highlights |
| Card | white, radius 30px, 1px border `#E7DFCE` | soft wide shadow `0 50px 110px rgba(96,74,28,.14)` |
| Eyebrow | monospace, 27px, letter-spacing 7px, `* ` prefix | |
| Headline | bold sans 96px, line-height 1.08, tracking -2.5px | keyword accent / italic serif |
| Sub | 34px, secondary color | one short sentence max |
| Layout grid | text left x=180, card right x=960 w=780 | align every scene to it |

Fonts: a clean sans (Inter / Noto Sans), a monospace, an italic serif for accent
words. Accent color must pass contrast on cream for large text; darken it for
small text if needed.

## Scene formula

```
eyebrow fades in → headline words stagger in (0.12–0.14s apart, rise 34px)
→ UI card springs in → ONE action happens (type / drag / count / slide)
→ result state holds ~1s → card morphs or camera pushes into next scene
```

Scene archetypes that work: cover → problem (stuck progress bar, warning chip)
→ feature with rolling counter → feature with badge/format flip → feature with
timeline drag-trim → dark scene with karaoke word highlighting → output cards
fanning out → no-sign-up / trust scene → logo + CTA pill + URL ending (hold ≥1.5s).

## Production method

- HTML/CSS/JS animation with a deterministic `window.render(t)` function: given
  time `t` in seconds, set every element's style. No CSS animations, no
  `requestAnimationFrame` state — same `t` must always produce the same frame.
- Easing helpers: `spring` (damped), `easeOutCubic`, `easeInOut`, `easeOutExpo`,
  `seg(t,a,b)` segment progress. Spring for cards/chips, expo for counters.
- Render: headless Chromium screenshots at 30fps (`template/render.py`), then
  ffmpeg assembles frames to MP4.
- Start from `template/promo-template.html` — it contains the component system
  (eyebrow/headline/card/counter/morph) with placeholder scenes.

## Audio

- Music: light synthesized/licensed bed + UI pops/whooshes on scene beats.
- Voiceover (optional): one line per scene, generate per-scene segments and
  place each just after its headline lands; trim silence heads/tails first.
- Duck music ~14 dB under voice with smooth ramps; voice upfront.
- Final loudness ≈ -16 LUFS, true peak ≤ -1.5 dBTP.

## Delivery specs

- 1920×1080, 30fps, H.264 + AAC, faststart.
- Under 10 MB if it will live in a GitHub README (attachment limit) — the
  flat-color style compresses extremely well; CRF ~23–26 usually lands ~6 MB/60s.
- First frame = cover/thumbnail. Keep a silent version for autoplay embeds.

## Pitfalls

- AI video generation for UI scenes → garbled text. Don't.
- Dark background + glow stacking → cheap. Restraint is the premium signal.
- Multiple features per scene → overload. One scene, one idea.
- Hard cuts → breaks spatial continuity. Morph and camera-move instead.
- Invented numbers → one comment-section correction kills trust. Verify claims.
- Raw screenshots/recordings as-is → redraw clean cards instead.
- Music over voice or voice over music → duck properly (~14 dB).

## Verification checklist

- [ ] ffprobe: 1920×1080, 30fps, expected duration, faststart, size < 10 MB
- [ ] Extract frames from every scene; check typography alignment on one grid
- [ ] No text overlap, clipping, or elements escaping card bounds
- [ ] Counters/numbers land on exact claimed values; claims verified
- [ ] Dark scene text contrast readable; accent used sparingly
- [ ] First frame works as a standalone cover/thumbnail
- [ ] Audio: loudness ≈ -16 LUFS, no clipping, VO inside its scene bounds
- [ ] Watch once muted — story still fully understandable
