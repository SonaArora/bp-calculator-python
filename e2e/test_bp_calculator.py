import re

from playwright.sync_api import Page, expect


def test_ideal_blood_pressure(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Systolic").fill("100")
    page.get_by_label("Diastolic").fill("70")
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_text("Ideal Blood Pressure")).to_be_visible()
    expect(page.get_by_role("button", name="Email")).to_be_visible()


def test_high_blood_pressure_offers_email(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Systolic").fill("150")
    page.get_by_label("Diastolic").fill("95")
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_text("High Blood Pressure")).to_be_visible()
    expect(page.get_by_role("button", name="Email")).to_be_visible()


def test_systolic_must_exceed_diastolic(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_label("Systolic").fill("80")
    page.get_by_label("Diastolic").fill("90")
    page.get_by_role("button", name="Submit").click()
    expect(
        page.get_by_text("Systolic must be greater than Diastolic")
    ).to_be_visible()