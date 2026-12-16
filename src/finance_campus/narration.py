"""Kokoro TTS narration synthesis and scene-aligned audio assembly."""
from __future__ import annotations

import json
import math
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import numpy as np

from finance_campus.storyboard import validate_storyboard

SAMPLE_RATE = 24_000
SUPPORTED_VOICES = {
    "af_heart": "female",
    "am_michael": "male",
    "bf_emma": "female",
    "bm_george": "male",
}


def _sentence_groups(text: str, *, min_words: int = 12, max_words: int = 24) -> list[str]:
    """Group complete sentences into natural chunks and split unusually long sentences."""
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]
    if not sentences:
        raise ValueError("Scene narration is empty")
    groups: list[str] = []
    pending: list[str] = []
    count = 0

    def flush() -> None:
        nonlocal pending, count
        if pending:
            groups.append(" ".join(pending))
            pending, count = [], 0

    for sentence in sentences:
        words = sentence.split()
        if len(words) > max_words:
            flush()
            for offset in range(0, len(words), max_words):
                groups.append(" ".join(words[offset:offset + max_words]))
            continue
        if pending and count + len(words) > max_words:
            flush()
        pending.append(sentence)
        count += len(words)
        if count >= min_words and count >= max_words * 0.65:
            flush()

    if pending:
        if groups and count < min_words and len(groups[-1].split()) + count <= max_words:
            groups[-1] += " " + " ".join(pending)
        else:
            flush()
    return groups


def _short_visual_groups(text: str, *, max_words: int = 6) -> list[str]:
    """Split narration into compact, readable beats for scenes no longer than 3s."""
    words = text.split()
    groups: list[str] = []
    current: list[str] = []
    for word in words:
        current.append(word)
        if len(current) >= max_words or (len(current) >= 3 and re.search(r"[.!?]$", word)):
            groups.append(" ".join(current))
            current = []
    if current:
        if groups and len(current) <= 2:
            groups[-1] += " " + " ".join(current)
        else:
            groups.append(" ".join(current))
    return groups


def _audio_array(value: Any) -> np.ndarray:
    if hasattr(value, "detach"):
        value = value.detach().cpu().numpy()
    audio = np.asarray(value, dtype=np.float32).reshape(-1)
    if audio.size == 0 or not np.isfinite(audio).all():
        raise ValueError("Kokoro returned empty or non-finite audio")
    peak = float(np.max(np.abs(audio)))
    rms = float(np.sqrt(np.mean(np.square(audio))))
    if peak < 1e-5 or rms < 1e-6:
        raise ValueError("Kokoro returned silent narration")
    gain = min(0.1 / rms, 0.89 / peak)
    audio = audio * gain
    return audio


def _synthesize_chunk_with_timestamps(
    pipeline: Any, text: str, voice: str, speed: float,
) -> tuple[np.ndarray, list[tuple[str, float, float]]]:
    """Return normalized audio and genuine Kokoro word timings when available."""
    pieces: list[np.ndarray] = []
    timed_words: list[tuple[str, float, float]] = []
    audio_offset = 0.0
    try:
        generated = pipeline(text, voice=voice, speed=speed)
        for item in generated:
            if hasattr(item, "audio"):
                chunk_audio = item.audio
            elif isinstance(item, (tuple, list)) and len(item) >= 3:
                chunk_audio = item[2]
            else:
                raise RuntimeError(
                    "Unexpected Kokoro output; expected a Result with .audio "
                    "or (graphemes, phonemes, audio)"
                )
            if chunk_audio is None:
                continue
            audio = _audio_array(chunk_audio)
            pieces.append(audio)
            tokens = getattr(item, "tokens", None) or []
            for token in tokens:
                word = str(getattr(token, "text", "") or "").strip()
                start = getattr(token, "start_ts", None)
                end = getattr(token, "end_ts", None)
                if not word or start is None or end is None:
                    continue
                try:
                    start_value, end_value = float(start), float(end)
                except (TypeError, ValueError):
                    continue
                if math.isfinite(start_value) and math.isfinite(end_value) and 0 <= start_value < end_value:
                    timed_words.append((word, audio_offset + start_value, audio_offset + end_value))
            audio_offset += len(audio) / SAMPLE_RATE
    except Exception as exc:
        raise RuntimeError(f"Kokoro synthesis failed for narration chunk: {exc}") from exc
    if not pieces:
        raise RuntimeError("Kokoro produced no audio chunks")
    # Kokoro exposes token timestamps for English voices. If timings are absent
    # or materially incomplete, callers must use a truthful phrase-level cue.
    expected_words = max(1, len(text.split()))
    if len(timed_words) < expected_words * 0.8:
        timed_words = []
    return np.concatenate(pieces), timed_words


