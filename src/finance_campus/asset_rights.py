"""Fail-closed provenance check for non-code media assets."""
from __future__ import annotations

import json
from pathlib import Path

MEDIA_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".mp4", ".mov",
    ".webm", ".mp3", ".wav", ".ogg", ".flac", ".ttf", ".otf",
    ".woff", ".woff2", ".pdf",
}
ASSET_ROOTS = ("assets", "public", "renderer/remotion/public")
VALID_ORIGINS = {"original_created", "commissioned", "licensed", "public_domain"}
REQUIRED_FIELDS = (
    "path", "origin", "creator", "rights_basis", "commercial_use",
    "evidence", "attribution", "reviewer", "review_date",
)


def validate_asset_register(root: Path | None = None) -> list[str]:
    """Ensure every tracked media file has a complete commercial-rights record."""
    root = root or Path(__file__).resolve().parents[2]
    register = root / "production" / "asset-register.json"
    if not register.is_file():
        return ["Missing production/asset-register.json"]
    try:
        data = json.loads(register.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot read asset register: {exc}"]
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        return ["Asset register must be an object using schema_version 1"]
    assets = data.get("assets")
    if not isinstance(assets, list):
        return ["Asset register must contain an assets list"]

    errors: list[str] = []
    records: dict[str, dict] = {}
    for index, item in enumerate(assets):
        if not isinstance(item, dict):
            errors.append(f"Asset record {index} must be an object")
            continue
        missing = [
            key for key in REQUIRED_FIELDS
            if key not in item or item[key] is None or item[key] == ""
        ]
        if missing:
            errors.append(f"Asset record {index} missing: {', '.join(missing)}")
            continue
        path = item["path"]
        if (
            not isinstance(path, str)
            or not path
            or path.startswith("/")
            or "\\" in path
            or ".." in Path(path).parts
        ):
            errors.append(f"Asset record {index} has an unsafe repository path")
            continue
        if path in records:
            errors.append(f"Duplicate asset record: {path}")
            continue
        records[path] = item
        if item["origin"] not in VALID_ORIGINS:
            errors.append(f"{path}: unsupported origin")
        if item["commercial_use"] is not True:
            errors.append(f"{path}: commercial-use rights are not explicitly approved")
        for field in ("evidence", "reviewer", "rights_basis", "creator"):
            if not isinstance(item[field], str) or not item[field].strip():
                errors.append(f"{path}: {field} must be a non-empty string")
        review_date = item["review_date"]
        if not isinstance(review_date, str) or len(review_date) != 10:
            errors.append(f"{path}: review_date must use YYYY-MM-DD")
        elif (
            review_date[4] != "-"
            or review_date[7] != "-"
            or not (review_date[:4] + review_date[5:7] + review_date[8:]).isdigit()
        ):
            errors.append(f"{path}: review_date must use YYYY-MM-DD")

    discovered: set[str] = set()
    for folder in ASSET_ROOTS:
        base = root / folder
        if base.exists():
            discovered.update(
                path.relative_to(root).as_posix()
                for path in base.rglob("*")
                if path.is_file() and path.suffix.lower() in MEDIA_SUFFIXES
            )
    for path in sorted(discovered - records.keys()):
        errors.append(f"{path}: media file has no provenance record")
    for path in sorted(records.keys() - discovered):
        errors.append(f"{path}: registered media file does not exist in approved asset directories")
    return errors
