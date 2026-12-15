# Official 2D Cartoon Explainer Visual System

This is the single authoritative visual specification for The Finance Campus. It defines an original, polished, colourful 2D cartoon explainer identity for financial education. The reference clips are used only to understand high-level visual principles. All characters, artwork, props, layouts, scene choreography, graphics, scripts and sound must be original or appropriately licensed.

## Renderer and production identity

- Remotion is the sole production renderer.
- FinanceCampusNarratedProduction is the only registered production composition.
- The composition consumes the final production manifest generated from the storyboard timed against Kokoro narration.
- There is one official art direction and one production entry point. Experimental or retired compositions must not be selectable as production alternatives.
- Publishing remains disabled until a complete video has passed technical validation and visual/audio review.

## Art direction

Create a lively, premium 2D cartoon world with:

- Expressive original characters, readable faces, confident dark outlines and clear silhouettes.
- Rounded, slightly exaggerated shapes that remain polished and suitable for a broad teen/adult audience.
- Richly furnished and story-specific environments: homes, shops, banks, offices, streets, schools, small businesses and community spaces.
- A bright, balanced palette using sky blue, lavender, navy, teal, coral, yellow, cream, white and ink. Keep accent choices within this approved palette, with dark ink outlines for clarity.
- Layered backgrounds, foreground props, environmental details, depth and strong composition.
- Bold, high-contrast display typography integrated into selected story moments. Keep text short and readable; use outlines and shadows only when they improve legibility.
- Graphic explainer interludes for key numbers, comparisons, processes and financial concepts, visually connected to the character story.

Do not make every scene a furnished room. Choose the setting, palette and composition to fit the exact lesson and vary them throughout a video.

## Character system

- Build an original recurring cast with stable character IDs, silhouettes, skin tones, hair, clothing and accessories.
- Choose characters according to the story roles: workers, parents, students, customers, shopkeepers, bankers, entrepreneurs, friends and other people relevant to the lesson.
- Use more than one character when a scene involves interaction, disagreement, influence, support, comparison or a transaction.
- Characters are actors in the story, not static mascots or a presenter avatar.
- Show facial expressions, eye direction, hand gestures, body movement, walking, reactions and changes in posture.
- Characters must physically interact with relevant objects: reach for a wallet, hand over money, receive a payslip, compare products, deposit savings, inspect a bill, ask a bank employee a question or demonstrate another action described by the narration.
- Preserve character identity when the same person returns in later scenes.

## Props and visual storytelling

Use large, recognizable props that make the financial idea visible: wallets, purses, cash envelopes, payslips, bills, receipts, phones, price tags, shopping baskets, savings jars, bank counters, cards, loan documents, calendars, houses, vehicles, tools, charts and business stock.

Every important prop should have a narrative purpose. When the narration describes money moving, show its origin and destination. When it describes a choice, show the alternatives and the consequence. When it describes a process, animate the stages in order. Use visual metaphors only when they clarify the financial principle.

## Pacing, editing and transitions

- Plan meaningful visual changes around the narration, generally every 1–2 seconds; never leave an unchanged visual running for more than 3 seconds unless a deliberate pause is necessary.
- Use motivated cuts, close-ups, reaction shots, prop reveals, graphic interludes, match cuts, object-led transitions and purposeful camera movement.
- Animate characters and props progressively. Do not reveal a fully finished illustration at the start and leave it static while the narrator explains.
- Do not use arbitrary automatic zoom loops, random movement or decorative effects as substitutes for authored action.
- Keep scene continuity where it helps the audience understand a sequence; change the composition when the lesson changes.

## Typography and captions

- Display text should emphasize only key words, short phrases, numbers and labels. It must not replace the illustration.
- Spoken captions are separate from display typography. Keep caption groups short, with no more than three adjacent words visible at once.
- Highlight the currently spoken word only when genuine token-level timing is available from the Kokoro pipeline.
- Never fabricate word timing by dividing a phrase or sentence duration.
- Preserve safe areas and contrast in both 9:16 and 16:9 formats.

## Audio and synchronization

Kokoro TTS is the required narration engine. Select suitable approved male or female voices and preserve consistent voices for recurring characters when dialogue is used. Narration, character acting, prop movement, transitions and captions must share the same final timing source. Music and sound effects must be original or have documented commercial-use rights.

## Output formats

- Shorts and TikTok: vertical 9:16, 1080 × 1920, typically 45–90 seconds.
- YouTube long-form: horizontal 16:9, 1920 × 1080, typically 5–10 minutes.
- Deliver at 30 FPS unless a validated platform requirement dictates otherwise.
- Recompose scenes for each aspect ratio; do not merely crop away faces, props or important text.

## Required quality gates

Every production candidate must pass:

1. Financial research, script, source and calculation validation.
2. Spoken, on-screen and description disclaimer checks.
3. Kokoro audio integrity and narration-timing checks.
4. Storyboard completeness and visual-intention checks.
5. Remotion manifest validation, including finite scene/action timing.
6. Complete Remotion render and media integrity checks.
7. Caption synchronization, legibility and safe-area checks.
8. Frame-by-frame review for character performance, setting relevance, prop interaction, composition, overlaps, pacing and visual variety.
9. Originality, asset provenance and commercial-use rights checks.

A successful test, type-check, character preview or technical render is not visual approval. The finished video must be inspected with its actual narration. Publishing must remain disabled until the end-to-end pipeline and release gates are approved.

## Copyright and originality

Do not reproduce reference characters, faces, clothing, logos, distinctive poses, exact compositions, scene sequences, scripts, footage, music or sound effects. Do not copy third-party code or assets unless the licence expressly permits the intended commercial use and all obligations are met. Maintain provenance and rights information in production/asset-register.json. Unknown or incompatible rights block release.
