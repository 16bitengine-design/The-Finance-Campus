"""Normalize authored storyboard action timing after Kokoro narration is measured."""
from __future__ import annotations

import copy
import math
from typing import Any

BEAT_SECONDS = 2.2


def enrich_storyboard_with_visual_beats(
    storyboard: dict[str, Any], *, beat_seconds: float = BEAT_SECONDS,
) -> dict[str, Any]:
    """Preserve authored story actions and clamp every lifetime to the final scene.

    The storyboard builder owns character casting, prop selection, composition and
    choreography. This timing pass must never invent repeated generic characters or
    props: it only protects authored actions from overrunning the final Kokoro timing.
    """
    if not math.isfinite(beat_seconds) or not 1.0 <= beat_seconds <= 3.0:
        raise ValueError("beat_seconds must be between 1 and 3 seconds")
    result = copy.deepcopy(storyboard)
    for scene in result.get("scenes", []):
        duration = float(scene.get("duration_seconds", 0))
        if not math.isfinite(duration) or duration <= 0:
            continue
        elements = scene.setdefault("elements", [])
        bounded_elements = []
        for element in elements:
            start = float(element.get("start_seconds", 0))
            if not math.isfinite(start) or start < 0 or start >= duration:
                continue

            existing_end = element.get("end_seconds")
            if existing_end is not None:
                proposed_end = float(existing_end)
                if not math.isfinite(proposed_end):
                    raise ValueError("Storyboard action has non-finite end_seconds")
                bounded_end = min(duration, proposed_end)
                if bounded_end > start:
                    element["end_seconds"] = bounded_end
                else:
                    element.pop("end_seconds", None)

            for motion_key in ("motion", "interaction_animation", "walk_cycle", "open_animation"):
                motion = element.get(motion_key)
                if not isinstance(motion, dict):
                    continue
                motion_start = max(0.0, float(motion.get("start_seconds", start)))
                motion_end = min(duration, float(motion.get("end_seconds", duration)))
                if not math.isfinite(motion_start) or not math.isfinite(motion_end):
                    raise ValueError(f"Storyboard {motion_key} has non-finite timing")
                if motion_start >= duration or motion_end <= motion_start:
                    element.pop(motion_key, None)
                    continue
                motion["start_seconds"] = motion_start
                motion["end_seconds"] = motion_end

            bounded_elements.append(element)

        scene["elements"] = bounded_elements
        authored_beats = {
            math.floor(float(item.get("start_seconds", 0)) / beat_seconds)
            for item in bounded_elements
        }
        scene["visual_beat_interval_seconds"] = beat_seconds
        scene["visual_beat_count"] = len(authored_beats)
    return result
