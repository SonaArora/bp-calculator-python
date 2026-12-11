from calculator.blood_pressure import BPCategory, build_email_link, categorise
from datetime import datetime
from urllib.parse import unquote


def test_categorise_when_systolic_is_140():
    assert categorise(140, 89) == BPCategory.HIGH


def test_categorise_when_diastolic_is_90():
    assert categorise(130, 90) == BPCategory.HIGH


def test_categorise_when_systolic_is_120():
    assert categorise(120, 80) == BPCategory.PRE_HIGH


def test_categorise_when_diastolic_is_88():
    assert categorise(110, 88) == BPCategory.PRE_HIGH


def test_categorise_when_systolic_is_118():
    assert categorise(118, 79) == BPCategory.IDEAL


def test_categorise_when_diastolic_is_60():
    assert categorise(90, 60) == BPCategory.IDEAL


def test_categorise_when_systolic_is_85():
    assert categorise(85, 60) == BPCategory.LOW


def test_low_at_min_values():
    assert categorise(70, 40) == BPCategory.LOW


def test_categorise_when_systolic_is_100_and_diastolic_50():
    assert categorise(100, 50) == BPCategory.LOW


def test_categorise_when_systolic_is_130_and_diastolic_50():
    assert categorise(130, 50) == BPCategory.PRE_HIGH


def test_email_link():
    now = datetime.now().astimezone()
    link = build_email_link(130, 70, BPCategory.PRE_HIGH)
    text = unquote(link)

    assert link.startswith("mailto:?subject=")
    assert f"On {now:%d %B %Y}" in text
    assert "my reading was 130/70 mmHg" in text
    assert "Pre-High Blood Pressure" in text
