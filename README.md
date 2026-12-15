# The Finance Campus

The Finance Campus is an English-language financial education channel for global audiences, including Uganda and East Africa. It publishes clear, engaging lessons about everyday money decisions, banking, saving, debt, investing fundamentals, insurance, financial safety, entrepreneurship and long-term financial wellbeing.

## Official video identity

The single approved visual identity is a colourful, polished 2D cartoon explainer style:

- Expressive original characters with confident dark outlines, readable silhouettes and distinctive clothing.
- Richly illustrated homes, shops, banks, workplaces, streets and other settings chosen to fit each story.
- Large, recognizable financial props that characters handle and use.
- Purposeful character acting, facial reactions, gestures, object interactions and movement synchronized to the narration.
- Bright, balanced colours, clear typography, graphic emphasis and motivated transitions.
- Multiple characters when the story requires them; no static presenter or narrator avatar.
- The visual track must explain the spoken lesson. Text-only slides and static full-scene reveals are not acceptable.

The authoritative visual contract is docs/BRIGHT_2D_CARTOON_VISUAL_SYSTEM.md. The style is implemented clean-room: reference clips inform high-level principles only. Do not copy their characters, artwork, compositions, scripts, logos, footage, music or distinctive expression.

## Production architecture

- Remotion is the sole registered production composition and default renderer.
- Kokoro TTS is the required narration engine.
- The final Remotion manifest must be built from the actual Kokoro-timed storyboard and narration assets.
- Character performances, props, transitions and captions must follow the final scene timeline.
- Python orchestrates research, scripts, storyboards, narration, validation and rendering.
- FFmpeg performs final media inspection and encoding checks.

See the visual system contract, renderer architecture, fast-paced editing and captions, and final video QC documentation.

## Financial accuracy and audience trust

Every video must include:
1. A spoken disclaimer.
2. A readable on-screen disclaimer.
3. A disclaimer in the platform description.

Content is educational, not personalized financial, investment, tax or legal advice. Viewers should consult qualified professionals about their circumstances. Financial claims require reputable sources; calculations are independently verified; hypothetical examples are labelled; country-specific rules are clearly identified. No guaranteed investment returns or wealth promises.

## Publishing and release safety

YouTube and TikTok publishing remain disabled until the complete production pipeline has passed end-to-end validation and a finished video has passed visual and audio review. Technical tests alone do not establish visual approval. A video is only counted as published after its public availability is verified.

Credentials belong in environment variables or GitHub Secrets, never in source files. Recoverable failures must be retried safely, duplicate publication must be prevented, and blocking failures must be reported.

## Development

Use the repository's GitHub Actions workflows for repeatable validation. The production renderer must remain Remotion; no retired visual system or unregistered demo composition may become a production fallback. Run Python tests, Ruff, the Remotion TypeScript check, and a complete Kokoro-to-Remotion render before release approval.

## Originality and rights

Every third-party media asset must have documented provenance and appropriate commercial-use rights in production/asset-register.json. CI rejects unregistered media and assets without explicit commercial-use approval. Do not imitate a living person's voice or style or reproduce protected characters. Attribution alone does not grant permission. See the originality and copyright policy.
