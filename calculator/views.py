from django.shortcuts import render

from .blood_pressure import categorise
from .forms import BloodPressureForm


def index(request):
    category = None

    if request.method == "POST":
        form = BloodPressureForm(request.POST, label_suffix="")
        if form.is_valid():
            category = categorise(
                form.cleaned_data["systolic"],
                form.cleaned_data["diastolic"],
            )
    else:
        form = BloodPressureForm(
            initial={"systolic": 100, "diastolic": 60},
            label_suffix="",
        )

    return render(
        request,
        "calculator/index.html",
        {"form": form, "category": category},
    )


def privacy(request):
    return render(request, "calculator/privacy.html")
