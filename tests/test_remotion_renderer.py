from pathlib import Path
from types import SimpleNamespace

import pytest

from finance_campus.remotion_renderer import render_remotion_video


def test_remotion_renderer_passes_manifest_props_and_cleans_temporary_audio(tmp_path, monkeypatch):
    root = tmp_path / "remotion"
    (root / "src").mkdir(parents=True)
    (root / "src" / "index.ts").write_text("registerRoot(() => null)", encoding="utf-8")
    (root / "package.json").write_text("{}", encoding="utf-8")
    (root / "node_modules" / ".bin").mkdir(parents=True)
    (root / "node_modules" / ".bin" / "remotion").write_text("", encoding="utf-8")
    audio = tmp_path / "narration.wav"
    audio.write_bytes(b"test-audio")
    output = tmp_path / "out" / "video.mp4"
    observed = {"commands": []}

    def fake_run(command, *, cwd=None, capture_output, text, check, timeout):
        observed["commands"].append(command)
        if command[0] == "npx":
            observed["cwd"] = cwd
            props_arg = next(item for item in command if item.startswith("--props="))
            props = Path(props_arg.split("=", 1)[1])
            payload = __import__("json").loads(props.read_text(encoding="utf-8"))
            observed["payload"] = payload
            copied_audio = Path(cwd) / "public" / payload["audioSrc"]
            assert copied_audio.is_file()
            Path(command[6]).write_bytes(b"fake-mp4")
        else:
            Path(command[-1]).write_bytes(b"normalized-mp4")
        return SimpleNamespace(returncode=0, stderr="", stdout="")

    monkeypatch.setattr("finance_campus.remotion_renderer.subprocess.run", fake_run)
    monkeypatch.setattr("finance_campus.remotion_renderer.shutil.which", lambda name: "/usr/bin/ffmpeg" if name == "ffmpeg" else None)
    result = render_remotion_video(
        {"schema_version": 1, "scenes": []},
        audio_path=audio,
        output_path=output,
        renderer_root=root,
    )
    assert result == output
    assert observed["commands"][0][5] == "FinanceCampusNarratedProduction"
    assert observed["payload"]["manifest"]["schema_version"] == 1
    assert "-ar" in observed["commands"][1]
    assert observed["commands"][1][observed["commands"][1].index("-ar")+1] == "24000"
    assert "-ac" in observed["commands"][1]
    assert observed["commands"][1][observed["commands"][1].index("-ac")+1] == "1"
    assert output.read_bytes() == b"normalized-mp4"
    assert not list((root / "public").iterdir())


def test_remotion_renderer_fails_if_dependencies_are_missing(tmp_path):
    root = tmp_path / "remotion"
    (root / "src").mkdir(parents=True)
    (root / "src" / "index.ts").write_text("registerRoot(() => null)", encoding="utf-8")
    (root / "package.json").write_text("{}", encoding="utf-8")
    audio = tmp_path / "narration.wav"
    audio.write_bytes(b"test-audio")
    with pytest.raises(RuntimeError, match="dependencies are not installed"):
        render_remotion_video(
            {}, audio_path=audio, output_path=tmp_path / "video.mp4",
            renderer_root=root,
        )
