"""Turn an approved financial script into a colourful illustrated cartoon storyboard."""
from __future__ import annotations

import hashlib
import re
from typing import Any


SECTION_ORDER = (
    ("relatable_financial_problem", "The money problem"),
    ("escalating_real_world_stakes", "When the pressure grows"),
    ("clear_explanation_of_why_it_matters", "Understand what is happening"),
    ("hopeful_and_realistic_possibility", "A better way is possible"),
    ("practical_action_viewers_can_take", "Your next practical step"),
    ("empowering_close", "Small steps matter"),
)


VISUAL_PATTERNS = (
    (("compound", "compounding", "interest on interest"), ("coin", "bank", "savings_jar"), "Repeated growth can build on earlier growth"),
    (("inflation", "purchasing power", "prices rise", "price increases"), ("basket", "money_note", "coin"), "Rising prices reduce what the same money can buy"),
    (("repayment", "debt", "borrow", "borrowing", "loan", "credit"), ("calendar", "wallet", "money_note"), "Borrowed money creates a repayment obligation"),
    (("emergency fund", "emergency savings", "unexpected bill", "unexpected expense", "rainy day"), ("house", "wallet", "savings_jar"), "A reserve can absorb an unexpected cost"),
    (("budget", "spending plan", "allocate", "expenses"), ("wallet", "money_note", "savings_jar"), "Income is divided between needs and goals"),
    (("income", "payday", "salary", "wages", "earnings"), ("person", "money_note", "wallet"), "Earnings flow into the household budget"),
    (("invest", "investment", "stocks", "bonds", "etf", "portfolio"), ("chart", "coin", "bank"), "Investing puts money into assets that carry risk"),
    (("insurance", "cover", "premium", "claim", "risk"), ("shield", "house", "wallet"), "Protection helps manage specified financial risks"),
    (("scam", "fraud", "phishing", "fake investment"), ("phone", "wallet", "bank"), "A deceptive request can put money at risk"),
    (("save", "savings", "buffer", "fund", "deposit"), ("person", "savings_jar", "coin"), "Regular deposits build a financial buffer"),
)


def _visual_types(text: str, section: str) -> tuple[tuple[str, str, str], str, list[str]]:
    normalized = re.sub(r"[^a-z0-9 ]+", " ", text.casefold())
    normalized = re.sub(r"\s+", " ", normalized).strip()
    for phrases, objects, relationship in VISUAL_PATTERNS:
        matched = [phrase for phrase in phrases if phrase in normalized]
        if matched:
            return objects, relationship, matched
    defaults = {
        "relatable_financial_problem": (("person", "wallet", "coin"), "A household faces a money decision"),
        "escalating_real_world_stakes": (("house", "wallet", "money_note"), "Financial pressure affects everyday needs"),
        "clear_explanation_of_why_it_matters": (("bank", "money_note", "wallet"), "A financial mechanism links choices to outcomes"),
        "hopeful_and_realistic_possibility": (("person", "savings_jar", "coin"), "A manageable action can improve resilience"),
        "practical_action_viewers_can_take": (("wallet", "savings_jar", "coin"), "A practical step moves money toward a goal"),
        "empowering_close": (("person", "savings_jar", "coin"), "Consistent small actions can build progress"),
    }
    objects, relationship = defaults.get(section, (("person", "wallet", "coin"), "A financial choice has consequences"))
    return objects, relationship, []


def _environment_for(text: str, section: str) -> str:
    """Choose a concrete setting from the narrated situation, not section order."""
    value = text.casefold()
    if any(term in value for term in ("shop", "market", "grocer", "basket", "food", "prices", "inflation")):
        return "shop"
    if any(term in value for term in ("bank", "account", "deposit", "withdraw", "interest rate")):
        return "bank"
    if any(term in value for term in ("office", "workplace", "employer", "salary", "payday", "wages")):
        return "office"
    if any(term in value for term in ("street", "phone message", "text message", "phishing", "scammer")):
        return "street"
    if any(term in value for term in (
        "home", "household", "family", "rent", "kitchen", "electricity bill",
        "repair", "medical", "unexpected bill", "emergency", "saving", "savings",
        "buffer", "contribution", "income", "budget", "expense", "bill",
    )):
        return "home"
    if section in {"clear_explanation_of_why_it_matters", "empowering_close"}:
        return "graphic"
    return "room"