def _group_timed_words(
    words: list[tuple[str, float, float]], *, max_chars: int = 38, max_words: int = 1,
) -> list[tuple[str, float, float]]:
    """Keep genuine Kokoro word timings separate for karaoke highlighting.

    The renderer groups up to three adjacent word cues visually, while each
    word retains its own start/end timestamps for the active-word highlight.
    """
    del max_chars, max_words
    return list(words)


def _synthesize_chunk(pipeline: Any, text: str, voice: str, speed: float) -> np.ndarray:
    pieces: list[np.ndarray] = []
    try:
        generated = pipeline(text, voice=voice, speed=speed)
        for item in generated:
            # Kokoro 0.9.x yields a Result dataclass with .audio, while
            # older releases/fakes may yield the legacy 3-item tuple.
            if hasattr(item, "audio"):
                chunk_audio = item.audio
            elif isinstance(item, (tuple, list)) and len(item) >= 3:
                chunk_audio = item[2]
            else:
                raise RuntimeError(
                    "Unexpected Kokoro output; expected a Result with .audio "
                    "or (graphemes, phonemes, audio)"
                )
            if chunk_audio is None:
                continue
            pieces.append(_audio_array(chunk_audio))
    except Exception as exc:
        raise RuntimeError(f"Kokoro synthesis failed for narration chunk: {exc}") from exc
    if not pieces:
        raise RuntimeError("Kokoro produced no audio chunks")
    return np.concatenate(pieces)


def _timestamp(seconds: float) -> str:
    milliseconds = max(0, round(seconds * 1000))
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    whole_seconds, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{whole_seconds:02d},{millis:03d}"


def _caption_lines(text: str, width: int = 36) -> str:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) > width and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return "\n".join(lines)


