# Bright 2D Cartoon Production System

This document is the production contract for The Finance Campus visual renderer. It describes an original visual identity informed only by high-level principles from the project's reference clips. No reference artwork, characters, scripts, compositions, logos, footage, music, or distinctive assets may be copied.

## Authoritative renderer

- Remotion is the default and authoritative production renderer.
- `FinanceCampusNarratedProduction` is the only registered production composition.
- The Python renderer is retained only as an explicitly selected compatibility/fallback backend; it is not the default visual identity.
- Production publishing remains disabled until a complete Kokoro-narrated render passes media checks and a human visual review.

## Visual language

- Bright, colourful 2D cartoon illustration with confident dark outlines, expressive faces, readable silhouettes and layered environments.
- Financial props must be recognizable and tied to the narrated idea: wallets, bank counters, bills, phones, food baskets, savings jars, charts, shields, houses and calendars.
- Use a scene's narrated setting rather than repeating one generic room. Supported setting families include home, shop, bank, office, street, neutral room and graphic explainer.
- Characters are selected from the narrated roles where possible (for example, worker, parent, shopkeeper, banker, student or friend). Supporting characters are added when the script describes social relationships or pressure.
- A character must perform a visible action connected to the narration: receive, inspect, compare, choose, pay, save, protect, warn, explain or celebrate.
- Avoid static full-scene holds, arbitrary camera zoom loops, decorative motion unrelated to the lesson, and text-only storytelling.

## Timing and animation contract

- Kokoro is the sole narration engine.
- The timed storyboard produced after Kokoro synthesis is the timing source of truth.
- Visual actions use finite start/end times where appropriate. The manifest clamps surviving action lifetimes to the final Kokoro-timed scene duration.
- Nested motion, interaction and walking cycles are converted to Remotion frames using the configured FPS.
- Word-highlight captions require genuine Kokoro token timestamps. Phrase-level fallback captions are not relabelled as word timing; the karaoke manifest gate rejects them.
- Captions show no more than three adjacent words, with the active word highlighted.
- Transitions, props and character performances must remain synchronized with narration and scene boundaries.

## Quality gates

A production candidate must pass:
1. Script, financial-source and disclaimer validation.
2. Kokoro audio integrity, duration and timing checks.
3. Storyboard and Remotion manifest validation.
4. Remotion type-check and complete render.
5. Video dimensions, frame rate, audio stream and duration-alignment checks.
6. Caption validation and visible/spoken/description disclaimer checks.
7. Rendered-frame inspection for setting relevance, character performance, prop clarity, composition, overlaps and visual variety.
8. Originality and asset-rights checks.

A successful unit test or type-check is not visual approval. A video is not considered ready until the complete render is inspected. No automated workflow may publish a candidate that has not passed these gates.
