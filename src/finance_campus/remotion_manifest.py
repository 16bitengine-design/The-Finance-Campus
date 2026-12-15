"""Create a renderer-neutral, narration-locked manifest for Remotion.

The manifest is an explicit contract between Kokoro's timed storyboard and the
cinematic renderer. All timing is expressed in seconds and frames; no timing is
inferred from scene text or estimated word counts.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

_SRT_TIME = re.compile(r"^(\d{2}):(\d{2}):(\d{2}),(\d{3})$")


def _seconds(value: str) -> float:
    match = _SRT_TIME.match(value.strip())
    if not match:
        raise ValueError(f"Invalid SRT timestamp: {value!r}")
    hours, minutes, seconds, millis = (int(part) for part in match.groups())
    return hours * 3600 + minutes * 60 + seconds + millis / 1000


def read_caption_cues(path: str | Path) -> list[dict[str, Any]]:
    """Read SRT cues without fabricating or stretching their supplied timings."""
    raw = Path(path).read_text(encoding="utf-8").strip()
    if not raw:
        raise ValueError("Caption file is empty")
    cues: list[dict[str, Any]] = []
    for block in re.split(r"\n\s*\n", raw):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].strip().isdigit():
            raise ValueError("Malformed SRT cue block")
        timing = re.fullmatch(r"(.+?)\s+-->\s+(.+)", lines[1].strip())
        if not timing:
            raise ValueError("Malformed SRT cue timing")
        start, end = _seconds(timing.group(1)), _seconds(timing.group(2))
        text = "\n".join(lines[2:]).strip()
        if not text or start < 0 or end <= start:
            raise ValueError("SRT cues require text and positive ordered timing")
        if len(text.split()) != 1:
            raise ValueError(
                "Karaoke captions require one genuine word-timed token per SRT cue; "
                "phrase-level fallback captions cannot be rendered as word highlights"
            )
        if cues and start < cues[-1]["end_seconds"]:
            raise ValueError("SRT cues must be chronological and non-overlapping")
        cues.append({"start_seconds": start, "end_seconds": end, "text": text})
    return cues


def _camera_beats(
    actions: list[dict[str, Any]], *, duration_frames: int, fps: int,
    coordinate_width: int, coordinate_height: int, interval_seconds: float,
) -> list[dict[str, Any]]:
    """Create narration-paced reframing beats around the scene's authored visuals."""
    if not math.isfinite(interval_seconds) or not 1.0 <= interval_seconds <= 3.0:
        interval_seconds = 1.8
    focus_types = {"person", "character", "wallet", "money_note", "savings_jar", "coin",
                   "house", "phone", "bank", "shield", "calendar", "chart", "basket"}
    candidates = []
    for action in actions:
        if action.get("type") not in focus_types:
            continue
        x = float(action.get("x", action.get("cx", 0)))
        y = float(action.get("y", action.get("cy", 0)))
        width = float(action.get("width", 0))
        height = float(action.get("height", 0))
        radius = float(action.get("r", 0))
        if action.get("type") in {"coin"} and width == 0:
            width = height = radius * 2
        candidates.append({
            "type": action["type"],
            "start_frame": int(action.get("start_frame", 0)),
            "focus_x": max(0.0, min(float(coordinate_width), x + width / 2)),
            "focus_y": max(0.0, min(float(coordinate_height), y + height / 2)),
        })
    if not candidates:
        return [{"frame": 0, "focus_x": coordinate_width / 2,
                 "focus_y": coordinate_height / 2, "zoom": 1.0}]
    candidates.sort(key=lambda item: item["start_frame"])
    character = next((item for item in candidates if item["type"] in {"person", "character"}), None)
    for item in candidates:
        if character is not None and item is not character:
            # Keep the protagonist and the prop they are interacting with in the same shot.
            item["focus_x"] = (character["focus_x"] + item["focus_x"]) / 2
            item["focus_y"] = (character["focus_y"] + item["focus_y"]) / 2
    beats = [{"frame": 0, "focus_x": coordinate_width / 2,
              "focus_y": coordinate_height / 2, "zoom": 1.0}]
    interval_frames = max(1, round(interval_seconds * fps))
    beat_index = 0
    for frame in range(interval_frames, duration_frames, interval_frames):
        eligible = [item for item in candidates if item["start_frame"] <= frame]
        if not eligible:
            continue
        target = eligible[(beat_index) % len(eligible)]
        zoom = 1.08 if beat_index % 2 == 0 else 1.11
        beats.append({"frame": frame, "focus_x": target["focus_x"],
                      "focus_y": target["focus_y"], "zoom": zoom})
        beat_index += 1
    return beats