def _element(kind: str, x: float, y: float, width: float, height: float, color: str, start: float) -> dict[str, Any]:
    return {
        "type": kind,
        "x": round(x),
        "y": round(y),
        "width": round(width),
        "height": round(height),
        "color": color,
        "start_seconds": start,
        "draw_seconds": 0.85,
    }



def _resolve_scene_layout(elements: list[dict[str, Any]], width: int, height: int) -> None:
    """Place foreground actors and props in collision-free, readable zones.

    Room architecture is drawn by Remotion behind this layer. Foreground props
    are fitted into explicit slots to prevent money objects, furniture props and
    characters from being piled on top of one another.
    """
    actors = [item for item in elements if item.get("type") in {"person", "character"} and item.get("visible", True)]
    props = [
        item for item in elements
        if item.get("type") in {
            "wallet", "money_note", "savings_jar", "coin", "house", "bank",
            "phone", "shield", "calendar", "chart", "basket", "electricity", "transport", "medicine", "family",
        }
    ]
    # Two narrow columns on the right keep the protagonist's silhouette clear.
    # Three rows provide six distinct, non-overlapping foreground positions.
    slots = [
        (.25, .24), (.63, .24),
        (.25, .48), (.63, .48),
        (.25, .72), (.63, .72),
    ]
    if actors:
        # Reserve the first interaction prop beside the guide's reaching hand.
        # The remaining props use the general collision-free grid.
        guide = actors[0]
        guide_x = float(guide.get("x", 0))
        guide_y = float(guide.get("y", 0))
        guide_w = float(guide.get("width", 0))
        guide_h = float(guide.get("height", 0))
        adjacent_x = min(width * .78, guide_x + guide_w * .82)
        adjacent_y = min(height * .78, guide_y + guide_h * .30)
        slots = [(adjacent_x / width, adjacent_y / height), *slots]
    occupied: list[tuple[float, float, float, float]] = []
    for actor in actors:
        ax, ay = float(actor.get("x", 0)), float(actor.get("y", 0))
        # Reserve the guide's extended arm and hand as part of the actor footprint.
        aw, ah = float(actor.get("width", 0)) * 1.45, float(actor.get("height", 0))
        occupied.append((ax, ay, ax + aw, ay + ah))

    # Preserve narrative order, but assign each prop a separate safe slot.
    for prop in props:
        if prop.get("subject_card"):
            fx, fy = float(prop.get("x", 0)), float(prop.get("y", 0))
            fw, fh = float(prop.get("width", 0)), float(prop.get("height", 0))
            occupied.append((fx, fy, fx + fw, fy + fh))
            continue
        if prop.get("type") == "family":
            fx, fy = float(prop.get("x", 0)), float(prop.get("y", 0))
            fw, fh = float(prop.get("width", 0)), float(prop.get("height", 0))
            occupied.append((fx, fy, fx + fw, fy + fh))
            continue
        original_w = max(1.0, float(prop.get("width", width * .12)))
        original_h = max(1.0, float(prop.get("height", height * .10)))
        aspect = original_w / original_h
        fitted_w = min(width * .17, height * .12 * aspect)
        fitted_h = fitted_w / aspect
        fitted_h = min(fitted_h, height * .12)
        fitted_w = fitted_h * aspect
        placed = False
        for sx, sy in slots:
            px, py = width * sx, height * sy
            box = (px, py, px + fitted_w, py + fitted_h)
            if any(
                box[0] < other[2] and box[2] > other[0]
                and box[1] < other[3] and box[3] > other[1]
                for other in occupied
            ):
                continue
            # Coin artwork is centered on x/y; other props use top-left anchors.
            anchor_x = px + fitted_w * .5 if prop["type"] == "coin" else px
            anchor_y = py + fitted_h * .5 if prop["type"] == "coin" else py
            prop["x"], prop["y"] = round(anchor_x), round(anchor_y)
            prop["width"], prop["height"] = round(fitted_w), round(fitted_h)
            if isinstance(prop.get("motion"), dict):
                prop["motion"]["from_x"], prop["motion"]["from_y"] = round(anchor_x), round(anchor_y)
                prop["motion"]["to_x"] = round(anchor_x + fitted_w * .12)
                prop["motion"]["to_y"] = round(anchor_y - fitted_h * .12)
            occupied.append(box)
            placed = True
            break
        if not placed:
            # Too many props for the available safe slots: hide decorative
            # duplicates rather than allowing visual collisions.
            prop["end_seconds"] = min(float(prop.get("end_seconds", 9999)), 0.01)
    visible_props = [item for item in props if float(item.get("end_seconds", 9999)) > 0.01]
    if actors and visible_props:
        primary = actors[0]
        # Preserve the story-authored interaction point. Props have already
        # been moved into their final collision-free slots, so the gesture
        # target can now be resolved against their actual rendered positions.
        target = primary.get("interaction_target") or {
            "x": round(float(primary["x"]) + float(primary["width"]) * .92),
            "y": round(float(primary["y"]) + float(primary["height"]) * .58),
        }
        primary["interaction_target"] = target
        nearest_prop = min(
            visible_props,
            key=lambda item: (
                (float(item.get("x", 0)) + float(item.get("width", 0)) / 2 - target["x"]) ** 2
                + (float(item.get("y", 0)) + float(item.get("height", 0)) / 2 - target["y"]) ** 2
            ),
        )
        gesture_target = {
            "x": round(float(nearest_prop.get("x", 0)) + float(nearest_prop.get("width", 0)) / 2),
            "y": round(float(nearest_prop.get("y", 0)) + float(nearest_prop.get("height", 0)) / 2),
        }
        for beat_index, beat in enumerate(primary.get("gesture_beats", [])):
            # Each performance beat addresses a different visible story prop
            # where possible, so the guide demonstrates the narrated sequence
            # instead of repeating one empty reach toward a single point.
            beat_prop = visible_props[min(beat_index, len(visible_props) - 1)]
            beat["target_x"] = round(
                float(beat_prop.get("x", 0)) + float(beat_prop.get("width", 0)) / 2
            )
            beat["target_y"] = round(
                float(beat_prop.get("y", 0)) + float(beat_prop.get("height", 0)) / 2
            )


