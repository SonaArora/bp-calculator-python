from datetime import datetime
from enum import StrEnum
from urllib.parse import quote, urlencode


class BPCategory(StrEnum):
    LOW = "Low Blood Pressure"
    IDEAL = "Ideal Blood Pressure"
    PRE_HIGH = "Pre-High Blood Pressure"
    HIGH = "High Blood Pressure"


def categorise(systolic: int, diastolic: int) -> BPCategory:
    if systolic >= 140 or diastolic >= 90:
        return BPCategory.HIGH
    if systolic >= 120 or diastolic >= 80:
        return BPCategory.PRE_HIGH
    if systolic >= 90 and diastolic >= 60:
        return BPCategory.IDEAL
    return BPCategory.LOW


def build_email_link(systolic: int, diastolic: int, category: str) -> str:
    now = datetime.now().astimezone()
    message = {
        "subject": "My blood pressure result",
        "body": (
            f"On {now:%d %B %Y at %H:%M %Z}, my reading was "
            f"{systolic}/{diastolic} mmHg ({category})."
        ),
    }
    return "mailto:?" + urlencode(message, quote_via=quote)
