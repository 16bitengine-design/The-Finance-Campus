"""Deterministic script drafting from researched topic briefs.

No paid API or external model is called. Generated drafts are candidates only:
source support and editorial accuracy must pass validation before production.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from finance_campus.topics import load_topics


def _safe_slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")


def generate_script(topic: dict[str, Any], *, duration: str = "short") -> dict[str, Any]:
    """Generate a complete structured draft from a researched topic's editorial brief."""
    if duration not in {"short", "long"}:
        raise ValueError("duration must be 'short' or 'long'")
    brief = topic.get("editorial_brief")
    if not isinstance(brief, dict):
        raise TypeError("Topic has no editorial_brief; research and approve its brief first")
    required = ("problem", "stakes", "explanation", "action")
    if any(not isinstance(brief.get(key), str) or not brief[key].strip() for key in required):
        raise ValueError("Topic editorial brief is incomplete")
    source_records = topic.get("research_sources", [])
    if not isinstance(source_records, list) or not source_records:
        raise ValueError("Topic has no checked research source record")
    if not all(item.get("verification") == "reachable_and_keyword_checked" for item in source_records):
        raise ValueError("Topic source has not passed the source reachability and relevance check")

    problem = brief["problem"]
    stakes = brief["stakes"]
    explanation = brief["explanation"]
    action = brief["action"]
    inspiration = topic.get("inspiration")
    inspiration_line = ""
    if inspiration is not None:
        if not isinstance(inspiration, dict):
            raise ValueError("inspiration must be a structured, source-verified record")
        required_inspiration = ("kind", "author", "work", "source_url", "text")
        if any(not isinstance(inspiration.get(key), str) or not inspiration[key].strip() for key in required_inspiration):
            raise ValueError("inspiration requires kind, author, work, source_url and text")
        source_url = inspiration["source_url"].strip()
        if not source_url.startswith(("https://", "http://")):
            raise ValueError("inspiration source_url must be HTTP(S)")
        if inspiration.get("verification") != "author_and_original_work_verified":
            raise ValueError("inspiration author and original work must be verified")
        if inspiration["kind"] == "paraphrase":
            if inspiration.get("original_wording_reused") is True:
                raise ValueError("paraphrased inspiration must use independently written wording")
            inspiration_line = (
                f" A useful idea discussed by {inspiration['author']} in "
                f"{inspiration['work']} is this: {inspiration['text']}"
            )
        elif inspiration["kind"] == "direct_quote":
            if inspiration.get("rights_basis") not in {"public_domain", "permission_granted", "compatible_license"}:
                raise ValueError("direct quotation requires verified public-domain status, permission or a compatible licence")
            if inspiration.get("rights_verified") is not True:
                raise ValueError("direct quotation rights must be verified for the intended use and territory")
            if len(inspiration["text"].split()) > 15:
                raise ValueError("direct quotation exceeds the project's 15-word editorial limit")
            inspiration_line = (
                f" As {inspiration['author']} wrote in {inspiration['work']}: "
                f"“{inspiration['text']}”"
            )
        else:
            raise ValueError("inspiration kind must be paraphrase or direct_quote")
    if duration == "short":
        sections = {
            "relatable_financial_problem": f"Have you ever found yourself in this situation? {problem} Listen closely: this is not just about money. It is about the decision happening underneath the transaction.",
            "escalating_real_world_stakes": f"Here is the part people often miss: {stakes} And this is where the pattern tightens its grip. What feels small today can shape tomorrow's choices.",
            "clear_explanation_of_why_it_matters": f"Here is the money lesson: {explanation}{inspiration_line} Understand the mechanism. Name the trade-off. Then decide with your eyes open.",
            "hopeful_and_realistic_possibility": "Hear this clearly: your present circumstances are not your identity. You do not need a perfect income or a heroic overnight transformation. You need one honest decision, repeated with discipline and adapted to real life.",
            "practical_action_viewers_can_take": f"Try this: {action} Make it your next move. Keep it realistic. Execute it consistently.",
            "empowering_close": "Stand by your priorities. Do not measure your progress by appearances or someone else's timeline. You are not here to impress the crowd; you are here to build options. Learn, apply, and grow.",
        }
        target_seconds = [45, 90]
    else:
        sections = {
            "relatable_financial_problem": f"Start with an honest question: have you ever recognised this pattern in your own life? {problem} Look beyond the transaction. What belief, fear, habit or pressure is driving the decision? This can happen at many income levels and in very different households.",
            "escalating_real_world_stakes": f"The problem is not always obvious at first. {stakes} And when the pattern repeats, it can influence confidence, relationships, choices and the options available when life changes. Do not ignore the pattern; understand it.",
            "clear_explanation_of_why_it_matters": f"The key idea is simple: {explanation} This is not a verdict on your character. It is a mechanism you can learn to recognise. Once you can name the behaviour and understand the financial trade-off, you can choose a more deliberate response.",
            "hopeful_and_realistic_possibility": "Now hear this: change does not require a perfect income, perfect discipline or an overnight transformation. It can begin with noticing one trigger, setting one boundary or repeating one manageable habit. Progress should fit real circumstances. The objective is not perfection; it is greater control over the next decision.",
            "practical_action_viewers_can_take": f"Here is your next move: {action} Put the step on a calendar, make it small enough to repeat and review what happens. If the decision is complex, seek qualified help before acting.",
            "empowering_close": "You are not defined by your current balance or your past mistakes. Take responsibility without taking on shame. Set your priorities, protect your options and measure progress against your own starting point. Do not surrender your future to appearances or someone else's timeline. Learn, apply, and grow.",
        }
        target_seconds = [300, 600]

    spoken_text = " ".join(sections.values())
    spoken_word_count = len(re.findall(r"\b[\w’'-]+\b", spoken_text))
    estimated_duration_seconds = round(spoken_word_count / 145 * 60)
    duration_fit = (
        "under_target" if estimated_duration_seconds < target_seconds[0]
        else "over_target" if estimated_duration_seconds > target_seconds[1]
        else "within_target"
    )

    return {
        "id": f"{topic.get('id', 'TFC-UNASSIGNED')}-{duration.upper()}",
        "title": topic["title"],
        "category": topic["category"],
        "related_concepts": topic.get("related_concepts") or topic.get("keywords", []),
        "geographic_relevance": topic.get("geographic_relevance", ["global"]),
        "target_audience": topic.get("target_audience", []),
        "format": duration,
        "editorial_lens": "psychological_finance",
        "narrative_voice": {
            "blend": [
                "preacher_conviction", "motivational_energy", "statesperson_rhetoric",
                "superheroic_agency", "villain_strategist_intensity",
                "army_general_command", "entrepreneurial_ownership",
            ],
            "delivery_notes": "Commanding, cinematic, deliberate and emotionally forceful; vary sentence length, use purposeful pauses and memorable repetition. Remain evidence-led, nonpartisan and non-shaming.",
        },
        "target_duration_seconds": target_seconds,
        "sections": sections,
        "sources": [item["url"] for item in source_records],
        "inspiration": inspiration,
        "source_records": source_records,
        "claims": [
            {
                "text": explanation,
                "sources": [item["url"] for item in source_records],
                "verification_status": "source_linked_needs_claim_level_review",
            }
        ],
        "hypothetical_examples": [],
        "description": (
            f"Learn about {topic['title'].casefold()} with The Finance Campus. "
            "Educational content only; not personalized financial, investment, tax or legal advice. "
            "Consult a qualified professional about your circumstances."
        ),
        "script_generation": {
            "method": "deterministic_psychological_finance_rhetorical_template",
            "human_or_claim_level_review_required": True,
            "approved_for_production": False,
            "spoken_word_count": spoken_word_count,
            "estimated_duration_seconds": estimated_duration_seconds,
            "duration_fit": duration_fit,
            "words_per_minute_assumption": 145,
        },
    }