def _character_is_needed(text: str) -> bool:
    """Show the guide only when a human emotional reaction adds meaning."""
    cues = (
        "worried", "worry", "fear", "afraid", "stress", "stressed", "pressure",
        "overwhelmed", "struggle", "struggling", "confused", "confusion",
        "surprised", "shock", "regret", "relief", "relieved", "hope", "hopeful",
        "confident", "confidence", "proud", "excited", "frustrated", "anxious",
        "embarrassed", "disappointed", "tempted", "temptation",
    )
    value = text.casefold()
    return any(re.search(rf"\b{re.escape(cue)}\b", value) for cue in cues)


def _add_subject_visuals(elements: list[dict[str, Any]], text: str, width: int, height: int) -> None:
    """Add concrete, labelled visual subjects for nouns named in the narration."""
    value = text.casefold()
    expense_items = (
        ("food", ("food", "groceries", "meals"), "basket"),
        ("rent", ("rent", "landlord", "housing"), "house"),
        ("electricity", ("electricity", "power bill", "utility bill"), "electricity"),
        ("transport", ("transport", "bus fare", "taxi fare", "fuel", "commute"), "transport"),
        ("medicine", ("medicine", "medication", "pharmacy", "medical bills"), "medicine"),
    )
    found = [(label, kind) for label, terms, kind in expense_items if any(term in value for term in terms)]
    if found and any(term in value for term in ("expenditure", "expenses", "spending", "spend", "budget", "costs")):
        elements[:] = [item for item in elements if item.get("type") not in {"wallet", "money_note", "savings_jar", "coin", "house", "bank", "phone", "shield", "calendar", "chart", "basket", "arrow"}]
        for actor in elements:
            if actor.get("type") in {"person", "character"}:
                actor["visible"] = False
        cols = 3
        for index, (label, kind) in enumerate(found):
            col, row = index % cols, index // cols
            x = width * (.12 + col * .29)
            y = height * (.25 + row * .34)
            icon = _element(kind, x, y, width * .18, height * .17, "yellow", .35 + index * .22)
            icon["subject_card"] = True
            elements.append(icon)
            elements.append({
                "type": "text", "x": round(x - width * .015), "y": round(y + height * .22),
                "width": round(width * .22), "height": round(height * .06),
                "text": label.upper(), "font_size": max(28, round(width * .035)),
                "color": "navy", "start_seconds": .55 + index * .22, "draw_seconds": .35,
            })
    if re.search(r"\b(family|families|parents|children|household)\b", value):
        elements[:] = [item for item in elements if item.get("type") not in {"wallet", "money_note", "savings_jar", "coin", "house", "bank", "phone", "shield", "calendar", "chart", "basket", "arrow"}]
        for actor in elements:
            if actor.get("type") in {"person", "character"}:
                actor["visible"] = False
        family = _element("family", width * .32, height * .24, width * .38, height * .42, "coral", .4)
        family["subject_card"] = True
        elements.append(family)
    abstract_terms = (
        ("inflation", ("inflation",)), ("RISK", ("risk", "uncertainty")),
        ("OPPORTUNITY", ("opportunity", "potential")), ("DEBT", ("debt",)),
        ("FREEDOM", ("freedom", "financial independence")),
        ("CONFIDENCE", ("confidence", "self-belief")),
    )
    for index, (label, terms) in enumerate(abstract_terms):
        if any(term in value for term in terms):
            elements.append({
                "type": "text", "x": round(width * (.12 + index * .025)),
                "y": round(height * (.16 + index * .035)),
                "width": round(width * .72), "height": round(height * .12),
                "text": label.upper(), "font_size": max(44, round(width * .075)),
                "color": "coral" if label in {"RISK", "DEBT"} else "teal",
                "start_seconds": .6, "draw_seconds": .5,
            })
            break

