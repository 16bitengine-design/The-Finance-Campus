from finance_campus.visual_beats import enrich_storyboard_with_visual_beats


def test_timing_pass_preserves_authored_characters_and_props_without_generic_filler():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "saving",
            "duration_seconds": 9.0,
            "narration": "A worker gets paid. Bills arrive. Saving first protects the future.",
            "elements": [
                {"type": "person", "x": 80, "y": 400, "width": 250, "height": 700,
                 "start_seconds": 0.15, "draw_seconds": 0.5},
                {"type": "wallet", "x": 550, "y": 700, "width": 180, "height": 100,
                 "start_seconds": 0.8, "draw_seconds": 0.5},
                {"type": "rect", "layer": "environment", "x": 0, "y": 0,
                 "width": 1000, "height": 1200, "start_seconds": 0, "draw_seconds": 0.2},
            ],
        }],
    }
    result = enrich_storyboard_with_visual_beats(source)
    scene = result["scenes"][0]
    assert scene["visual_beat_interval_seconds"] == 1.8
    assert scene["visual_beat_count"] == 5
    assert len([item for item in scene["elements"] if item["type"] == "person"]) == 1
    assert [item["type"] for item in scene["elements"]] == ["person", "wallet", "rect"]
    assert all("end_seconds" not in item for item in scene["elements"])
    assert scene["elements"][0]["idle_animation"]["end_seconds"] == 9.0
    assert scene["elements"][0]["idle_animation"]["cycle_seconds"] == 1.8
    assert "idle_animation" not in scene["elements"][2]
    assert source["scenes"][0]["elements"][0].get("end_seconds") is None


def test_visual_beat_interval_rejects_unreasonable_values():
    import pytest

    with pytest.raises(ValueError, match="between 1 and 3"):
        enrich_storyboard_with_visual_beats({"scenes": []}, beat_seconds=4.0)


def test_existing_action_end_times_are_clamped_to_final_scene_duration():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "shortened",
            "duration_seconds": 2.0,
            "narration": "A short scene.",
            "elements": [
                {"type": "wallet", "x": 10, "y": 20, "width": 100, "height": 80,
                 "start_seconds": 0.5, "draw_seconds": 0.2, "end_seconds": 4.0,
                 "motion": {"start_seconds": 0.5, "end_seconds": 4.0}},
                {"type": "coin", "x": 30, "y": 40, "width": 20, "height": 20,
                 "start_seconds": 2.5, "draw_seconds": 0.2},
            ],
        }],
    }
    result = enrich_storyboard_with_visual_beats(source)
    elements = result["scenes"][0]["elements"]
    wallet = next(item for item in elements if item["type"] == "wallet")
    assert wallet["end_seconds"] == 2.0
    assert wallet["motion"]["end_seconds"] == 2.0
    assert all(item["start_seconds"] < 2.0 for item in elements)


def test_environment_and_text_end_times_are_clamped_after_narration_shrinks():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "shortened-layers",
            "duration_seconds": 2.0,
            "narration": "A brief explanation.",
            "elements": [
                {"type": "rect", "layer": "environment", "x": 0, "y": 0,
                 "width": 1000, "height": 1778, "start_seconds": 0,
                 "draw_seconds": 0.2, "end_seconds": 8.0},
                {"type": "text", "text": "SAVE FIRST", "x": 100, "y": 100,
                 "width": 300, "height": 80, "start_seconds": 0.2,
                 "draw_seconds": 0.2, "end_seconds": 5.0},
            ],
        }],
    }
    result = enrich_storyboard_with_visual_beats(source)
    elements = result["scenes"][0]["elements"]
    assert next(item for item in elements if item["layer"] == "environment")["end_seconds"] == 2.0
    assert next(item for item in elements if item["type"] == "text")["end_seconds"] == 2.0


def test_disclaimer_scene_does_not_receive_invented_character_actions():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "financial-education-disclaimer",
            "duration_seconds": 8.0,
            "narration": "This content is educational only. Consult a qualified professional.",
            "elements": [
                {"type": "bank", "x": 370, "y": 142, "width": 260, "height": 498,
                 "start_seconds": 0.2, "draw_seconds": 0.85},
                {"type": "text", "text": "Educational content only", "x": 80, "y": 978,
                 "font_size": 42, "start_seconds": 0.4, "draw_seconds": 0.2},
            ],
        }],
    }
    result = enrich_storyboard_with_visual_beats(source)
    assert [item["type"] for item in result["scenes"][0]["elements"]] == ["bank", "text"]


def test_gesture_beats_are_clamped_to_the_final_scene_duration():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "shortened-gesture", "duration_seconds": 2.0,
            "elements": [{
                "type": "person", "x": 80, "y": 400, "width": 250, "height": 700,
                "start_seconds": 0.15, "draw_seconds": 0.5,
                "gesture_beats": [{
                    "start_seconds": 1.5, "peak_seconds": 1.8,
                    "return_start_seconds": 2.1, "end_seconds": 2.5,
                    "target_x": 500, "target_y": 600,
                }],
            }],
        }],
    }
    result = enrich_storyboard_with_visual_beats(source)
    assert result["scenes"][0]["elements"][0]["gesture_beats"] == []
