from finance_campus.remotion_manifest import build_remotion_manifest


def test_manifest_converts_visual_action_end_seconds_to_frames(tmp_path):
    audio = tmp_path / "audio.wav"
    audio.write_bytes(b"audio")
    captions = tmp_path / "captions.srt"
    captions.write_text(
        "1\n00:00:00,000 --> 00:00:00,500\nHello\n",
        encoding="utf-8",
    )
    storyboard = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "beat",
            "duration_seconds": 4,
            "narration_audio_seconds": 3,
            "elements": [
                {"type": "wallet", "x": 10, "y": 20, "start_seconds": 0.5,
                 "draw_seconds": 0.2, "end_seconds": 2.5},
            ],
        }],
    }
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short", fps=30,
    )
    assert manifest["scenes"][0]["actions"][0]["end_frame"] == 75
