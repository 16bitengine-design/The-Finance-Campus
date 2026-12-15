# Authoritative animation renderer architecture

## Production renderer

Remotion is the only registered production composition and the default rendering backend. The project has one authoritative visual system: the colourful 2D cartoon explainer described in docs/BRIGHT_2D_CARTOON_VISUAL_SYSTEM.md.

No legacy renderer, sample composition, whiteboard effect, monochrome treatment or alternative art direction may be selected implicitly or used as a fallback. Any experimental renderer must remain outside the production path and must not be described as release-ready.

## End-to-end data flow

1. Research and approve source-backed financial claims.
2. Generate and validate the script, including geographic scope and hypothetical-example labels.
3. Build a scene-by-scene storyboard with explicit settings, characters, props, visual intentions and action beats.
4. Synthesize narration with Kokoro.
5. Use the final Kokoro scene and token timings as the timing source of truth.
6. Export a validated Remotion manifest containing scene boundaries, narration assets, character identities, poses, expressions, prop interactions, object motion, transitions and caption cues.
7. Render the complete composition in Remotion.
8. Validate the resulting media with FFmpeg and project QC checks.
9. Inspect rendered frames and audio against the narration before release approval.

## Scene and character requirements

- Every scene must have a distinct visual purpose tied to the narrated idea.
- Use environments appropriate to the story: home, shop, bank, office, street or a graphic explainer stage.
- Characters must be original, recognizable and consistent when they recur.
- Characters must act: move, gesture, react, look at relevant objects and physically interact with props.
- Use additional characters when the story involves another person; do not force the same guide into every role.
- Props must be large and recognizable at phone-screen size. Money and other objects should visibly travel from an origin to a destination when the narration describes a transaction or decision.
- Motion must be authored and motivated by the narration. Arbitrary zooms and decorative movement do not count as storytelling.
- Scene transitions must preserve or intentionally change visual continuity.
- Layouts must adapt to vertical 9:16 and horizontal 16:9 without clipping faces, props, titles or captions.

## Narration and captions

Kokoro is the required narration engine. Do not replace it without explicit approval. The renderer must consume the actual timed Kokoro assets. Word-level highlighting is allowed only when genuine token-level timing is available; never fabricate word timings by dividing phrase durations. Captions should remain concise, readable and synchronized to speech.

## Quality and release gates

- Financial research, source references and calculations pass validation.
- Spoken, on-screen and description disclaimers are present.
- Kokoro audio and caption timing are valid.
- The Remotion manifest has finite, in-bounds scene and action timings.
- The complete video renders at the requested dimensions and frame rate.
- FFmpeg confirms valid audio/video streams and complete playback.
- Visual review checks character acting, setting relevance, prop interactions, composition, legibility, scene variety and synchronization.
- Rights and provenance checks pass for all assets.

A passing unit test, character preview, type-check or technical render is not visual approval. Publishing stays disabled until the complete end-to-end video is inspected and approved. Public availability must be verified before any video is recorded as published.

## Local validation

From the repository root:

```bash
python -m pytest -q
ruff check src tests
cd renderer/remotion
npm ci
npm run typecheck
```

The production-validation GitHub Actions workflow performs the full Kokoro-to-Remotion integration run. Use its uploaded video and frame-review artifacts for visual inspection; do not substitute a demo composition for the production render.

## Copyright and asset policy

The reference clips are visual guidance only. Create original characters, artwork, staging, props and scene sequences. Do not copy protected expression, assets, music, scripts, logos or footage. Keep asset provenance and commercial-use rights recorded in production/asset-register.json. Reject any asset with unknown or incompatible rights.
