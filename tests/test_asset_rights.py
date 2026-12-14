import json
from pathlib import Path

from finance_campus.asset_rights import validate_asset_register


def _write_register(root: Path, assets: list[dict]) -> None:
    production = root / "production"
    production.mkdir(exist_ok=True)
    (production / "asset-register.json").write_text(
        json.dumps({"schema_version": 1, "assets": assets}),
        encoding="utf-8",
    )


def test_empty_register_passes_when_no_media_assets_exist(tmp_path: Path):
    _write_register(tmp_path, [])
    assert validate_asset_register(tmp_path) == []


def test_unregistered_media_file_fails_closed(tmp_path: Path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "assets" / "borrowed-character.png").write_bytes(b"placeholder")
    _write_register(tmp_path, [])
    assert any("no provenance record" in error for error in validate_asset_register(tmp_path))


def test_noncommercial_asset_is_rejected(tmp_path: Path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "assets" / "art.svg").write_text("<svg/>", encoding="utf-8")
    record = {
        "path": "assets/art.svg",
        "origin": "licensed",
        "creator": "Artist",
        "rights_basis": "Non-commercial licence",
        "commercial_use": False,
        "evidence": "https://example.com/licence",
        "attribution": "Required",
        "reviewer": "Reviewer",
        "review_date": "2026-12-14",
    }
    _write_register(tmp_path, [record])
    assert any(
        "commercial-use rights" in error for error in validate_asset_register(tmp_path)
    )


def test_invalid_top_level_json_shape_fails_closed(tmp_path: Path):
    production = tmp_path / "production"
    production.mkdir()
    (production / "asset-register.json").write_text("[]", encoding="utf-8")
    assert "object" in validate_asset_register(tmp_path)[0]
