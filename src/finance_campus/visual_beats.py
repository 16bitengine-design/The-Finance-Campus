"""Normalize authored storyboard action timing after Kokoro narration is measured."""
from __future__ import annotations

import copy
import math
from typing import Any

BEAT_SECONDS = 1.8


def enrich_storyboard_with_visual_beats(
    storyboard: dict[str, Any], *, beat_seconds: float = BEAT_SECONDS,
) -> dict[str, Any]:
    """Preserve authored story actions and clamp every lifetime to the final scene.

    The storyboard builder owns character casting, prop selection, composition and
    choreography. This pass preserves those authored choices, clamps their timing,
    and adds restrained, continuous character/prop motion so long narration beats do
    not freeze after their initial draw.
    """
    if not math.isfinite(beat_seconds) or not 1.0 <= beat_seconds <= 3.0:
        raise ValueError("beat_seconds must be between 1 and 3 seconds")
    result = copy.deepcopy(storyboard)
    for scene in result.get("scenes", []):
        duration = float(scene.get("duration_seconds", 0))
        if not math.isfinite(duration) or duration <= 0:
            continue
        if duration > 3.0:
            raise ValueError(f"Scene {scene.get('id', '<unknown>')} exceeds the 3-second maximum")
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

            if element.get("type") in {"wallet", "money_note", "savings_jar", "coin", "house", "phone", "bank", "shield", "calendar", "chart", "basket"}:
                phase = (len(bounded_elements) % 4) * 0.19
                element["idle_animation"] = {
                    "start_seconds": min(duration, start + max(0.45, float(element.get("draw_seconds", 0.6)))),
                    "end_seconds": duration,
                    "cycle_seconds": beat_seconds,
                    "phase_seconds": phase,
                    "amplitude": 5.0 if element.get("type") in {"person", "character"} else 3.0,
                }
            if isinstance(element.get("gesture_beats"), list):
                bounded_gestures = []
                for gesture in element["gesture_beats"]:
                    if not isinstance(gesture, dict):
                        continue
                    times = {
                        key: float(gesture[key])
                        for key in ("start_seconds", "peak_seconds", "return_start_seconds", "end_seconds")
                    }
                    if not all(math.isfinite(value) for value in times.values()):
                        raise ValueError("Storyboard gesture beat has non-finite timing")
                    start = max(0.0, times["start_seconds"])
                    peak = max(start, times["peak_seconds"])
                    return_start = max(peak, times["return_start_seconds"])
                    end = min(duration, times["end_seconds"])
                    if start >= duration or peak >= duration or return_start >= duration or end <= return_start:
                        continue
                    gesture.update({
                        "start_seconds": start,
                        "peak_seconds": peak,
                        "return_start_seconds": return_start,
                        "end_seconds": end,
                    })
                    bounded_gestures.append(gesture)
                element["gesture_beats"] = bounded_gestures

            bounded_elements.append(element)

        scene["elements"] = bounded_elements
        scene["visual_beat_interval_seconds"] = beat_seconds
        scene["visual_beat_count"] = max(1, math.ceil(duration / beat_seconds))
    return result
