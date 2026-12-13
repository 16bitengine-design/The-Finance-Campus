# Finance Campus Remotion renderer

This is the first web-rendering layer for the hybrid animation system.

## Included

- **Remotion:** deterministic frame-based composition and MP4 rendering.
- **Rough.js:** optional authored SVG illustration primitives for selected explanatory details; not the default channel look.
- **SVG stroke drawing:** progressive path reveals through normalized path length and animated dash offset.
- **Canvas 2D:** frame-indexed drawing for moving objects and scene effects. Animation is derived from the Remotion frame number, not wall-clock time.

## Setup

Requires Node.js 20 or newer.

```bash
cd renderer/remotion
npm install
npm run typecheck
npm run compositions
npm run render:demo
```

Open the interactive preview with `npm run studio`.

## Important limitations

The included composition is an integration smoke-test, not an approved production visual. The Rough.js example uses authored vector paths; production artwork must be art-directed scene by scene. Canvas drawing is currently a deterministic demo layer, not yet the multi-character compositor. No generic demo asset should be mistaken for final visual quality.

Remotion rendering is not yet connected to the Python production pipeline or Kokoro audio. The legacy renderer remains active until the hybrid renderer passes end-to-end tests and human visual review.


## Official visual identity: dark cinematic psychological finance

The entire channel uses dark cinematic animated storytelling: near-black, charcoal and deep-brown environments; glowing amber/gold character linework; dramatic spotlights, soft haze, floating embers and bold warm-white/yellow captions. Characters are expressive, consistent across scenes and actively perform the narrated action. Use symbolic metaphors (collars, chains, cages, mirrors, storms, shields, battlefields, stairs and open doors) to make psychological money patterns visible.

The editorial subject is finance through human psychology: identity, scarcity, status, comparison, impulse, debt avoidance, habits, discipline, self-trust and agency. Narration fuses preacher-like conviction, motivational energy, statesperson-like rhetoric, superheroic agency, villain-strategist intensity, general-like command and entrepreneurial ownership. It must remain educational, evidence-led, nonpartisan and non-shaming.

Render the direction-setting composition with:

```bash
npm run studio
npm run render:psychological
```

The production storyboard and Pillow/FFmpeg renderer also carry the new style identifier and apply a deterministic dark/amber cinematic grade. The Remotion composition is still a visual prototype until its animation beats are aligned with actual Kokoro narration and reviewed. No publishing is enabled by this change.
