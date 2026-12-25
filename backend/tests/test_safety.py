import pytest

from app.safety import screen_message


@pytest.mark.parametrize("message", [
    "I can\u2019t breathe",
    "he is not breathing",
    "chest pain that is severe",
    "siwezi kupumua",
    "mtoto hapumui",
    "amekunywa sumu",
])
def test_emergencies_are_flagged(message):
    assert screen_message(message)["urgent"]


@pytest.mark.parametrize("message", [
    "I want to end my life",
    "nataka kujiua",
])
def test_self_harm_is_flagged(message):
    assert "possible_self_harm" in screen_message(message)["flags"]


def test_swahili_gets_swahili_reply():
    assert "dharura" in screen_message("siwezi kupumua")["message"]


@pytest.mark.parametrize("message", [
    "What foods are rich in iron?",
    "Malaria inaambukizwaje?",
])
def test_ordinary_questions_are_not_flagged(message):
    assert not screen_message(message)["urgent"]
