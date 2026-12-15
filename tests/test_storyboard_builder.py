import json
from pathlib import Path

from finance_campus.config import load_yaml
from finance_campus.storyboard import validate_storyboard
from finance_campus.storyboard_builder import build_storyboard


def _script():
    path = Path(__file__).parents[1] / "examples" / "script-package.example.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_approved_script_becomes_six_illustrated_scenes_without_disclaimer_card():
    storyboard = build_storyboard(
        _script(),
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert len(storyboard["scenes"]) == 6
    assert all(any(item["type"] != "text" for item in scene["elements"]) for scene in storyboard["scenes"])
    assert all(scene["environment"] != "disclaimer" for scene in storyboard["scenes"])
    assert all("educational and informational purposes only" not in scene["narration"].casefold() for scene in storyboard["scenes"])
    assert validate_storyboard(storyboard) == []


def test_long_form_storyboard_uses_landscape_canvas():
    storyboard = build_storyboard(
        _script(),
        video_format="long",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert storyboard["canvas"] == {"width": 1778, "height": 1000}
    assert validate_storyboard(storyboard) == []


def test_storyboard_builder_rejects_unknown_format():
    try:
        build_storyboard(
            _script(),
            video_format="square",
            disclaimer_config=load_yaml("config/disclaimer.yaml"),
        )
    except ValueError as exc:
        assert "video_format" in str(exc)
    else:
        raise AssertionError("Unknown video format should be rejected")


def test_visual_mapping_records_concept_and_relationship_for_review():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "Prices rise and purchasing power falls: the same money buys less food."
    )
    storyboard = build_storyboard(
        script,
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scene = storyboard["scenes"][0]
    assert scene["visual_objects"] == ["basket", "money_note", "coin"]
    assert "purchasing power" in scene["matched_visual_terms"]
    assert "same money" in scene["visual_intent"]


def test_debt_visual_mapping_shows_repayment_obligation():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "A household borrows money through a loan and must make repayments."
    )
    storyboard = build_storyboard(
        script,
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scene = storyboard["scenes"][0]
    assert scene["visual_objects"] == ["calendar", "wallet", "money_note"]
    assert "repayment" in scene["matched_visual_terms"]
    assert any(item["type"] == "arrow" for item in scene["elements"])


def test_storyboard_connects_cause_effect_and_outcome_with_ordered_draw_cues():
    storyboard = build_storyboard(
        _script(),
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scene = storyboard["scenes"][0]
    arrows = [item for item in scene["elements"] if item["type"] == "arrow"]
    assert len(arrows) == 2
    starts = [item["start_seconds"] for item in scene["elements"]]
    assert starts == sorted(starts)
    outcome = scene["elements"][-2]
    assert outcome["type"] in {"person", "bank", "wallet", "house", "coin", "money_note", "savings_jar"}
    assert outcome["start_seconds"] > arrows[-1]["start_seconds"]

def test_story_scenes_omit_redundant_headings_and_disclaimer_overlays():
    storyboard = build_storyboard(
        _script(),
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert storyboard["canvas"] == {"width": 1778, "height": 1000}
    for scene in storyboard["scenes"]:
        assert all(item.get("text") in {"INFLATION", "RISK", "OPPORTUNITY", "DEBT", "FREEDOM", "CONFIDENCE", "FOOD", "RENT", "ELECTRICITY", "TRANSPORT", "MEDICINE"} for item in scene["elements"] if item["type"] == "text")
    assert all(scene["environment"] != "disclaimer" for scene in storyboard["scenes"])
    assert all(all(item.get("text") in {"INFLATION", "RISK", "OPPORTUNITY", "DEBT", "FREEDOM", "CONFIDENCE", "FOOD", "RENT", "ELECTRICITY", "TRANSPORT", "MEDICINE"} for item in scene["elements"] if item["type"] == "text") for scene in storyboard["scenes"])



def test_pay_yourself_first_storyboard_uses_distinct_story_scenes_and_moving_money():
    script = _script()
    script["title"] = "Why You Should Pay Yourself First"
    script["sections"] = {
        "relatable_financial_problem": "A worker receives a paycheck but the money disappears into daily spending.",
        "escalating_real_world_stakes": "Bills compete with household needs and leave little money at the end.",
        "clear_explanation_of_why_it_matters": "Paying yourself first moves money into savings before other spending.",
        "hopeful_and_realistic_possibility": "Small regular deposits can gradually build a useful savings buffer.",
        "practical_action_viewers_can_take": "Choose a realistic amount and move it into savings on payday.",
        "empowering_close": "A consistent habit helps you make progress toward your goals.",
    }
    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scenes = storyboard["scenes"]
    assert all(any(item["type"] == "person" for item in scene["elements"]) for scene in scenes)
    layouts = [
        tuple((item["type"], item.get("x"), item.get("y")) for item in scene["elements"] if item["type"] != "text")
        for scene in scenes
    ]
    assert len(set(layouts)) == len(layouts)
    moving = [
        item for scene in scenes for item in scene["elements"]
        if item.get("motion")
    ]
    assert moving
    moving_money = [item for item in moving if item["type"] == "money_note"]
    assert moving_money
    wallet = next(item for item in scenes[0]["elements"] if item["type"] == "wallet")
    assert wallet["open_animation"]["start_seconds"] < wallet["open_animation"]["end_seconds"]
    assert validate_storyboard(storyboard) == []



def test_video_specific_visual_signature_changes_with_script_content():
    script = _script()
    first = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    changed = json.loads(json.dumps(script))
    changed["title"] = "A Different Money Lesson"
    second = build_storyboard(
        changed, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert first["scenes"][0]["visual_signature"] != second["scenes"][0]["visual_signature"]


def test_character_performance_changes_with_the_emotional_story_arc():
    storyboard = build_storyboard(
        _script(),
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scenes = storyboard["scenes"]
    expected = [
        ("worried", "worried"),
        ("overwhelmed", "overwhelmed"),
        ("thinking", "calm"),
        ("reaching", "calm"),
        ("determined", "determined"),
        ("celebrating", "calm"),
    ]
    actual = []
    for scene in scenes:
        character = next(item for item in scene["elements"] if item["type"] == "person")
        actual.append((character["pose"], character["expression"]))
    assert actual == expected


def test_story_scenes_assign_protagonist_interactions_to_financial_props():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scenes = storyboard["scenes"]
    assert len(scenes) == 6
    assert all(
        isinstance(next(item for item in scene["elements"] if item["type"] == "person").get("interaction_target"), dict)
        for scene in scenes
    )
    interactions = [
        next(item for item in scene["elements"] if item["type"] == "person")["interaction"]
        for scene in scenes
    ]
    assert len(set(interactions)) == 6


def test_character_interactions_have_timed_eased_reach_choreography():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"]:
        character = next(item for item in scene["elements"] if item["type"] == "person")
        gestures = character["gesture_beats"]
        assert len(gestures) >= 3
        assert all(
            beat["start_seconds"] < beat["peak_seconds"] < beat["return_start_seconds"] < beat["end_seconds"]
            for beat in gestures
        )
        assert character["interaction_target"]


def test_hopeful_and_practical_scenes_include_walking_choreography():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"][3:5]:
        character = next(item for item in scene["elements"] if item["type"] == "person")
        assert character["motion"]["to_x"] > character["motion"]["from_x"]
        assert character["walk_cycle"]["cycle_seconds"] > 0


def test_story_scenes_use_contextual_props_and_leave_backgrounds_to_remotion():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scenes = storyboard["scenes"]
    allowed_environments = {"home", "shop", "bank", "office", "street", "room", "graphic"}
    for scene in scenes:
        assert scene["environment"] in allowed_environments
        assert scene["visual_objects"]
        assert not any(item.get("layer") == "environment" for item in scene["elements"])
        person = next(item for item in scene["elements"] if item["type"] == "person")
        target = person["interaction_target"]
        local_target_x = (target["x"] - person["x"]) / person["width"] * 220
        local_target_y = (target["y"] - person["y"]) / person["height"] * 420
        assert abs(person["width"] / person["height"] - 220 / 420) < 0.03
        assert 180 <= local_target_x <= 220
        assert 70 <= local_target_y <= 355
        assert all(
            item["width"] <= storyboard["canvas"]["width"] * 0.24
            for item in scene["elements"]
            if item["type"] in {"money_note", "wallet", "savings_jar", "house"}
        )
    pressure = scenes[1]
    assert any(item["type"] in {"house", "wallet", "calendar", "money_note"} for item in pressure["elements"])


def test_visual_review_fixture_contains_character_led_story_beats():
    fixture = Path(__file__).parents[1] / "examples" / "illustrated-savings-short.json"
    storyboard = json.loads(fixture.read_text(encoding="utf-8"))
    assert len(storyboard["scenes"]) == 3
    for scene in storyboard["scenes"]:
        person = next(
            (item for item in scene["elements"] if item["type"] == "person"),
            None,
        )
        assert person is not None
        assert person["width"] >= storyboard["canvas"]["width"] * 0.25
        assert person["height"] >= storyboard["canvas"]["height"] * 0.45
        assert person.get("interaction_target")
        assert len(person.get("gesture_beats", [])) >= 3




def test_topic_specific_visual_metaphors_change_with_financial_subject():
    cases = {
        "A phishing scam sends a deceptive message asking for bank details.": "phone",
        "Insurance coverage can protect a household from specified risks.": "shield",
        "Inflation means food prices rise and purchasing power falls.": "basket",
        "A loan creates a debt repayment obligation every month.": "calendar",
        "Investing in stocks and bonds involves risk over time.": "chart",
    }
    for narration, expected in cases.items():
        script = _script()
        script["sections"]["relatable_financial_problem"] = narration
        storyboard = build_storyboard(
            script, video_format="short",
            disclaimer_config=load_yaml("config/disclaimer.yaml"),
        )
        scene = storyboard["scenes"][0]
        assert scene.get("visual_intent")
        assert any(element["type"] == expected for element in scene["elements"])
        assert validate_storyboard(storyboard) == []


def test_scene_backgrounds_are_not_masked_by_repeated_room_geometry():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"]:
        assert scene["environment"] in {"home", "shop", "bank", "office", "street", "room", "graphic"}
        assert all(item.get("layer") != "environment" for item in scene["elements"])



def test_social_pressure_scenes_add_an_original_supporting_character():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "Friends pressure a worker to spend money to keep up with everyone else."
    )
    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    people = [
        item for item in storyboard["scenes"][0]["elements"]
        if item["type"] == "person"
    ]
    assert len(people) >= 2
    assert people[0]["character_id"] == "finance-campus-guide"
    supporting = next(
        item for item in people
        if item.get("character_id") == "finance-campus-supporting-character"
    )
    assert supporting["interaction"] == "responds_to_shared_decision"
    assert supporting["interaction_target"]
    assert supporting["interaction_animation"]["return_end_seconds"] > supporting["interaction_animation"]["return_start_seconds"]
    assert supporting["gesture_beats"]
    assert supporting["motion"]["to_x"] < supporting["motion"]["from_x"]
    assert supporting["walk_cycle"]["end_seconds"] > supporting["walk_cycle"]["start_seconds"]


def test_storyboard_prefers_the_narrated_setting_over_generic_graphic_defaults():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert storyboard["scenes"][2]["environment"] == "home"
    # A concrete setting mentioned in the closing narration overrides the generic graphic default.
    assert storyboard["scenes"][5]["environment"] == "bank"
    assert storyboard["scenes"][0]["environment"] == "home"


def test_story_scenes_give_the_protagonist_additional_prop_gestures():
    storyboard = build_storyboard(
        _script(),
        video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"]:
        protagonist = next(item for item in scene["elements"] if item["type"] == "person")
        gestures = protagonist.get("gesture_beats", [])
        assert len(gestures) >= 3
        assert all(
            beat["start_seconds"] < beat["peak_seconds"] < beat["return_start_seconds"] < beat["end_seconds"]
            for beat in gestures
        )
        props = [
            item for item in scene["elements"]
            if item is not protagonist and item.get("type") in {
                "wallet", "money_note", "savings_jar", "coin", "house", "bank",
                "phone", "shield", "calendar", "chart", "basket",
            } and float(item.get("end_seconds", 9999)) > 0.01
        ]
        nearest = min(props, key=lambda item: (
            (item["x"] + item["width"] / 2 - protagonist["interaction_target"]["x"]) ** 2
            + (item["y"] + item["height"] / 2 - protagonist["interaction_target"]["y"]) ** 2
        ))
        assert nearest["x"] <= beat["target_x"] <= nearest["x"] + nearest["width"]
        assert nearest["y"] <= beat["target_y"] <= nearest["y"] + nearest["height"]

def test_foreground_props_are_relaid_out_without_intersections():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"]:
        props = [
            item for item in scene["elements"]
            if item["type"] in {
                "wallet", "money_note", "savings_jar", "coin", "house", "bank",
                "phone", "shield", "calendar", "chart", "basket",
            } and float(item.get("end_seconds", 9999)) > 0.01
        ]
        for index, first in enumerate(props):
            ax = first["x"] - first["width"] / 2 if first["type"] == "coin" else first["x"]
            ay = first["y"] - first["height"] / 2 if first["type"] == "coin" else first["y"]
            a = (ax, ay, ax + first["width"], ay + first["height"])
            for second in props[index + 1:]:
                bx = second["x"] - second["width"] / 2 if second["type"] == "coin" else second["x"]
                by = second["y"] - second["height"] / 2 if second["type"] == "coin" else second["y"]
                b = (bx, by, bx + second["width"], by + second["height"])
                assert not (
                    a[0] < b[2] and a[2] > b[0]
                    and a[1] < b[3] and a[3] > b[1]
                ), f"Foreground props overlap in {scene['id']}: {first['type']} and {second['type']}"


def test_protagonist_has_body_movement_in_every_story_scene():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    for scene in storyboard["scenes"]:
        person = next(item for item in scene["elements"] if item["type"] == "person")
        assert person["motion"]["to_x"] != person["motion"]["from_x"]
        assert person["walk_cycle"]["end_seconds"] > person["walk_cycle"]["start_seconds"]
        assert person["interaction_target"]



def test_subject_led_expenditure_scene_shows_named_costs_without_the_guide():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "Expenditure includes food, rent, electricity, transport and medicine."
    )
    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scene = storyboard["scenes"][0]
    kinds = {item["type"] for item in scene["elements"]}
    labels = {item.get("text") for item in scene["elements"] if item["type"] == "text"}
    assert {"basket", "house", "electricity", "transport", "medicine"} <= kinds
    assert {"FOOD", "RENT", "ELECTRICITY", "TRANSPORT", "MEDICINE"} <= labels
    assert not any(item["type"] == "person" and item.get("visible", True) for item in scene["elements"])


def test_family_narration_uses_family_artwork_not_the_recurring_character():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "A family plans its household budget together."
    )
    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    scene = storyboard["scenes"][0]
    assert any(item["type"] == "family" for item in scene["elements"])
    assert not any(item["type"] == "person" for item in scene["elements"])


def test_abstract_financial_concepts_are_emphasized_as_animated_words():
    script = _script()
    script["sections"]["relatable_financial_problem"] = (
        "Inflation increases the cost of everyday living."
    )
    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert any(
        item["type"] == "text" and item.get("text") == "INFLATION"
        for item in storyboard["scenes"][0]["elements"]
    )


def test_recurring_guide_uses_white_shirt_navy_trousers_and_is_optional():
    script = _script()
    script["sections"]["relatable_financial_problem"] = "A monthly budget lists rent and groceries before other spending."\n    storyboard = build_storyboard(
        script, video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    guide = next(
        item for item in storyboard["scenes"][0]["elements"]
        if item["type"] == "person"
    )
    assert guide["outfit_color"] == "#FFFFFF"
    assert guide["trouser_color"] == "#243E68"
    assert guide["visible"] is False
