"""Fail-closed provenance check for non-code media assets."""
from __future__ import annotations
import json
from pathlib import Path

MEDIA_SUFFIXES={".png",".jpg",".jpeg",".webp",".gif",".svg",".mp4",".mov",".webm",".mp3",".wav",".ogg",".flac",".ttf",".otf",".woff",".woff2",".pdf"}
ASSET_ROOTS=("assets","public","renderer/remotion/public")
VALID_ORIGINS={"original_created","commissioned","licensed","public_domain"}

def validate_asset_register(root: Path | None=None) -> list[str]:
    """Ensure every media file has a complete, commercially compatible rights record."""
    root=root or Path(__file__).resolve().parents[2]
    register=root/"production"/"asset-register.json"
    if not register.is_file(): return ["Missing production/asset-register.json"]
    try: data=json.loads(register.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc: return [f"Cannot read asset register: {exc}"]
    if data.get("schema_version")!=1 or not isinstance(data.get("assets"),list):
        return ["Asset register must use schema_version 1 and an assets list"]
    errors=[]; records={}
    required=("path","origin","creator","rights_basis","commercial_use","evidence","attribution","reviewer","review_date")
    for i,item in enumerate(data["assets"]):
        if not isinstance(item,dict):
            errors.append(f"Asset record {i} must be an object"); continue
        missing=[key for key in required if key not in item or item[key] in (None,"")]
        if missing:
            errors.append(f"Asset record {i} missing: {', '.join(missing)}"); continue
        path=item["path"]
        if not isinstance(path,str) or path.startswith("/") or ".." in Path(path).parts:
            errors.append(f"Asset record {i} has an unsafe repository path"); continue
        if path in records:
            errors.append(f"Duplicate asset record: {path}"); continue
        records[path]=item
        if item["origin"] not in VALID_ORIGINS: errors.append(f"{path}: unsupported origin")
        if item["commercial_use"] is not True: errors.append(f"{path}: commercial-use rights are not explicitly approved")
        if not isinstance(item["evidence"],str) or not item["evidence"].strip(): errors.append(f"{path}: rights evidence is missing")
        if not isinstance(item["reviewer"],str) or not item["reviewer"].strip(): errors.append(f"{path}: reviewer is missing")
        if not isinstance(item["review_date"],str) or len(item["review_date"])<10: errors.append(f"{path}: review date must be YYYY-MM-DD")
    discovered=set()
    for folder in ASSET_ROOTS:
        base=root/folder
        if base.exists():
            discovered.update(p.relative_to(root).as_posix() for p in base.rglob("*") if p.is_file() and p.suffix.lower() in MEDIA_SUFFIXES)
    for path in sorted(discovered-records.keys()): errors.append(f"{path}: media file has no provenance record")
    for path in sorted(records.keys()-discovered): errors.append(f"{path}: registered media file does not exist in approved asset directories")
    return errors
