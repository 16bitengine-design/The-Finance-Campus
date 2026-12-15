"""Expand long narration scenes into authored, short-lived visual actions."""
from __future__ import annotations

import copy
import math
import re
from typing import Any

BEAT_SECONDS = 2.2

_PROP_RULES = (
    (("debt", "loan", "borrow", "repay", "bill"), "calendar"),
    (("save", "saving", "savings", "reserve", "buffer"), "savings_jar"),
    (("price", "inflation", "shopping", "food", "basket"), "basket"),
    (("scam", "fraud", "phishing", "message", "phone"), "phone"),
    (("invest", "stock", "bond", "portfolio", "market"), "chart"),
    (("protect", "risk", "insurance", "emergency"), "shield"),
    (("home", "house", "rent", "family"), "house"),
    (("bank", "account", "deposit", "interest"), "bank"),
    (("spend", "buy", "purchase", "wallet", "money"), "wallet"),
)


def _pose_for(text: str, index: int) -> tuple[str, str]:
    value = text.casefold()
    if any(word in value for word in ("worry", "fear", "risk", "debt", "problem", "pressure")):
        return "worried", "worried"
    if any(word in value for word in ("save", "plan", "choose", "action", "protect")):
        return "determined", "determined"
    if any(word in value for word in ("grow", "progress", "future", "opportunity", "hope")):
        return "celebrating", "calm"
    return (("thinking", "calm"), ("reaching", "calm"), ("confident", "calm"))[index % 3]


def _character_identity(text: str, index: int) -> dict[str, str]:
    """Choose a recurring original character identity from the narrated role."""
    value = text.casefold()
    profiles = (
        (("shopkeeper", "seller", "market stall", "customer"), "finance-campus-shopkeeper", "#70452F", "#3B241C", "headwrap", "#E8755D"),
        (("banker", "bank staff", "loan officer", "lender"), "finance-campus-banker", "#B87955", "#1E1B2A", "bun", "#2879B8"),
        (("parent", "mother", "father", "family", "children"), "finance-campus-parent", "#965F45", "#30221E", "afro", "#E8755D"),
        (("worker", "employee", "salary", "payday", "employer"), "finance-campus-worker", "#C58A65", "#4B2F22", "short", "#2879B8"),
        (("student", "young person", "teenager"), "finance-campus-student", "#70452F", "#30221E", "afro", "#6D79C7"),
        (("friend", "colleague", "partner"), "finance-campus-friend", "#B87955", "#3B241C", "bun", "#2E9D87"),
    )
    for terms, identity, skin, hair, style, outfit in profiles:
        if any(term in value for term in terms):
            return {
                "character_id": identity,
                "skin_tone": skin,
                "hair_color": hair,
                "hair_style": style,
                "outfit_color": outfit,
            }
    variants = (
        ("#965F45", "#30221E", "short", "#2879B8"),
        ("#B87955", "#3B241C", "afro", "#E8755D"),
        ("#70452F", "#1E1B2A", "bun", "#6D79C7"),
        ("#C58A65", "#4B2F22", "headwrap", "#2E9D87"),
    )
    skin, hair, style, outfit = variants[index % len(variants)]
    return {
        "character_id": "finance-campus-guide",
        "skin_tone": skin,
        "hair_color": hair,
        "hair_style": style,
        "outfit_color": outfit,
    }


def _prop_for(text: str, fallback: list[str], index: int) -> str:
    value = text.casefold()
    for terms, prop in _PROP_RULES:
        if any(term in value for term in terms):
            return prop
    supported = [item for item in fallback if item in {
        "wallet", "money_note", "coin", "savings_jar", "house", "phone",
        "bank", "shield", "calendar", "chart", "basket",
    }]
    return supported[index % len(supported)] if supported else ("coin", "wallet", "chart")[index % 3]


def _interaction_for_prop(prop: str) -> str:
    return {
        "savings_jar": "deposits_money",
        "wallet": "opens_wallet",
        "phone": "inspects_phone",
        "chart": "points_to_chart",
        "shield": "holds_shield",
        "calendar": "checks_calendar",
        "basket": "selects_food",
        "bank": "speaks_to_teller",
        "house": "points_to_home",
        "coin": "receives_coin",
        "money_note": "receives_paycheck",
    }.get(prop, "reaching")