def build_remotion_manifest(
    storyboard: dict[str, Any],
    *,
    audio_path: str | Path,
    captions_path: str | Path,
    video_format: str,
    fps: int = 30,
    transition_seconds: float = 0.25,
) -> dict[str, Any]:
    """Map a Kokoro-timed storyboard into deterministic Remotion scene tracks."""
    if video_format not in {"short", "long"}:
        raise ValueError("video_format must be 'short' or 'long'")
    if isinstance(fps, bool) or fps < 1:
        raise ValueError("fps must be a positive integer")
    if not math.isfinite(transition_seconds) or transition_seconds < 0:
        raise ValueError("transition_seconds must be finite and non-negative")
    scenes = storyboard.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("Timed storyboard must contain scenes")

    cues = read_caption_cues(captions_path)
    audio = Path(audio_path)
    if not audio.is_file() or audio.stat().st_size == 0:
        raise ValueError("Narration audio file is missing or empty")

    width, height = (1080, 1920) if video_format == "short" else (1920, 1080)
    canvas = storyboard.get("canvas", {})
    coordinate_width = int(canvas.get("width", 1000))
    coordinate_height = int(canvas.get("height", 1778 if video_format == "short" else 1000))
    if coordinate_width <= 0 or coordinate_height <= 0:
        raise ValueError("Storyboard canvas dimensions must be positive")
    cursor_frames = 0
    transition_frames = round(transition_seconds * fps)
    tracks: list[dict[str, Any]] = []
    for index, scene in enumerate(scenes):
        duration = float(scene.get("duration_seconds", 0))
        speech = float(scene.get("narration_audio_seconds", 0))
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError(f"Scene {index} has invalid duration_seconds")
        if not math.isfinite(speech) or speech <= 0 or speech > duration + 0.001:
            raise ValueError(f"Scene {index} has invalid narration_audio_seconds")
        elements = scene.get("elements")
        if not isinstance(elements, list) or not elements:
            raise ValueError(f"Scene {index} has no visual elements")
        actions = []
        for element_index, element in enumerate(elements):
            if not isinstance(element, dict) or not isinstance(element.get("type"), str):
                raise TypeError(f"Scene {index} element {element_index} is malformed")
            action = dict(element)
            local_start = float(action.get("start_seconds", 0.0))
            draw_duration = float(action.get("draw_seconds", 0.6))
            if not math.isfinite(local_start) or local_start < 0 or local_start > duration:
                raise ValueError(f"Scene {index} element {element_index} starts outside the scene")
            if not math.isfinite(draw_duration) or draw_duration <= 0:
                raise ValueError(f"Scene {index} element {element_index} has invalid draw_seconds")
            action["start_frame"] = round(local_start * fps)
            action["draw_frames"] = max(1, round(draw_duration * fps))
            if "end_seconds" in action:
                end_value = float(action["end_seconds"])
                if not math.isfinite(end_value):
                    raise ValueError(
                        f"Scene {index} element {element_index} has non-finite end_seconds"
                    )
                # Draft storyboards can be shortened after Kokoro synthesis.
                # Clamp a lingering action to the final timed scene boundary;
                # discard its lifetime if it would end before it starts.
                end_value = min(duration, end_value)
                if end_value <= local_start:
                    action.pop("end_seconds", None)
                else:
                    action["end_seconds"] = end_value
                    action["end_frame"] = round(end_value * fps)
            for motion_key in ("motion", "interaction_animation", "walk_cycle", "open_animation", "idle_animation"):
                motion = action.get(motion_key)
                if isinstance(motion, dict):
                    normalized = dict(motion)
                    motion_start = float(normalized.get("start_seconds", local_start))
                    motion_end = float(normalized.get("end_seconds", duration))
                    if not math.isfinite(motion_start) or not math.isfinite(motion_end):
                        raise ValueError(f"Scene {index} {motion_key} has non-finite timing")
                    motion_start = max(0.0, motion_start)
                    motion_end = min(duration, motion_end)
                    if motion_start >= duration or motion_end <= motion_start:
                        action.pop(motion_key, None)
                        continue
                    normalized["start_seconds"] = motion_start
                    normalized["end_seconds"] = motion_end
                    normalized["start_frame"] = round(motion_start * fps)
                    normalized["end_frame"] = round(motion_end * fps)
                    if "cycle_seconds" in normalized:
                        cycle_seconds = float(normalized.pop("cycle_seconds"))
                        if not math.isfinite(cycle_seconds) or cycle_seconds <= 0:
                            raise ValueError(f"Scene {index} {motion_key}.cycle_seconds must be positive")
                        normalized["cycle_frames"] = max(1, math.ceil(cycle_seconds * fps))
                    if "phase_seconds" in normalized:
                        phase_seconds = float(normalized.pop("phase_seconds"))
                        if not math.isfinite(phase_seconds):
                            raise ValueError(f"Scene {index} {motion_key}.phase_seconds must be finite")
                        normalized["phase_frames"] = round(phase_seconds * fps)
                    if motion_key == "interaction_animation" and "return_start_seconds" in normalized:
                        raw_return_start = float(normalized["return_start_seconds"])
                        raw_return_end = float(normalized.get("return_end_seconds", raw_return_start))
                        if not math.isfinite(raw_return_start) or not math.isfinite(raw_return_end):
                            raise ValueError(f"Scene {index} interaction return timing must be finite")
                        return_start = min(duration, raw_return_start)
                        return_end = min(duration, raw_return_end)
                        if return_end > return_start:
                            normalized["return_start_seconds"] = return_start
                            normalized["return_end_seconds"] = return_end
                            normalized["return_start_frame"] = round(return_start * fps)
                            normalized["return_end_frame"] = round(return_end * fps)
                        else:
                            normalized.pop("return_start_seconds", None)
                            normalized.pop("return_end_seconds", None)
                    action[motion_key] = normalized
            if isinstance(action.get("gesture_beats"), list):
                normalized_gestures = []
                for gesture in action["gesture_beats"]:
                    if not isinstance(gesture, dict):
                        continue
                    times = {key: float(gesture[key]) for key in (
                        "start_seconds", "peak_seconds", "return_start_seconds", "end_seconds"
                    )}
                    if not all(math.isfinite(value) for value in times.values()):
                        raise ValueError(f"Scene {index} has non-finite gesture timing")
                    start = max(0.0, times["start_seconds"])
                    peak = min(duration, max(start, times["peak_seconds"]))
                    return_start = min(duration, max(peak, times["return_start_seconds"]))
                    end = min(duration, times["end_seconds"])
                    if start >= duration or peak >= duration or return_start >= duration or end <= return_start:
                        continue
                    normalized_gesture = dict(gesture)
                    normalized_gesture.update({
                        "start_seconds": start, "peak_seconds": peak,
                        "return_start_seconds": return_start, "end_seconds": end,
                        "start_frame": round(start * fps), "peak_frame": round(peak * fps),
                        "return_start_frame": round(return_start * fps),
                        "end_frame": round(end * fps),
                    })
                    normalized_gestures.append(normalized_gesture)
                action["gesture_beats"] = normalized_gestures
            actions.append(action)
        scene_frames = round(duration * fps)
        camera_beats = _camera_beats(
            actions, duration_frames=scene_frames, fps=fps,
            coordinate_width=coordinate_width, coordinate_height=coordinate_height,
            interval_seconds=float(scene.get("visual_beat_interval_seconds", 1.8)),
        )
        tracks.append({
            "id": str(scene.get("id", f"scene-{index + 1}")),
            "start_frame": cursor_frames,
            "start_seconds": round(cursor_frames / fps, 6),
            "duration_frames": scene_frames,
            "duration_seconds": duration,
            "narration_audio_seconds": speech,
            "narration": str(scene.get("narration", "")),
            "visual_intent": str(scene.get("visual_intent", "")),
            "environment": str(scene.get("environment", "room")),
            "camera_beats": camera_beats,
            "character_performance_required": bool(scene.get("character_performance_required", False)),
            "actions": actions,
        })
        cursor_frames += scene_frames
        if index < len(scenes) - 1:
            cursor_frames += transition_frames

    return {
        "schema_version": 1,
        "renderer": "remotion",
        "brand": "The Finance Campus",
        "visual_style": "bright_2d_cartoon_explainer",
        "fps": fps,
        "width": width,
        "height": height,
        "coordinate_width": coordinate_width,
        "coordinate_height": coordinate_height,
        "duration_frames": cursor_frames,
        "duration_seconds": round(cursor_frames / fps, 6),
        "audio": {
            "path": str(audio.resolve()),
            "sample_rate": 24000,
            "channels": 1,
        },
        "caption_mode": "three_word_karaoke",
        "captions": cues,
        "scenes": tracks,
    }


def write_remotion_manifest(manifest: dict[str, Any], output_path: str | Path) -> Path:
    """Atomically write the validated renderer handoff JSON."""
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(destination)
    return destination
