from pathlib import Path
import json
from finance_campus.asset_rights import validate_asset_register

def test_empty_register_passes_when_no_media_assets_exist(tmp_path: Path):
    (tmp_path/"production").mkdir()
    (tmp_path/"production"/"asset-register.json").write_text(json.dumps({"schema_version":1,"assets":[]}),encoding="utf-8")
    assert validate_asset_register(tmp_path)==[]

def test_unregistered_media_file_fails_closed(tmp_path: Path):
    (tmp_path/"production").mkdir(); (tmp_path/"assets").mkdir()
    (tmp_path/"assets"/"borrowed-character.png").write_bytes(b"placeholder")
    (tmp_path/"production"/"asset-register.json").write_text(json.dumps({"schema_version":1,"assets":[]}),encoding="utf-8")
    assert any("no provenance record" in e for e in validate_asset_register(tmp_path))

def test_noncommercial_asset_is_rejected(tmp_path: Path):
    (tmp_path/"production").mkdir(); (tmp_path/"assets").mkdir()
    (tmp_path/"assets"/"art.svg").write_text("<svg/>",encoding="utf-8")
    record={"path":"assets/art.svg","origin":"licensed","creator":"Artist","rights_basis":"Non-commercial licence","commercial_use":False,"evidence":"https://example.com/licence","attribution":"Required","reviewer":"Reviewer","review_date":"2026-12-14"}
    (tmp_path/"production"/"asset-register.json").write_text(json.dumps({"schema_version":1,"assets":[record]}),encoding="utf-8")
    assert any("commercial-use rights" in e for e in validate_asset_register(tmp_path))
