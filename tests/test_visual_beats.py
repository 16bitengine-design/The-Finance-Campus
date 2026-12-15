from finance_campus.visual_beats import _character_identity, enrich_storyboard_with_visual_beats


def test_long_scene_gets_short_lived_narration_led_character_and_prop_beats():
    source = {
        "canvas": {"width": 1000, "height": 1778},
        "scenes": [{
            "id": "saving",
            "duration_seconds": 9.0,
            "narration": "A worker gets paid. Bills arrive. Saving first protects the future.",
            "visual_objects": ["wallet", "savings_jar", "coin"],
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
    assert scene["visual_beat_interval_seconds"] == 2.2
    assert scene["visual_beat_count"] == 5
    assert source["scenes"][0]["elements"][0].get("end_seconds") is None
    foreground = [item for item in scene["elements"] if item.get("end_seconds")]
    assert foreground
    assert all(item["end_seconds"] <= 9.0 for item in foreground)
    generated = [
        item for item in foreground
        if item.get("type") == "person" and item.get("interaction_target")
    ]
    assert len(generated) >= 3
    assert len({item["hair_style"] for item in generated}) >= 3
    assert len({item["skin_tone"] for item in generated}) >= 3
    assert any(item.get("accessory") == "glasses" for item in generated)
    assert all(item.get("interaction_animation") for item in generated)
    moving_props = [item for item in foreground if item.get("motion")]
    assert len(moving_props) >= 3
    assert all(item["motion"]["end_seconds"] > item["motion"]["start_seconds"] for item in moving_props)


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


def test_narration_selects_distinct_recurring_character_roles():
    assert _character_identity("The shopkeeper greets a customer.", 1)["character_id"] == "finance-campus-shopkeeper"
    assert _character_identity("A worker receives their salary.", 2)["character_id"] == "finance-campus-worker"
    assert _character_identity("A parent plans for the family.", 3)["character_id"] == "finance-campus-parent"
    assert _character_identity("The banker explains a loan.", 0)["character_id"] == "finance-campus-banker"