def _scene_elements(text: str, section: str, title: str, width: int, height: int) -> list[dict[str, Any]]:
    """Compose a distinct illustrated story beat for each part of the lesson."""
    visual_objects, _, _ = _visual_types(text, section)
    # A stable per-video signature varies composition and accent choices without
    # introducing randomness between retries of the same production.
    signature = hashlib.sha256(f"{title}|{section}|{text}".encode()).hexdigest()
    variation = int(signature[:8], 16)
    shift_x = ((variation % 7) - 3) * width * .012
    shift_y = (((variation >> 4) % 5) - 2) * height * .009
    accent = ("navy", "teal", "yellow")[variation % 3]
    person = _element("person", width * .08, height * .18, height * .34, height * .65, accent, .15)
    # Original recurring Finance Campus guide; deliberately distinct from the
    # reference video's mascot and built from our own vector shapes in Remotion.
    person["character_id"] = "finance-campus-guide"
    person["skin_tone"] = "#965F45"
    person["hair_color"] = "#30221E"
    person["outfit_color"] = "#FFFFFF"
    person["trouser_color"] = "#243E68"
    person["visible"] = _character_is_needed(text)
    character_direction = {
        "relatable_financial_problem": ("worried", "worried"),
        "escalating_real_world_stakes": ("overwhelmed", "overwhelmed"),
        "clear_explanation_of_why_it_matters": ("thinking", "calm"),
        "hopeful_and_realistic_possibility": ("reaching", "calm"),
        "practical_action_viewers_can_take": ("determined", "determined"),
        "empowering_close": ("celebrating", "calm"),
    }
    person["pose"], person["expression"] = character_direction.get(
        section, ("neutral", "calm"),
    )
    paycheck = _element("money_note", width * .44, height * .40, width * .22, height * .16, "teal", .75)
    wallet = _element("wallet", width * .70, height * .57, width * .20, height * .13, "navy", 1.55)
    jar = _element("savings_jar", width * .44, height * .50, width * .22, height * .20, "teal", 1.75)
    coin = _element("coin", width * .70, height * .43, width * .08, height * .05, "yellow", 1.15)
    house = _element("house", width * .70, height * .32, width * .22, height * .20, "navy", 1.1)
    expense = _element("money_note", width * .44, height * .57, width * .22, height * .13, "yellow", 2.0)

    if section == "relatable_financial_problem":
        elements = [person, paycheck, {
            "type": "arrow", "x1": round(width*.39), "y1": round(height*.35),
            "x2": round(width*.53), "y2": round(height*.35), "color": "yellow",
            "start_seconds": 1.0, "draw_seconds": .45,
        }, {
            "type": "arrow", "x1": round(width*.53), "y1": round(height*.48),
            "x2": round(width*.64), "y2": round(height*.55), "color": "teal",
            "start_seconds": 1.3, "draw_seconds": .4,
        }, wallet, coin]
        wallet["open_animation"] = {
            "start_seconds": 2.0,
            "end_seconds": 3.0,
            "easing": "ease_out",
        }
        cash = _element("money_note", width * .64, height * .445, width * .16, height * .09, "teal", 2.55)
        cash["motion"] = {
            "from_x": round(width * .64), "from_y": round(height * .445),
            "to_x": round(width * .68), "to_y": round(height * .34),
            "start_seconds": 2.55, "end_seconds": 3.45,
            "easing": "ease_out",
        }
        elements.append(cash)
    elif section == "escalating_real_world_stakes":
        person["x"], person["y"] = round(width*.07), round(height*.10)
        person["width"], person["height"] = round(height*.40), round(height*.76)
        elements = [person, house, expense, {
            "type": "arrow", "x1": round(width*.70), "y1": round(height*.49),
            "x2": round(width*.48), "y2": round(height*.63), "color": "yellow",
            "start_seconds": 2.4, "draw_seconds": .5,
        }, wallet]
    elif section == "clear_explanation_of_why_it_matters":
        person["x"], person["y"] = round(width*.07), round(height*.10)
        person["width"], person["height"] = round(height*.40), round(height*.76)
        paycheck["x"], paycheck["y"] = round(width*.68), round(height*.30)
        paycheck["width"], paycheck["height"] = round(width*.20), round(height*.12)
        jar["x"], jar["y"] = round(width*.44), round(height*.50)
        jar["width"], jar["height"] = round(width*.22), round(height*.20)
        coin["x"], coin["y"] = round(width*.72), round(height*.56)
        coin["width"], coin["height"] = round(width*.08), round(height*.05)
        coin["motion"] = {
            "from_x": round(width*.72), "from_y": round(height*.56),
            "to_x": round(width*.82), "to_y": round(height*.46),
            "start_seconds": 2.0, "end_seconds": 4.2,
        }
        elements = [person, paycheck, {
            "type": "arrow", "x1": round(width*.29), "y1": round(height*.39),
            "x2": round(width*.43), "y2": round(height*.39), "color": "teal",
            "start_seconds": 1.35, "draw_seconds": .45,
        }, jar, coin]
    elif section == "hopeful_and_realistic_possibility":
        person["x"], person["y"] = round(width*.07), round(height*.10)
        person["width"], person["height"] = round(height*.40), round(height*.76)
        jar["x"], jar["y"] = round(width*.44), round(height*.50)
        jar["width"], jar["height"] = round(width*.22), round(height*.20)
        elements = [person, jar,
            _element("coin", width*.70, height*.39, width*.08, height*.05, "yellow", 1.1),
            _element("coin", width*.80, height*.48, width*.08, height*.05, "yellow", 1.8),
            {"type": "arrow", "x1": round(width*.38), "y1": round(height*.58),
             "x2": round(width*.43), "y2": round(height*.58), "color": "teal",
             "start_seconds": 2.2, "draw_seconds": .5}]
    elif section == "practical_action_viewers_can_take":
        person["x"], person["y"] = round(width*.07), round(height*.10)
        person["width"], person["height"] = round(height*.40), round(height*.76)
        paycheck["x"], paycheck["y"] = round(width*.68), round(height*.28)
        paycheck["width"], paycheck["height"] = round(width*.20), round(height*.12)
        jar["x"], jar["y"] = round(width*.44), round(height*.32)
        jar["width"], jar["height"] = round(width*.22), round(height*.20)
        coin["x"], coin["y"] = round(width*.72), round(height*.58)
        coin["width"], coin["height"] = round(width*.08), round(height*.05)
        coin["motion"] = {
            "from_x": round(width*.72), "from_y": round(height*.58),
            "to_x": round(width*.82), "to_y": round(height*.48),
            "start_seconds": 1.5, "end_seconds": 4.4,
        }
        elements = [person, paycheck, {
            "type": "arrow", "x1": round(width*.42), "y1": round(height*.58),
            "x2": round(width*.48), "y2": round(height*.58), "color": "yellow",
            "start_seconds": 1.0, "draw_seconds": .5,
        }, jar, coin]
    else:
        person["x"], person["y"] = round(width*.07), round(height*.10)
        person["width"], person["height"] = round(height*.40), round(height*.76)
        jar["x"], jar["y"] = round(width*.44), round(height*.46)
        jar["width"], jar["height"] = round(width*.22), round(height*.20)
        elements = [person, jar,
            _element("coin", width*.70, height*.39, width*.08, height*.05, "yellow", 1.0),
            _element("coin", width*.80, height*.48, width*.08, height*.05, "yellow", 1.7),
            _element("coin", width*.75, height*.56, width*.08, height*.05, "yellow", 2.35)]

    # Use the semantic mapper as the source of truth for the topic-specific
    # illustration so metadata and visible artwork cannot disagree.
    motif = next(
        (kind for kind in visual_objects if kind in {"phone", "shield", "basket", "calendar", "chart"}),
        None,
    )
    if motif:
        elements.append(_element(
            motif, width * .68, height * .105, width * .23, height * .17,
            "yellow" if motif in {"phone", "basket"} else "teal", 1.05,
        ))
        # Connect the metaphor to the decision instead of leaving it floating.
        elements.append({
            "type": "line",
            "x1": round(width * .66), "y1": round(height * .30),
            "x2": round(width * .78), "y2": round(height * .30),
            "color": "yellow", "start_seconds": 1.45, "draw_seconds": .35,
        })

    # Remotion owns the full setting illustration. Do not place generic room
    # planes, windows or tables over it: those overlays obscured the authored
    # shop, bank, office, home and street environments in the first production render.


    # Give the protagonist a specific physical relationship with the key prop.
    # Targets are expressed in storyboard canvas coordinates and are consumed by
    # the renderer when drawing the character's arm and hand.
    interaction_targets = {
        "relatable_financial_problem": ("receives_paycheck", width * .44, height * .48),
        "escalating_real_world_stakes": ("reaches_for_bill", width * .44, height * .635),
        "clear_explanation_of_why_it_matters": ("moves_money_to_savings", width * .44, height * .58),
        "hopeful_and_realistic_possibility": ("reaches_savings_jar", width * .44, height * .58),
        "practical_action_viewers_can_take": ("deposits_money", width * .44, height * .46),
        "empowering_close": ("protects_savings", width * .44, height * .56),
    }
    interaction, target_x, target_y = interaction_targets.get(
        section, ("neutral", width * .5, height * .5),
    )
    person["interaction"] = interaction
    # Preserve the authored narrative intent separately from the character's
    # physical hand anchor. The renderer uses the hand anchor for choreography;
    # the final layout uses the story target to choose the most relevant prop.
    person["story_interaction_target"] = {
        "x": round(target_x + shift_x),
        "y": round(target_y + shift_y),
    }
    person["interaction_target"] = {
        "x": round(float(person["x"]) + float(person["width"]) * .92),
        "y": round(float(person["y"]) + float(person["height"]) * .58),
    }
    # The guide performs several distinct, timed actions during each scene;
    # this replaces the old single reach that left long stretches visually idle.

    gesture_props = [
        item for item in elements
        if item is not person and item.get("type") in {
            "wallet", "money_note", "savings_jar", "coin", "house", "bank",
            "phone", "shield", "calendar", "chart", "basket",
        }
    ]
    gesture_props.sort(key=lambda item: (
        (float(item.get("x", 0)) + float(item.get("width", 0)) / 2 - target_x) ** 2
        + (float(item.get("y", 0)) + float(item.get("height", 0)) / 2 - target_y) ** 2
    ))
    if gesture_props:
        for beat_index, gesture_start in enumerate((0.95, 2.65, 4.45)):
            prop = gesture_props[min(beat_index, len(gesture_props) - 1)]
            person.setdefault("gesture_beats", []).append({
                "start_seconds": gesture_start,
                "peak_seconds": gesture_start + 0.32,
                "return_start_seconds": gesture_start + 0.58,
                "end_seconds": gesture_start + 0.92,
                "target_x": round(float(prop.get("x", 0)) + float(prop.get("width", 0)) / 2),
                "target_y": round(float(prop.get("y", 0)) + float(prop.get("height", 0)) / 2),
                "gesture": "point" if prop.get("type") in {"chart", "phone", "calendar", "bank"} else "reach",
            })
    if section in {"hopeful_and_realistic_possibility", "practical_action_viewers_can_take"}:
        walk_from_x = round(person["x"])
        person["motion"] = {
            "from_x": walk_from_x,
            "from_y": round(person["y"]),
            "to_x": round(walk_from_x + width * .07),
            "to_y": round(person["y"]),
            "start_seconds": .35,
            "end_seconds": 2.25,
            "easing": "ease_in_out",
        }
        person["walk_cycle"] = {
            "start_seconds": .8,
            "end_seconds": 2.4,
            "cycle_seconds": .52,
            "stride": .075,
        }

    # Every scene gives the guide a visible, purposeful body movement.
    # This is layered with the reach/gesture beats so the character does not
    # remain a static cut-out while only props and captions change.
    if "motion" not in person:
        person["motion"] = {
            "from_x": round(person["x"]),
            "from_y": round(person["y"]),
            "to_x": round(person["x"] + width * .025),
            "to_y": round(person["y"]),
            "start_seconds": .35,
            "end_seconds": 2.25,
            "easing": "ease_in_out",
        }
        person["walk_cycle"] = {
            "start_seconds": .45,
            "end_seconds": 1.75,
            "cycle_seconds": .48,
            "stride": .065,
        }

    # Add a supporting actor only when the narration describes social influence
    # or another person's behaviour; otherwise keep the scene focused.
    social_cues = (
        "friend", "friends", "family", "people", "everyone", "others",
        "social", "comparison", "pressure", "partner", "children",
        "colleague", "colleagues", "employer", "boss",
    )
    if _character_is_needed(text) and any(term in text.casefold() for term in social_cues):
        supporting = _element(
            "person", width * .68, height * .28, height * .20, height * .38,
            "yellow", .55,
        )
        supporting["character_id"] = "finance-campus-supporting-character"
        supporting["skin_tone"] = "#6F4938"
        supporting["hair_color"] = "#4A3026"
        supporting["outfit_color"] = "#FFFFFF"
        supporting["trouser_color"] = "#243E68"
        supporting["visible"] = _character_is_needed(text)
        supporting["pose"] = "concerned"
        supporting["expression"] = "worried"
        # Give the second character an active role in the scene: they lean into
        # the shared decision, gesture toward the same story prop, then settle.
        shared_target_x = round(width * .56 + shift_x)
        shared_target_y = round(height * .55 + shift_y)
        supporting["interaction"] = "responds_to_shared_decision"
        supporting["interaction_target"] = {
            "x": shared_target_x,
            "y": shared_target_y,
        }
        supporting["interaction_animation"] = {
            "from_x": round(supporting["x"] + supporting["width"]),
            "from_y": round(supporting["y"] + supporting["height"] * .32),
            "start_seconds": 2.25,
            "end_seconds": 3.15,
            "return_start_seconds": 3.45,
            "return_end_seconds": 4.15,
            "easing": "ease_out",
        }
        supporting["gesture_beats"] = [{
            "start_seconds": 4.45,
            "peak_seconds": 4.9,
            "return_start_seconds": 5.1,
            "end_seconds": 5.55,
            "target_x": shared_target_x,
            "target_y": shared_target_y,
            "gesture": "point",
        }]
        supporting["motion"] = {
            "from_x": round(supporting["x"]),
            "from_y": round(supporting["y"]),
            "to_x": round(supporting["x"] - width * .018),
            "to_y": round(supporting["y"]),
            "start_seconds": .8,
            "end_seconds": 1.8,
            "easing": "ease_in_out",
        }
        supporting["walk_cycle"] = {
            "start_seconds": .8,
            "end_seconds": 1.8,
            "cycle_seconds": .5,
            "stride": .05,
        }
        elements.append(supporting)

    # Scene headings are omitted; synchronized narration captions carry the words.
    _add_subject_visuals(elements, text, width, height)
    elements.sort(key=lambda item: float(item.get("start_seconds", 0)))
    # Apply the script-specific composition offset to the full illustration group.
    for item in elements:
        if "x" in item and item["type"] != "text":
            item["x"] = round(item["x"] + shift_x)
        if "y" in item and item["type"] != "text":
            item["y"] = round(item["y"] + shift_y)
        if isinstance(item.get("motion"), dict):
            for coordinate in ("from_x", "to_x"):
                item["motion"][coordinate] = round(item["motion"][coordinate] + shift_x)
            for coordinate in ("from_y", "to_y"):
                item["motion"][coordinate] = round(item["motion"][coordinate] + shift_y)
        # Keep every character-local/world-space interaction anchor aligned
        # with the same composition offset applied to the character artwork.
        for target_key in ("interaction_target", "story_interaction_target"):
            target = item.get(target_key)
            if isinstance(target, dict):
                target["x"] = round(target["x"] + shift_x)
                target["y"] = round(target["y"] + shift_y)
        interaction_animation = item.get("interaction_animation")
        if isinstance(interaction_animation, dict):
            for coordinate in ("from_x", "to_x"):
                if coordinate in interaction_animation:
                    interaction_animation[coordinate] = round(interaction_animation[coordinate] + shift_x)
            for coordinate in ("from_y", "to_y"):
                if coordinate in interaction_animation:
                    interaction_animation[coordinate] = round(interaction_animation[coordinate] + shift_y)
        for gesture in item.get("gesture_beats", []):
            gesture["target_x"] = round(gesture["target_x"] + shift_x)
            gesture["target_y"] = round(gesture["target_y"] + shift_y)
        if item["type"] in {"coin", "money_note", "savings_jar"}:
            item["color"] = accent
    elements.sort(key=lambda item: float(item.get("start_seconds", 0)))
    _resolve_scene_layout(elements, width, height)
    return elements


