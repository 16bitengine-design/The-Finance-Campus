# Fast-Paced Editing and Karaoke Captions

This is a mandatory production standard for every Finance Campus video. It supersedes
slow slideshow-like scene pacing and paragraph-style subtitle blocks.

## Visual rhythm

- Target a meaningful visual beat every 1–2 seconds.
- Hard maximum between visual reframings/cuts: 3 seconds.
- A storyboard scene may contain several shots; a scene boundary is not the same as
  a shot boundary.
- Use purposeful wide shots, character close-ups, prop/detail shots, counter-shots,
  camera pushes, pans, gestures, reactions and progressive prop/illustration reveals.
- Characters must continue acting while the camera changes. Do not treat camera zoom
  alone as a substitute for story actions.
- Keep the visual event connected to the exact narration being spoken.
- Avoid holding a fully composed illustration unchanged while a long paragraph is read.

The Remotion renderer does not run an automatic zoom/reframing loop. It uses
progressive character and prop animation, authored room-versus-graphic environments,
and short graphic-wipe transitions between storyboard scenes. Storyboard authors must
supply meaningful character performances and prop/action changes tied to the narration.
A camera move is allowed only when it clarifies the action; it must never be used to
pretend that an unchanged illustration is animated.

## Captions

- Display no more than three words at once; one or two words are acceptable when the
  spoken rhythm or phrase boundary calls for it.
- Preserve a separate start/end timestamp for every spoken word.
- Highlight the currently spoken word; move the highlight as the narration advances.
- Keep the caption group readable, high contrast and clear of important character action.
- Never render a full sentence or paragraph as a single caption block in karaoke mode.
- Never invent word timing by dividing a phrase duration evenly.

Kokoro token timestamps are the source of word timing. If the selected Kokoro output
does not provide sufficiently complete token timestamps, the Remotion karaoke manifest
must reject that render rather than pretending phrase timing is word-accurate. This is
a quality failure to fix, not permission to publish paragraph captions.

## Release checks

A render is not eligible for human visual approval until automated checks confirm:

1. Every karaoke SRT cue contains exactly one token.
2. Cue timestamps are chronological, non-overlapping and within narration duration.
3. The Remotion caption renderer displays at most three adjacent words and highlights
   the active word using that word's own Kokoro timing.
4. The manifest-driven Remotion shot framing changes at intervals shorter than three
   seconds.
5. The final MP4 contains the actual Kokoro narration audio and passes playback/QC.

The active Remotion composition must meet these requirements using the final Kokoro-timed
storyboard. A successful technical render is not proof of visual pacing or story quality.
