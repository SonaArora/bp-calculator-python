from calculator.blood_pressure import BPCategory


def test_index_show_default_values(client):
    response = client.get("/")
    html = response.content.decode()
    assert response.status_code == 200
    assert 'value="100"' in html
    assert 'value="60"' in html
    assert response.context["category"] is None


def test_index_post_show_valid_bpcategory_high(client):
    response = client.post("/", {"systolic": 150, "diastolic": 90})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is BPCategory.HIGH
    assert 'value="150"' in html
    assert 'value="90"' in html
    assert 'High Blood Pressure' in html


def test_index_post_index_out_of_range(client):
    response = client.post("/", {"systolic": 160, "diastolic": 30})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is None
    assert 'Invalid Diastolic Value' in html


def test_index_post_empty_post(client):
    response = client.post("/")
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is None
    assert 'Invalid Systolic Value' in html
    assert 'Invalid Diastolic Value' in html


def test_index_post_systolic_less_than_diastolic(client):
    response = client.post("/", {"systolic": 80, "diastolic": 90})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is None
    assert 'Systolic must be greater than Diastolic' in html


def test_index_post_show_valid_bpcategory_pre_high(client):
    response = client.post("/", {"systolic": 130, "diastolic": 80})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is BPCategory.PRE_HIGH
    assert 'value="130"' in html
    assert 'value="80"' in html
    assert 'Pre-High Blood Pressure' in html


def test_index_post_show_valid_bpcategory_ideal(client):
    response = client.post("/", {"systolic": 110, "diastolic": 70})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is BPCategory.IDEAL
    assert 'value="110"' in html
    assert 'value="70"' in html
    assert 'Ideal Blood Pressure' in html


def test_index_post_show_valid_bpcategory_low(client):
    response = client.post("/", {"systolic": 90, "diastolic": 50})
    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["category"] is BPCategory.LOW
    assert 'value="90"' in html
    assert 'value="50"' in html
    assert 'Low Blood Pressure' in html


def test_privacy_page(client):
    response = client.post("/privacy/")
    html = response.content.decode()
    assert response.status_code == 200
    assert 'Privacy Policy' in html


def test_email_button_appears_only_after_a_result(client):
    before = client.get("/").content.decode()
    after = client.post("/", {"systolic": 150, "diastolic": 95})

    assert 'name="email"' not in before
    assert 'name="email"' in after.content.decode()


def test_email_button_opens_in_new_tab(client):
    response = client.post("/", {"systolic": 150, "diastolic": 95})

    assert 'formtarget="_blank"' in response.content.decode()


def test_email_button_opens_email_draft(client):
    data = {"systolic": 150, "diastolic": 95, "email": "Email"}
    response = client.post("/", data)

    assert response.status_code == 302
    assert response["Location"].startswith("mailto:")


def test_email_button_rejects_empty_fields(client):
    response = client.post("/", {"email": "Email"})

    assert response.status_code == 200
    assert "Invalid Systolic Value" in response.content.decode()