def enrich_storyboard_with_visual_beats(
    storyboard: dict[str, Any], *, beat_seconds: float = BEAT_SECONDS,
) -> dict[str, Any]:
    """Add narration-led character/prop actions with a hard visual-beat interval.

    Existing environment artwork is retained. Foreground artwork is given finite
    screen time, then new character performances and moving props take over.
    The input is copied so the original storyboard remains available for audit.
    """
    if not math.isfinite(beat_seconds) or not 1.0 <= beat_seconds <= 3.0:
        raise ValueError("beat_seconds must be between 1 and 3 seconds")
    result = copy.deepcopy(storyboard)
    for scene in result.get("scenes", []):
        duration = float(scene.get("duration_seconds", 0))
        if duration <= 0:
            continue
        narration = str(scene.get("narration", ""))
        sentences = [
            part.strip() for part in re.split(r"(?<=[.!?])\s+", narration) if part.strip()
        ] or [narration]
        elements = scene.setdefault("elements", [])
        bounded_elements = []
        for element in elements:
            start = float(element.get("start_seconds", 0))
            # Timed narration can shorten a scene relative to its draft storyboard.
            # Every layer, including persistent environments and timed text, must
            # obey the final scene boundary before the renderer manifest is built.
            if start >= duration:
                continue
            existing_end = element.get("end_seconds")
            if existing_end is not None:
                proposed_end = float(existing_end)
                bounded_end = min(duration, proposed_end)
                if bounded_end > start:
                    element["end_seconds"] = bounded_end
                else:
                    element.pop("end_seconds", None)
            elif element.get("layer") != "environment" and element.get("type") != "text":
                element["end_seconds"] = min(duration, max(start + beat_seconds, 2.4))
            # Keep every nested animation inside the same final scene window.
            for motion_key in ("motion", "interaction_animation", "walk_cycle", "open_animation"):
                motion = element.get(motion_key)
                if not isinstance(motion, dict):
                    continue
                motion_start = max(0.0, float(motion.get("start_seconds", start)))
                motion_end = min(duration, float(motion.get("end_seconds", duration)))
                if motion_start >= duration or motion_end <= motion_start:
                    element.pop(motion_key, None)
                    continue
                motion["start_seconds"] = motion_start
                motion["end_seconds"] = motion_end
            bounded_elements.append(element)
        scene["elements"] = elements = bounded_elements

        visual_objects = list(scene.get("visual_objects", []))
        beat_count = max(1, math.ceil(duration / beat_seconds))
        width = int(result.get("canvas", {}).get("width", 1000))
        height = int(result.get("canvas", {}).get("height", 1778))
        for index in range(1, beat_count):
            start = round(index * beat_seconds, 3)
            if start >= duration:
                break
            if duration - start < 0.65:
                continue
            end = round(min(duration, start + beat_seconds), 3)
            sentence = sentences[index % len(sentences)]
            pose, expression = _pose_for(sentence, index)
            side = 0.08 if index % 2 else 0.66
            character = {
                "type": "person",
                **_character_identity(sentence, index),
                "accessory": "glasses" if index % 4 == 1 else "none",
                "pose": pose,
                "expression": expression,
                "x": round(width * side),
                "y": round(height * (0.31 if index % 2 else 0.34)),
                "width": round(width * 0.25),
                "height": round(height * 0.42),
                "start_seconds": start,
                "draw_seconds": 0.24,
                "end_seconds": end,
                "walk_cycle": {
                    "start_seconds": start,
                    "end_seconds": min(end, start + 1.35),
                    "cycle_seconds": 0.55,
                    "stride": 0.06,
                } if index % 3 == 0 else None,
            }
            if character["walk_cycle"] is None:
                character.pop("walk_cycle")
            prop_type = _prop_for(sentence, visual_objects, index)
            prop_x = round(width * (0.57 if index % 2 else 0.18))
            prop_y = round(height * (0.43 if index % 2 else 0.49))
            prop_width = round(width * 0.19)
            prop_height = round(height * 0.14)
            character["interaction"] = _interaction_for_prop(prop_type)
            character["interaction_target"] = {
                "x": prop_x + prop_width // 2,
                "y": prop_y + prop_height // 2,
            }
            character["interaction_animation"] = {
                "start_seconds": start + 0.2,
                "end_seconds": min(end, start + 1.25),
            }
            prop = {
                "type": prop_type,
                "x": prop_x,
                "y": prop_y,
                "width": prop_width,
                "height": prop_height,
                "color": ("yellow", "teal", "coral", "blue")[index % 4],
                "start_seconds": start + 0.12,
                "draw_seconds": 0.42,
                "end_seconds": end,
                "motion": {
                    "from_x": prop_x + (round(width * 0.10) if index % 2 else -round(width * 0.10)),
                    "from_y": prop_y + round(height * 0.035),
                    "to_x": prop_x,
                    "to_y": prop_y,
                    "start_seconds": start + 0.12,
                    "end_seconds": min(end, start + 1.25),
                    "easing": "ease_out",
                },
            }
            elements.extend((character, prop))
        elements.sort(key=lambda item: float(item.get("start_seconds", 0)))
        scene["visual_beat_interval_seconds"] = beat_seconds
        scene["visual_beat_count"] = beat_count
    return result
