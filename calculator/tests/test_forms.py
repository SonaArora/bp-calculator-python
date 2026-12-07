from calculator.forms import BloodPressureForm

SYSTOLIC_ERROR = "Invalid Systolic Value"
DIASTOLIC_ERROR = "Invalid Diastolic Value"
CROSS_FIELD_ERROR = "Systolic must be greater than Diastolic"


def test_form_accepts_typical_values():
    form = BloodPressureForm(data={"systolic": 120, "diastolic": 70})
    assert form.is_valid()


def test_form_accepts_minimum_values():
    form = BloodPressureForm(data={"systolic": 70, "diastolic": 40})
    assert form.is_valid()


def test_form_accepts_maximum_values():
    form = BloodPressureForm(data={"systolic": 190, "diastolic": 100})
    assert form.is_valid()


def test_form_accepts_systolic_just_above_diastolic():
    form = BloodPressureForm(data={"systolic": 90, "diastolic": 89})
    assert form.is_valid()


def test_form_rejects_negative_systolic():
    form = BloodPressureForm(data={"systolic": -10, "diastolic": 100})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]


def test_form_rejects_systolic_below_minimum():
    form = BloodPressureForm(data={"systolic": 69, "diastolic": 60})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]


def test_form_rejects_systolic_above_maximum():
    form = BloodPressureForm(data={"systolic": 191, "diastolic": 60})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]


def test_form_rejects_diastolic_below_minimum():
    form = BloodPressureForm(data={"systolic": 110, "diastolic": 39})
    assert not form.is_valid()
    assert DIASTOLIC_ERROR in form.errors["diastolic"]


def test_form_rejects_diastolic_above_maximum():
    form = BloodPressureForm(data={"systolic": 130, "diastolic": 101})
    assert not form.is_valid()
    assert DIASTOLIC_ERROR in form.errors["diastolic"]


def test_form_rejects_non_numeric_diastolic():
    form = BloodPressureForm(data={"systolic": 110, "diastolic": "test"})
    assert not form.is_valid()
    assert DIASTOLIC_ERROR in form.errors["diastolic"]


def test_form_rejects_decimal_systolic():
    form = BloodPressureForm(data={"systolic": 101.5, "diastolic": 70})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]


def test_form_requires_both_fields():
    form = BloodPressureForm(data={})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]
    assert DIASTOLIC_ERROR in form.errors["diastolic"]


def test_form_rejects_diastolic_greater_than_systolic():
    form = BloodPressureForm(data={"systolic": 90, "diastolic": 100})
    assert not form.is_valid()
    assert CROSS_FIELD_ERROR in form.non_field_errors()


def test_form_rejects_equal_systolic_and_diastolic():
    form = BloodPressureForm(data={"systolic": 100, "diastolic": 100})
    assert not form.is_valid()
    assert CROSS_FIELD_ERROR in form.non_field_errors()


def test_form_skips_cross_field_check_when_range_fails():
    form = BloodPressureForm(data={"systolic": 200, "diastolic": 100})
    assert not form.is_valid()
    assert SYSTOLIC_ERROR in form.errors["systolic"]
    assert not form.non_field_errors()
