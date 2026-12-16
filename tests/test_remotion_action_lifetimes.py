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
            "duration_seconds": 3,
            "narration_audio_seconds": 2.8,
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


def test_manifest_converts_walk_cycle_duration_to_frames(tmp_path):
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
            "id": "walk",
            "duration_seconds": 3,
            "narration_audio_seconds": 2.8,
            "elements": [{
                "type": "person", "x": 10, "y": 20,
                "start_seconds": 0.5, "draw_seconds": 0.2, "end_seconds": 2.5,
                "walk_cycle": {
                    "start_seconds": 0.5, "end_seconds": 2.5,
                    "cycle_seconds": 0.55, "stride": 0.06,
                },
            }],
        }],
    }
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short", fps=30,
    )
    cycle = manifest["scenes"][0]["actions"][0]["walk_cycle"]
    assert cycle["start_frame"] == 15
    assert cycle["end_frame"] == 75
    assert cycle["cycle_frames"] == 17
    assert "cycle_seconds" not in cycle


def test_manifest_clamps_action_lifetime_to_final_scene_duration(tmp_path):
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
            "id": "shortened",
            "duration_seconds": 2,
            "narration_audio_seconds": 1.5,
            "elements": [{
                "type": "text", "x": 10, "y": 20, "start_seconds": 0.5,
                "draw_seconds": 0.2, "end_seconds": 9.0,
                "motion": {"start_seconds": 0.5, "end_seconds": 9.0},
            }],
        }],
    }
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short", fps=30,
    )
    action = manifest["scenes"][0]["actions"][0]
    assert action["end_seconds"] == 2.0
    assert action["end_frame"] == 60
    assert action["motion"]["end_seconds"] == 2.0
    assert action["motion"]["end_frame"] == 60
