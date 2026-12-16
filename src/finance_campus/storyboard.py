"""Validate narrated storyboards before creating the Remotion production manifest.

Each scene must contain a meaningful illustration so the production cannot pass
by animating captions alone.
"""
from __future__ import annotations

import math
from typing import Any

WIDTH = 1000
HEIGHT = 562
ALLOWED_TYPES = {"circle", "rect", "line", "arrow", "text", "person", "bank", "wallet", "house", "coin", "money_note", "savings_jar", "phone", "shield", "calendar", "chart", "basket", "electricity", "transport", "medicine", "family"}
ILLUSTRATION_TYPES = {"person", "bank", "wallet", "house", "coin", "money_note", "savings_jar", "phone", "shield", "calendar", "chart", "basket", "electricity", "transport", "medicine", "family"}
ALLOWED_COLORS = {
    "ink": "#263746",
    "navy": "#243E68",
    "blue": "#3977B8",
    "teal": "#28A7A0",
    "coral": "#F47762",
    "yellow": "#FFD34E",
    "lavender": "#D8D3F0",
    "cream": "#FFF7E8",
    "white": "#FFFFFF",
}


def validate_storyboard(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["storyboard must be a JSON object"]
    canvas = data.get("canvas", {"width": WIDTH, "height": HEIGHT})
    if not isinstance(canvas, dict):
        return ["canvas must be an object with positive width and height"]
    for dimension in ("width", "height"):
        value = canvas.get(dimension, WIDTH if dimension == "width" else HEIGHT)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            return [f"canvas.{dimension} must be a positive finite number"]
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return ["storyboard must contain a non-empty scenes list"]
    seen: set[str] = set()
    for index, scene in enumerate(scenes):
        prefix = f"scenes[{index}]"
        if not isinstance(scene, dict):
            errors.append(f"{prefix} must be an object")
            continue
        scene_id = scene.get("id")
        if not isinstance(scene_id, str) or not scene_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
        elif scene_id in seen:
            errors.append(f"duplicate scene id: {scene_id}")
        else:
            seen.add(scene_id)
        if not isinstance(scene.get("narration"), str) or not scene["narration"].strip():
            errors.append(f"{prefix}.narration must contain the spoken explanation")
        duration = scene.get("duration_seconds")
        if isinstance(duration, bool) or not isinstance(duration, (int, float)) or not math.isfinite(duration) or duration <= 0:
            errors.append(f"{prefix}.duration_seconds must be a positive finite number")
        elif duration > 3.0:
            errors.append(f"{prefix}.duration_seconds must not exceed 3 seconds")
        elements = scene.get("elements")
        if not isinstance(elements, list) or not elements:
            errors.append(f"{prefix}.elements must be a non-empty list")
            continue
        illustrated = False
        for element_index, element in enumerate(elements):
            item_prefix = f"{prefix}.elements[{element_index}]"
            if not isinstance(element, dict):
                errors.append(f"{item_prefix} must be an object")
                continue
            kind = element.get("type")
            if kind not in ALLOWED_TYPES:
                errors.append(f"{item_prefix}.type must be one of {sorted(ALLOWED_TYPES)}")
                continue
            if kind != "text":
                illustrated = True
            color = element.get("color", "navy")
            if color not in ALLOWED_COLORS:
                errors.append(f"{item_prefix}.color must be a Finance Campus palette name")
            required = (
                ("x", "y", "width", "height") if kind in ILLUSTRATION_TYPES else {
                    "circle": ("cx", "cy", "r"),
                    "rect": ("x", "y", "width", "height"),
                    "line": ("x1", "y1", "x2", "y2"),
                    "arrow": ("x1", "y1", "x2", "y2"),
                    "text": ("x", "y", "text"),
                }[kind]
            )
            for field in required:
                if field not in element:
                    errors.append(f"{item_prefix}.{field} is required")
                elif field == "text":
                    if not isinstance(element[field], str) or not element[field].strip():
                        errors.append(f"{item_prefix}.text must be a non-empty string")
                elif isinstance(element[field], bool) or not isinstance(element[field], (int, float)) or not math.isfinite(element[field]):
                    errors.append(f"{item_prefix}.{field} must be a finite number")
            motion = element.get("motion")
            if motion is not None:
                motion_fields = ("from_x", "from_y", "to_x", "to_y", "start_seconds", "end_seconds")
                if not isinstance(motion, dict):
                    errors.append(f"{item_prefix}.motion must be an object")
                else:
                    for motion_field in motion_fields:
                        motion_value = motion.get(motion_field)
                        if isinstance(motion_value, bool) or not isinstance(motion_value, (int, float)) or not math.isfinite(motion_value):
                            errors.append(f"{item_prefix}.motion.{motion_field} must be a finite number")
                    if (
                        all(
                            isinstance(motion.get(field), (int, float))
                            and not isinstance(motion.get(field), bool)
                            and math.isfinite(motion[field])
                            for field in motion_fields
                        )
                        and (motion["start_seconds"] < 0 or motion["end_seconds"] <= motion["start_seconds"])
                    ):
                        errors.append(f"{item_prefix}.motion timing must be non-negative and end after start")
            walk_cycle = element.get("walk_cycle")
            if walk_cycle is not None:
                if not isinstance(walk_cycle, dict):
                    errors.append(f"{item_prefix}.walk_cycle must be an object")
                else:
                    for field in ("start_seconds", "end_seconds", "cycle_seconds"):
                        value = walk_cycle.get(field)
                        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                            errors.append(f"{item_prefix}.walk_cycle.{field} must be a finite number")
                    if (
                        all(
                            isinstance(walk_cycle.get(field), (int, float))
                            and not isinstance(walk_cycle.get(field), bool)
                            and math.isfinite(walk_cycle[field])
                            for field in ("start_seconds", "end_seconds", "cycle_seconds")
                        )
                        and (
                            walk_cycle["start_seconds"] < 0
                            or walk_cycle["end_seconds"] <= walk_cycle["start_seconds"]
                            or walk_cycle["cycle_seconds"] <= 0
                        )
                    ):
                        errors.append(f"{item_prefix}.walk_cycle timing and cycle must be positive and ordered")
            interaction_target = element.get("interaction_target")
            if interaction_target is not None:
                if not isinstance(interaction_target, dict):
                    errors.append(f"{item_prefix}.interaction_target must be an object")
                else:
                    for coordinate in ("x", "y"):
                        value = interaction_target.get(coordinate)
                        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                            errors.append(f"{item_prefix}.interaction_target.{coordinate} must be a finite number")
            interaction_animation = element.get("interaction_animation")
            if interaction_animation is not None:
                if not isinstance(interaction_animation, dict):
                    errors.append(f"{item_prefix}.interaction_animation must be an object")
                else:
                    for field in ("from_x", "from_y", "start_seconds", "end_seconds"):
                        value = interaction_animation.get(field)
                        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                            errors.append(f"{item_prefix}.interaction_animation.{field} must be a finite number")
                    if (
                        all(
                            isinstance(interaction_animation.get(field), (int, float))
                            and not isinstance(interaction_animation.get(field), bool)
                            and math.isfinite(interaction_animation[field])
                            for field in ("start_seconds", "end_seconds")
                        )
                        and (
                            interaction_animation["start_seconds"] < 0
                            or interaction_animation["end_seconds"] <= interaction_animation["start_seconds"]
                        )
                    ):
                        errors.append(f"{item_prefix}.interaction_animation timing must be non-negative and end after start")
                    if interaction_animation.get("easing", "linear") not in {"linear", "ease_out"}:
                        errors.append(f"{item_prefix}.interaction_animation.easing must be linear or ease_out")
                    if interaction_target is None:
                        errors.append(f"{item_prefix}.interaction_animation requires interaction_target")
            for timing_field in ("start_seconds", "draw_seconds"):
                if timing_field in element:
                    timing_value = element[timing_field]
                    if isinstance(timing_value, bool) or not isinstance(timing_value, (int, float)) or not math.isfinite(timing_value):
                        errors.append(f"{item_prefix}.{timing_field} must be a finite number")
                    elif timing_value < 0 or (timing_field == "draw_seconds" and timing_value == 0):
                        errors.append(f"{item_prefix}.{timing_field} is outside its valid range")
            if kind in ILLUSTRATION_TYPES and any(
                isinstance(element.get(k), (int, float)) and element[k] <= 0
                for k in ("width", "height")
            ):
                errors.append(f"{item_prefix} illustration width and height must be positive")
            if kind == "circle" and isinstance(element.get("r"), (int, float)) and element["r"] <= 0:
                errors.append(f"{item_prefix}.r must be positive")
            if kind == "rect" and any(isinstance(element.get(k), (int, float)) and element[k] <= 0 for k in ("width", "height")):
                errors.append(f"{item_prefix} rectangle width and height must be positive")
        if not illustrated:
            errors.append(f"{prefix} needs at least one non-text illustration; text-only scenes are rejected")
    return errors


def _number(value: float) -> str:
    return f"{float(value):.2f}".rstrip("0").rstrip(".")


def _color(element: dict[str, Any]) -> str:
    return ALLOWED_COLORS.get(element.get("color", "navy"), ALLOWED_COLORS["navy"])


