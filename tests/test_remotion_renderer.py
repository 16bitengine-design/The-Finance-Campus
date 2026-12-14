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
    observed = {}

    def fake_run(command, *, cwd, capture_output, text, check, timeout):
        observed["command"] = command
        observed["cwd"] = cwd
        props_arg = next(item for item in command if item.startswith("--props="))
        props = Path(props_arg.split("=", 1)[1])
        payload = __import__("json").loads(props.read_text(encoding="utf-8"))
        observed["payload"] = payload
        copied_audio = Path(cwd) / "public" / payload["audioSrc"]
        assert copied_audio.is_file()
        Path(command[6]).write_bytes(b"fake-mp4")
        return SimpleNamespace(returncode=0, stderr="", stdout="")

    monkeypatch.setattr("finance_campus.remotion_renderer.subprocess.run", fake_run)
    result = render_remotion_video(
        {"schema_version": 1, "scenes": []},
        audio_path=audio,
        output_path=output,
        renderer_root=root,
    )
    assert result == output
    assert observed["command"][5] == "FinanceCampusNarratedProduction"
    assert observed["payload"]["manifest"]["schema_version"] == 1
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
