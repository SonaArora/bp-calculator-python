from enum import StrEnum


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
