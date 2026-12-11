from django.http import HttpResponseRedirect
from django.shortcuts import render

from .blood_pressure import build_email_link, categorise
from .forms import BloodPressureForm


class MailtoRedirect(HttpResponseRedirect):
    # Django blocks redirects to mailto: links unless we allow them
    allowed_schemes = ["mailto"]


def index(request):
    category = None

    if request.method == "POST":
        form = BloodPressureForm(request.POST, label_suffix="")
        if form.is_valid():
            systolic = form.cleaned_data["systolic"]
            diastolic = form.cleaned_data["diastolic"]
            category = categorise(systolic, diastolic)
            if "email" in request.POST:
                link = build_email_link(systolic, diastolic, category)
                return MailtoRedirect(link)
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
