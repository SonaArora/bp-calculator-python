from django import forms


class BloodPressureForm(forms.Form):
    systolic = forms.IntegerField(
        label="Systolic",
        min_value=70,
        max_value=190,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
        error_messages={
            "required": "Invalid Systolic Value",
            "invalid": "Invalid Systolic Value",
            "min_value": "Invalid Systolic Value",
            "max_value": "Invalid Systolic Value",
        },
    )
    diastolic = forms.IntegerField(
        label="Diastolic",
        min_value=40,
        max_value=100,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
        error_messages={
            "required": "Invalid Diastolic Value",
            "invalid": "Invalid Diastolic Value",
            "min_value": "Invalid Diastolic Value",
            "max_value": "Invalid Diastolic Value",
        },
    )

    def clean(self):
        cleaned_data = super().clean()
        systolic = cleaned_data.get("systolic")
        diastolic = cleaned_data.get("diastolic")

        if (
            systolic is not None
            and diastolic is not None
            and systolic <= diastolic
        ):
            raise forms.ValidationError(
                "Systolic must be greater than Diastolic"
            )

        return cleaned_data