def build_storyboard(
    script: dict[str, Any],
    *,
    video_format: str = "short",
    disclaimer_config: dict[str, Any],
) -> dict[str, Any]:
    """Build six illustrated teaching scenes plus a spoken/visible disclaimer scene.

    This is a deterministic visual mapper, not a generative AI illustrator. It
    chooses appropriate illustrated financial objects from each approved section.
    """
    if video_format not in {"short", "long"}:
        raise ValueError("video_format must be 'short' or 'long'")
    width, height = (1778, 1000)
    scenes: list[dict[str, Any]] = []

    for index, (section, title) in enumerate(SECTION_ORDER):
        narration = str(script["sections"][section]).strip()
        (visual_objects, visual_relationship, matched_terms) = _visual_types(narration, section)
        scenes.append({
            "visual_style": "bright_2d_cartoon_explainer",
            "palette": ["sky_blue", "lavender", "navy", "teal", "coral", "yellow", "cream", "white", "ink"],
            "character_performance_required": True,
            "narration_synchronized_action_required": True,
            "id": section.replace("_", "-"),
            "narration": narration,
            "duration_seconds": 5.0,
            "minimum_duration_seconds": 5.0,
            "visual_intent": visual_relationship,
            "environment": _environment_for(narration, section),
            "visual_objects": list(visual_objects),
            "matched_visual_terms": matched_terms,
            "visual_signature": hashlib.sha256(f"{script['title']}|{section}|{narration}".encode()).hexdigest()[:16],
            "elements": _scene_elements(narration, section, title, width, height),
        })

    # No disclaimer card or spoken disclaimer is added to the creative timeline.
    # The canonical disclaimer is appended to YouTube/TikTok descriptions.
    return {
        "visual_style": "bright_2d_cartoon_explainer",
        "visual_palette": ["sky_blue", "navy", "teal", "coral", "yellow", "cream", "white", "ink"],
        "title": str(script["title"]).strip(),
        "canvas": {"width": width, "height": height},
        "scenes": scenes,
    }
