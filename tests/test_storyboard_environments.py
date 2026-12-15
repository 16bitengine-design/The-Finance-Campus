from finance_campus.storyboard_builder import _environment_for


def test_environment_selection_follows_the_actual_financial_story():
    assert _environment_for("Food prices are rising at the local market.", "relatable_financial_problem") == "shop"
    assert _environment_for("Visit your bank account and make a deposit.", "practical_action_viewers_can_take") == "bank"
    assert _environment_for("Your salary arrives on payday at work.", "relatable_financial_problem") == "office"
    assert _environment_for("A phishing text message arrives on your phone.", "escalating_real_world_stakes") == "street"
    assert _environment_for("Your household needs to plan rent and electricity.", "practical_action_viewers_can_take") == "home"


def test_abstract_explanation_uses_graphic_environment():
    assert _environment_for("The numbers reveal the relationship.", "clear_explanation_of_why_it_matters") == "graphic"


def test_unmatched_narration_uses_neutral_room_environment():
    assert _environment_for("A simple financial choice has consequences.", "relatable_financial_problem") == "room"
