"""Invoke the manifest-driven Remotion renderer using local assets only."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any


def render_remotion_video(
    manifest: dict[str, Any],
    *,
    audio_path: str | Path,
    output_path: str | Path,
    renderer_root: str | Path | None = None,
    timeout_seconds: int = 3600,
) -> Path:
    """Render the timed manifest with the repository's installed Remotion CLI.

    Narration is copied temporarily under Remotion's public directory so the
    browser renderer can load it through staticFile. Temporary media is removed
    whether rendering succeeds or fails.
    """
    root = Path(renderer_root) if renderer_root else (
        Path(__file__).resolve().parents[2] / "renderer" / "remotion"
    )
    public = root / "public"
    package = root / "package.json"
    audio = Path(audio_path)
    output = Path(output_path)
    if not package.is_file() or not (root / "src" / "index.ts").is_file():
        raise RuntimeError(f"Remotion project is incomplete: {root}")
    if not audio.is_file() or audio.stat().st_size == 0:
        raise ValueError("Remotion requires a non-empty narration WAV")
    if not (root / "node_modules" / ".bin" / "remotion").exists():
        raise RuntimeError("Remotion dependencies are not installed; run npm ci in renderer/remotion")
    public.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="finance-campus-", dir=public) as temporary:
        temp_root = Path(temporary)
        shutil.copy2(audio, temp_root / "narration.wav")
        audio_src = f"{temp_root.name}/narration.wav"
        props_path = output.parent / "remotion-render-props.json"
        props_path.write_text(
            json.dumps({"manifest": manifest, "audioSrc": audio_src}, ensure_ascii=False),
            encoding="utf-8",
        )
        command = [
            "npx", "--no-install", "remotion", "render",
            "src/index.ts", "FinanceCampusNarratedProduction", str(output.resolve()),
            f"--props={props_path.resolve()}", "--codec=h264", "--crf=20",
        ]
        try:
            result = subprocess.run(
                command, cwd=root, capture_output=True, text=True,
                check=False, timeout=timeout_seconds,
            )
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(f"Remotion render exceeded {timeout_seconds} seconds") from exc
        if result.returncode != 0:
            details = (result.stderr or result.stdout).strip()[-6000:]
            raise RuntimeError(f"Remotion render failed (exit {result.returncode}): {details}")
    if not output.is_file() or output.stat().st_size == 0:
        raise RuntimeError("Remotion reported success but did not produce a non-empty MP4")

    # Remotion/Chromium may encode the muxed track as 48 kHz stereo even when
    # the source narration is 24 kHz mono. Normalize the final container to the
    # project's explicit delivery contract before final-video QC.
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg is required to normalize final narration to 24 kHz mono AAC")
    normalized = output.with_name(f"{output.stem}.normalized{output.suffix}")
    normalize_command = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(output), "-map", "0:v:0", "-map", "0:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-ar", "24000", "-ac", "1", "-movflags", "+faststart",
        str(normalized),
    ]
    try:
        normalized_result = subprocess.run(
            normalize_command, capture_output=True, text=True,
            check=False, timeout=timeout_seconds,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("FFmpeg audio normalization exceeded the render timeout") from exc
    if normalized_result.returncode != 0 or not normalized.is_file() or normalized.stat().st_size == 0:
        details = (normalized_result.stderr or normalized_result.stdout).strip()[-4000:]
        raise RuntimeError(f"Final MP4 audio normalization failed: {details}")
    normalized.replace(output)
    return output
