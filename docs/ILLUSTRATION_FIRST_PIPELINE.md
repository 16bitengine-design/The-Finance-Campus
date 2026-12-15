# Illustration-first cartoon production pipeline

## Visual target

Every Finance Campus video is a directed, colourful 2D cartoon story. Characters have stable identities, expressive faces, distinct clothing, believable gestures and purposeful interactions with the environment and financial props. The setting and artwork must explain the exact narrated idea.

The official visual contract is docs/BRIGHT_2D_CARTOON_VISUAL_SYSTEM.md. Remotion is the only production renderer; Kokoro is the only approved narration engine.

## Scene architecture

A scene is composed as meaningful visual layers:

1. **Environment:** a story-specific home, shop, bank, office, street, school, business or graphic stage.
2. **Characters:** original recurring people with stable IDs, expressive poses and visible actions.
3. **Props:** large, recognizable objects that the characters handle and use.
4. **Motion graphics:** short labels, charts, comparisons, numbers and process diagrams.
5. **Captions:** a reserved safe area that never hides faces, hands or important actions.

Every scene must state its visual intention, environment, characters, props, action beats and the visible consequence of the narrated idea.

## Character and prop continuity

Character IDs remain stable within a production. Their identity, skin tone, hair, clothing and silhouette remain consistent when they return. Expressions, gaze, posture and gestures change to perform the story.

Characters must interact with relevant props. A posed character beside floating icons is insufficient. Money and objects should move from a visible origin to a destination when the narration describes a transaction, decision or process. Missing required assets must fail the scene build rather than silently falling back to generic placeholders.

## Animation rules

- Map meaningful narration beats to visible actions, reactions, decisions or consequences.
- Use the final Kokoro-timed storyboard as the source of truth for scene and action timing.
- Animate faces, hands, bodies and objects with clear starts, paths and destinations.
- Use multiple characters when a story includes another person or a social interaction.
- Vary scene settings and compositions to fit the lesson.
- Use motivated cuts, close-ups, reaction shots, object reveals, graphic interludes and continuity-preserving transitions.
- Do not substitute random movement, automatic zoom loops, static full-scene holds or text-only slides for authored storytelling.
- Use genuine Kokoro token timing for word highlighting; never invent word timings.

## Production flow

research and script validation -> storyboard and visual direction -> character/prop/environment plan -> Kokoro narration -> timed storyboard -> Remotion manifest -> complete Remotion render -> FFmpeg and project QC -> rendered-frame/audio review -> release approval

The final Remotion manifest contains the scene timeline, narration assets, captions, character actions, prop interactions, motion paths and transitions. All timing must remain within final scene boundaries.

## Release gate

A technical pass is not a visual pass. Inspect the complete video and review frames with the actual narration. Check character acting, environment relevance, prop interactions, visual variety, caption legibility, overlaps, timing, audio and disclaimer presence. Publishing remains disabled until the production pipeline passes and the visual standard is approved.

## Cost and originality

Use original artwork and appropriately licensed assets. Do not copy reference characters, compositions, scripts, music, logos or footage. Record asset provenance and commercial-use rights in production/asset-register.json. Do not introduce paid APIs, assets or compute without explicit approval. If available resources cannot produce the required quality, report the limitation rather than disguising placeholder artwork as finished work.
