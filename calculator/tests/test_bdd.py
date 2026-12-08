from pytest_bdd import given, parsers, scenarios, when, then

scenarios("features/blood_pressure.feature")


@given("I am on calculator page")
def on_calculator_page(client):
    assert client.get("/").status_code == 200


@when(
    parsers.parse(
        "I submit systolic {systolic:d} and diastolic {diastolic:d}"
    ),
    target_fixture="response",
)
def submit_reading(client, systolic, diastolic):
    return client.post("/", {"systolic": systolic, "diastolic": diastolic})


@then(parsers.parse('I see "{message}"'))
def see_message(response, message):
    assert message in response.content.decode()


@then(parsers.parse('the category is "{category}"'))
def category_is(response, category):
    assert response.context["category"] == category


@then("no category is shown")
def no_category(response):
    assert response.context["category"] is None