def synthesize_storyboard(
    storyboard: dict[str, Any],
    output_dir: str | Path,
    *,
    voice: str = "am_michael",
    speed: float = 1.0,
    device: str = "auto",
    transition_seconds: float = 0.25,
    scene_tail_seconds: float = 0.35,
    draw_fps: int = 24,
    pipeline_factory: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Synthesize every scene, update its true duration, and write aligned WAV/SRT."""
    errors = validate_storyboard(storyboard)
    if errors:
        raise ValueError("Invalid storyboard: " + "; ".join(errors))
    if voice not in SUPPORTED_VOICES:
        raise ValueError(f"Unsupported Kokoro voice {voice!r}; choose one of {', '.join(SUPPORTED_VOICES)}")
    if not math.isfinite(speed) or not 0.7 <= speed <= 1.3:
        raise ValueError("speed must be between 0.7 and 1.3")
    if not math.isfinite(transition_seconds) or transition_seconds < 0:
        raise ValueError("transition_seconds must be finite and non-negative")
    if not math.isfinite(scene_tail_seconds) or scene_tail_seconds < 0:
        raise ValueError("scene_tail_seconds must be finite and non-negative")
    if draw_fps < 1:
        raise ValueError("draw_fps must be positive")

    if pipeline_factory is None:
        try:
            from kokoro import KPipeline
        except ImportError as exc:
            raise RuntimeError(
                "Kokoro is not installed. Install the optional TTS dependencies with "
                "python -m pip install -e '.[tts]' and install espeak-ng."
            ) from exc
        kwargs: dict[str, Any] = {"lang_code": voice[0]}
        if device != "auto":
            kwargs["device"] = device
        pipeline = KPipeline(**kwargs)
    else:
        pipeline = pipeline_factory(lang_code=voice[0], device=None if device == "auto" else device)

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    updated = {**storyboard, "scenes": []}
    audio_parts: list[np.ndarray] = []
    captions: list[str] = []
    timeline = 0.0
    cue_number = 1
    transition_gap = round(transition_seconds * draw_fps) / draw_fps
    tail_gap = round(scene_tail_seconds * draw_fps) / draw_fps

    visual_segments = [
        (scene, group, beat_index)
        for scene in storyboard["scenes"]
        for beat_index, group in enumerate(_short_visual_groups(str(scene["narration"])))
    ]
    for scene_index, (scene, group, beat_index) in enumerate(visual_segments):
        scene_copy = dict(scene)
        scene_copy["id"] = f"{scene.get('id', 'scene')}-beat-{beat_index + 1:02d}"
        scene_copy["narration"] = group
        scene_copy["elements"] = [dict(item) for item in scene.get("elements", [])]
        for element in scene_copy["elements"]:
            if element.get("type") in {"person", "character"}:
                element["visible"] = bool(element.get("visible", True)) and beat_index == 0
                element.update({"start_seconds": 0.15, "draw_seconds": 0.01, "end_seconds": 1.95})
                for key in ("motion", "interaction_animation", "walk_cycle", "idle_animation",
                            "gesture_beats", "interaction_target", "story_interaction_target"):
                    element.pop(key, None)
            else:
                element["start_seconds"] = min(float(element.get("start_seconds", 0)), 0.45)
                if "end_seconds" in element:
                    element["end_seconds"] = min(float(element["end_seconds"]), 2.85)

        audio, word_timings = _synthesize_chunk_with_timestamps(pipeline, group, voice, speed)
        speech_duration = len(audio) / SAMPLE_RATE
        if speech_duration + tail_gap > 3.0:
            raise RuntimeError(
                f"Visual beat {scene_copy['id']} exceeds the 3-second scene limit "
                f"({speech_duration + tail_gap:.2f}s); shorten this narration beat."
            )
        if word_timings:
            for caption_text, start, end in _group_timed_words(word_timings):
                captions.append(
                    f"{cue_number}\n{_timestamp(timeline + start)} --> "
                    f"{_timestamp(timeline + end)}\n{_caption_lines(caption_text)}\n"
                )
                cue_number += 1
        else:
            captions.append(
                f"{cue_number}\n{_timestamp(timeline)} --> "
                f"{_timestamp(timeline + speech_duration)}\n{_caption_lines(group)}\n"
            )
            cue_number += 1

        minimum_duration = float(scene.get("minimum_duration_seconds", 0.0))
        if not math.isfinite(minimum_duration) or minimum_duration < 0:
            raise ValueError(f"Scene {scene['id']} has invalid minimum_duration_seconds")
        visual_duration = math.ceil(max(speech_duration + tail_gap, minimum_duration) * draw_fps) / draw_fps
        if visual_duration > 3.0:
            raise RuntimeError(f"Visual beat {scene_copy['id']} exceeds the 3-second scene limit")
        actual_tail = max(0.0, visual_duration - speech_duration)
        audio_parts.append(audio)
        if actual_tail:
            audio_parts.append(np.zeros(round(actual_tail * SAMPLE_RATE), dtype=np.float32))
        scene_copy["duration_seconds"] = visual_duration
        scene_copy["narration_audio_seconds"] = round(speech_duration, 3)
        updated["scenes"].append(scene_copy)
        timeline += visual_duration
        if scene_index < len(visual_segments) - 1 and transition_gap:
            audio_parts.append(np.zeros(round(transition_gap * SAMPLE_RATE), dtype=np.float32))
            timeline += transition_gap

    final_audio = np.concatenate(audio_parts)
    peak = float(np.max(np.abs(final_audio)))
    rms = float(np.sqrt(np.mean(np.square(final_audio))))
    if not np.isfinite(final_audio).all() or peak > 1.0 or rms < 1e-6:
        raise RuntimeError("Narration audio failed finite-value, peak, or silence validation")

    try:
        import soundfile as sf
    except ImportError as exc:
        raise RuntimeError("soundfile is missing; install the TTS extra with pip install -e '.[tts]'") from exc

    audio_path = destination / "narration.wav"
    captions_path = destination / "captions.srt"
    storyboard_path = destination / "storyboard_with_audio_timing.json"
    sf.write(str(audio_path), final_audio, SAMPLE_RATE, subtype="PCM_16")
    captions_path.write_text("\n".join(captions), encoding="utf-8")
    storyboard_path.write_text(
        json.dumps(updated, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    info = sf.info(str(audio_path))
    if info.samplerate != SAMPLE_RATE or info.channels != 1 or info.frames == 0:
        raise RuntimeError("Written narration WAV failed sample-rate/channel/integrity validation")
    return {
        "audio_path": str(audio_path),
        "captions_path": str(captions_path),
        "storyboard_path": str(storyboard_path),
        "voice": voice,
        "voice_gender": SUPPORTED_VOICES[voice],
        "sample_rate": SAMPLE_RATE,
        "duration_seconds": round(info.duration, 3),
        "peak": round(peak, 5),
        "rms": round(rms, 5),
        "scene_count": len(updated["scenes"]),
    }
