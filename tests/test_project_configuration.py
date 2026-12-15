from finance_campus.config import (
    load_yaml,
    validate_branding,
    validate_disclaimer,
    validate_settings,
)


def test_brand_configuration_passes():
    assert validate_branding(load_yaml("config/branding.yaml")) == []


def test_disclaimer_configuration_passes():
    assert validate_disclaimer(load_yaml("config/disclaimer.yaml")) == []


def test_publishing_starts_disabled():
    settings = load_yaml("config/settings.yaml")
    assert settings["production"]["publishing_enabled"] is False
    assert settings["platforms"]["youtube"]["enabled"] is False
    assert settings["platforms"]["tiktok"]["enabled"] is False



def test_operational_settings_pass_release_safety_validation():
    assert validate_settings(load_yaml("config/settings.yaml")) == []


def test_operational_settings_reject_early_publishing_activation():
    settings = load_yaml("config/settings.yaml")
    settings["production"]["publishing_enabled"] = True
    assert any("Publishing must remain disabled" in error for error in validate_settings(settings))


def test_operational_settings_reject_non_kokoro_narration():
    settings = load_yaml("config/settings.yaml")
    settings["audio"]["provider"] = "other"
    assert any("Kokoro" in error for error in validate_settings(settings))


def test_operational_settings_require_visual_review_until_semantic_qc_exists():
    settings = load_yaml("config/settings.yaml")
    settings["automation"]["require_human_visual_review_before_release"] = False
    assert any("Human visual review" in error for error in validate_settings(settings))


def test_visual_identity_and_duration_targets_are_canonical():
    settings = load_yaml("config/settings.yaml")
    assert settings["visual_identity"]["style"] == "bright_colourful_2d_cartoon_explainer"
    assert settings["production"]["shorts_target_seconds"] == [45, 90]
    assert settings["production"]["long_form_target_minutes"] == [5, 10]


def test_operational_settings_reject_superseded_visual_identity():
    settings = load_yaml("config/settings.yaml")
    settings["visual_identity"]["style"] = "unapproved_visual_style"
    assert any("official colourful 2D cartoon" in error for error in validate_settings(settings))


def test_operational_settings_reject_superseded_short_duration():
    settings = load_yaml("config/settings.yaml")
    settings["production"]["shorts_target_seconds"] = [30, 120]
    assert any("45–90 seconds" in error for error in validate_settings(settings))