def generate_from_library(
    library_path: str | Path,
    topic_id: str,
    output_path: str | Path,
    *,
    duration: str = "short",
) -> dict[str, Any]:
    topics = load_topics(library_path)
    topic = next((item for item in topics if item.get("id") == topic_id), None)
    if topic is None:
        raise ValueError(f"Topic ID not found in library: {topic_id}")
    script = generate_script(topic, duration=duration)
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    temporary.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(destination)
    return {"script": script, "saved_to": str(destination), "status": "candidate_needs_review"}

def generate_pending_scripts(
    library_path: str | Path,
    output_dir: str | Path,
    *,
    duration: str = "short",
) -> dict[str, Any]:
    """Draft candidates for eligible topics, skipping existing files and unreviewed PDFs."""
    topics = load_topics(library_path)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    generated: list[str] = []
    skipped: list[dict[str, str]] = []
    for topic in topics:
        topic_id = str(topic.get("id", ""))
        if not topic_id:
            skipped.append({"topic_id": "", "reason": "missing topic ID"})
            continue
        output = destination / f"{_safe_slug(topic_id)}-{duration}.json"
        if output.exists():
            continue
        try:
            generate_from_library(library_path, topic_id, output, duration=duration)
            generated.append(str(output))
        except ValueError as exc:
            skipped.append({"topic_id": topic_id, "reason": str(exc)})
    return {
        "generated_count": len(generated),
        "generated": generated,
        "skipped": skipped,
        "status": "candidate_only_no_production_or_publishing",
    }
