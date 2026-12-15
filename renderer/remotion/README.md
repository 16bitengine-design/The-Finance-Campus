# Remotion production renderer

This directory contains the only registered production composition for The Finance Campus. The authoritative visual identity is defined in docs/BRIGHT_2D_CARTOON_VISUAL_SYSTEM.md.

## Setup

Requires Node.js 20 or newer.

```bash
cd renderer/remotion
npm install
npm run typecheck
npm run compositions
npm run studio
```

## Production composition

FinanceCampusNarratedProduction consumes the final Remotion manifest exported by the Python production pipeline. Its scene timing, character actions, prop interactions, transitions and caption cues are derived from the storyboard after Kokoro narration timing has been applied.

The root composition intentionally registers only FinanceCampusNarratedProduction. There are no sample, monochrome, whiteboard or alternate-style compositions available for production selection.

## Release requirements

A type-check or Studio preview is not a production approval. The full Kokoro-to-Remotion production workflow must render a complete video, pass media and disclaimer checks, and provide review frames. Inspect the actual video with its narration before approving it. Publishing remains disabled until the complete release path is validated.
