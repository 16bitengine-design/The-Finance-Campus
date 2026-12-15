import pytest

from finance_campus.remotion_manifest import (
    build_remotion_manifest,
    read_caption_cues,
    write_remotion_manifest,
)


def _inputs(tmp_path):
    audio = tmp_path / "narration.wav"
    audio.write_bytes(b"wav-placeholder")
    captions = tmp_path / "captions.srt"
    captions.write_text(
        "1\n00:00:00,000 --> 00:00:01,200\nThe\n\n"
        "2\n00:00:01,300 --> 00:00:02,500\nBills\n",
        encoding="utf-8",
    )
    storyboard = {
        "scenes": [{
            "id": "payday",
            "narration": "The money arrives. Bills take their share.",
            "environment": "graphic",
            "duration_seconds": 4.0,
            "narration_audio_seconds": 2.5,
            "elements": [
                {
                    "type": "person", "x": 100, "y": 100, "width": 200, "height": 300,
                    "start_seconds": 0.25, "draw_seconds": 0.5,
                    "pose": "worried", "expression": "concerned",
                    "motion": {
                        "from_x": 100, "from_y": 100, "to_x": 300, "to_y": 100,
                        "start_seconds": 1.0, "end_seconds": 2.0,
                    },
                    "interaction_animation": {
                        "start_seconds": 1.0, "end_seconds": 2.0,
                        "return_start_seconds": 2.2, "return_end_seconds": 2.5,
                    },
                    "gesture_beats": [{
                        "start_seconds": 2.6, "peak_seconds": 2.9,
                        "return_start_seconds": 3.0, "end_seconds": 3.2,
                        "target_x": 600, "target_y": 450, "gesture": "reach",
                    }],
                },
                {"type": "wallet", "x": 500, "y": 300, "width": 180, "height": 100,
                 "start_seconds": 1.5,
                 "idle_animation": {"start_seconds": 2.0, "end_seconds": 4.0,
                                    "cycle_seconds": 1.8, "phase_seconds": 0.4,
                                    "amplitude": 3.0}},
            ],
        }]
    }
    return storyboard, audio, captions


def test_manifest_preserves_scene_and_action_timing(tmp_path):
    storyboard, audio, captions = _inputs(tmp_path)
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short", fps=30, transition_seconds=0.25,
    )
    scene = manifest["scenes"][0]
    assert manifest["width"] == 1920
    assert manifest["height"] == 1080
    assert manifest["duration_frames"] == 120
    assert scene["start_frame"] == 0
    assert scene["duration_frames"] == 120
    assert scene["actions"][0]["start_frame"] == 8
    assert scene["actions"][0]["draw_frames"] == 15
    assert scene["actions"][0]["motion"]["start_frame"] == 30
    assert scene["actions"][0]["motion"]["end_frame"] == 60
    assert scene["actions"][0]["interaction_animation"]["return_start_frame"] == 66
    assert scene["actions"][0]["interaction_animation"]["return_end_frame"] == 75
    gesture = scene["actions"][0]["gesture_beats"][0]
    assert (gesture["start_frame"], gesture["peak_frame"], gesture["return_start_frame"], gesture["end_frame"]) == (78, 87, 90, 96)
    assert (gesture["target_x"], gesture["target_y"], gesture["gesture"]) == (600, 450, "reach")
    assert scene["actions"][0]["pose"] == "worried"
    idle = scene["actions"][1]["idle_animation"]
    assert idle["start_frame"] == 60
    assert idle["end_frame"] == 120
    assert idle["cycle_frames"] == 54
    assert idle["phase_frames"] == 12
    assert scene["environment"] == "graphic"
    assert scene["camera_beats"][0] == {
        "frame": 0, "focus_x": 500.0, "focus_y": 889.0, "zoom": 1.0,
    }
    assert scene["camera_beats"][1]["frame"] == 54
    assert scene["camera_beats"][1]["focus_x"] == 200.0
    assert scene["camera_beats"][1]["zoom"] == 1.08
    assert len(manifest["captions"]) == 2
    assert manifest["caption_mode"] == "three_word_karaoke"


def test_manifest_accounts_for_inter_scene_transition_gap(tmp_path):
    storyboard, audio, captions = _inputs(tmp_path)
    second = dict(storyboard["scenes"][0])
    second["id"] = "bills"
    storyboard["scenes"].append(second)
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="long", fps=30, transition_seconds=0.25,
    )
    assert manifest["width"] == 1920
    assert manifest["height"] == 1080
    assert manifest["scenes"][1]["start_frame"] == 128
    assert manifest["duration_frames"] == 248


def test_manifest_clamps_motion_to_final_scene_boundary(tmp_path):
    storyboard, audio, captions = _inputs(tmp_path)
    storyboard["scenes"][0]["elements"][0]["motion"]["end_seconds"] = 5
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short",
    )
    motion = manifest["scenes"][0]["actions"][0]["motion"]
    assert motion["end_seconds"] == 4.0
    assert motion["end_frame"] == 120


def test_caption_reader_rejects_overlapping_or_malformed_cues(tmp_path):
    path = tmp_path / "bad.srt"
    path.write_text(
        "1\n00:00:00,000 --> 00:00:02,000\nFirst.\n\n"
        "2\n00:00:01,000 --> 00:00:03,000\nSecond.\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="non-overlapping"):
        read_caption_cues(path)


def test_manifest_write_is_valid_json_and_atomic(tmp_path):
    storyboard, audio, captions = _inputs(tmp_path)
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short",
    )
    output = write_remotion_manifest(manifest, tmp_path / "render.json")
    assert output.is_file()
    assert not (tmp_path / "render.json.tmp").exists()
    assert '"schema_version": 1' in output.read_text(encoding="utf-8")


def test_caption_reader_rejects_phrase_level_fallback_for_karaoke(tmp_path):
    path = tmp_path / "phrase.srt"
    path.write_text(
        "1\n00:00:00,000 --> 00:00:01,000\nMoney arrives.\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="one genuine word-timed token"):
        read_caption_cues(path)


def test_camera_beats_keep_the_character_in_frame_with_the_interacted_prop(tmp_path):
    storyboard, audio, captions = _inputs(tmp_path)
    storyboard["scenes"][0]["duration_seconds"] = 6.0
    storyboard["scenes"][0]["narration_audio_seconds"] = 5.5
    manifest = build_remotion_manifest(
        storyboard, audio_path=audio, captions_path=captions,
        video_format="short", fps=30,
    )
    beats = manifest["scenes"][0]["camera_beats"]
    assert beats[1]["frame"] == 54
    assert beats[1]["focus_x"] == 200.0
    assert beats[2]["frame"] == 108
    assert beats[2]["focus_x"] == 395.0
    assert beats[2]["focus_y"] == 300.0
    assert beats[2]["zoom"] == 1.11
