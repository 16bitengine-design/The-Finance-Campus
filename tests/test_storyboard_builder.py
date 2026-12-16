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



def test_pay_yourself_first_storyboard_has_distinct_financial_visuals_and_static_guide():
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
    storyboard = build_storyboard(script, video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    assert len(storyboard["scenes"]) == 6
    for scene in storyboard["scenes"]:
        assert any(item["type"] in {"money_note", "wallet", "savings_jar", "coin", "house"} for item in scene["elements"])
        guide = next(item for item in scene["elements"] if item["type"] == "person")
        assert guide["end_seconds"] <= 2
        assert "motion" not in guide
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


def test_character_face_expression_is_selected_from_emotional_narration():
    script = _script()
    script["sections"]["relatable_financial_problem"] = "The family feels stressed and overwhelmed by rising bills."
    storyboard = build_storyboard(script, video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    guide = next(item for item in storyboard["scenes"][0]["elements"] if item["type"] == "person")
    assert guide["visible"] is True
    assert guide["pose"] == "worried"
    assert guide["expression"] == "worried"


def test_guide_is_a_static_emotional_cue_with_a_short_lifetime():
    storyboard = build_storyboard(_script(), video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    for scene in storyboard["scenes"]:
        guide = next(item for item in scene["elements"] if item["type"] == "person")
        assert guide["end_seconds"] <= 2
        assert not any(key in guide for key in ("motion", "walk_cycle", "gesture_beats", "interaction_animation", "interaction_target"))


def test_guide_visibility_is_limited_to_emotional_story_beats():
    storyboard = build_storyboard(_script(), video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    visibility = [next(item for item in scene["elements"] if item["type"] == "person")["visible"] for scene in storyboard["scenes"]]
    assert any(visibility)
    assert not all(visibility)


def test_guide_is_never_assigned_walking_or_body_choreography():
    storyboard = build_storyboard(_script(), video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    for scene in storyboard["scenes"]:
        guide = next(item for item in scene["elements"] if item["type"] == "person")
        assert "walk_cycle" not in guide
        assert "motion" not in guide


def test_story_scenes_use_contextual_props_and_static_optional_character():
    storyboard = build_storyboard(_script(), video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    for scene in storyboard["scenes"]:
        assert scene["environment"] in {"home", "shop", "bank", "office", "street", "room", "graphic"}
        assert scene["visual_objects"]
        assert not any(item.get("layer") == "environment" for item in scene["elements"])
        guide = next(item for item in scene["elements"] if item["type"] == "person")
        assert guide["end_seconds"] <= 2
        assert not any(key in guide for key in ("motion", "walk_cycle", "gesture_beats", "interaction_target"))


def test_visual_review_fixture_keeps_character_optional_and_signature_styled():
    fixture = Path(__file__).parents[1] / "examples" / "illustrated-savings-short.json"
    storyboard = json.loads(fixture.read_text(encoding="utf-8"))
    assert len(storyboard["scenes"]) == 3
    for scene in storyboard["scenes"]:
        assert any(item["type"] != "text" for item in scene["elements"])
        people = [item for item in scene["elements"] if item["type"] == "person"]
        for person in people:
            assert person.get("outfit_color", "#FFFFFF") == "#FFFFFF"
            assert person.get("trouser_color", "#243E68") == "#243E68"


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



def test_social_pressure_adds_a_static_supporting_character_only_when_emotion_is_named():
    script = _script()
    script["sections"]["relatable_financial_problem"] = "Friends pressure a worker to spend money, leaving them worried."
    storyboard = build_storyboard(script, video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    people = [item for item in storyboard["scenes"][0]["elements"] if item["type"] == "person"]
    assert len(people) >= 2
    assert all(person["end_seconds"] <= 2 for person in people)
    assert all(not any(key in person for key in ("motion", "walk_cycle", "gesture_beats")) for person in people)


def test_storyboard_prefers_the_narrated_setting_over_generic_graphic_defaults():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    assert storyboard["scenes"][2]["environment"] == "home"
    # A concrete setting mentioned in the closing narration overrides the generic graphic default.
    assert storyboard["scenes"][5]["environment"] == "bank"
    assert storyboard["scenes"][0]["environment"] == "home"


def test_character_is_shown_selectively_for_emotional_story_beats():
    storyboard = build_storyboard(
        _script(), video_format="short",
        disclaimer_config=load_yaml("config/disclaimer.yaml"),
    )
    visibility = [
        next(item for item in scene["elements"] if item["type"] == "person")["visible"]
        for scene in storyboard["scenes"]
    ]
    assert any(visibility)
    assert not all(visibility)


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


def test_no_character_body_animation_is_authored():
    storyboard = build_storyboard(_script(), video_format="short", disclaimer_config=load_yaml("config/disclaimer.yaml"))
    for scene in storyboard["scenes"]:
        for person in (item for item in scene["elements"] if item["type"] == "person"):
            assert not any(key in person for key in ("motion", "walk_cycle", "idle_animation", "gesture_beats", "interaction_animation"))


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
    assert not any(item["type"] == "person" and item.get("visible", True) for item in scene["elements"])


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
    script["sections"]["relatable_financial_problem"] = "A monthly budget lists rent and groceries before other spending."
    storyboard = build_storyboard(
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
