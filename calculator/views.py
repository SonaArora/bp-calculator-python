from django.shortcuts import render
from .forms import BloodPressureForm

# Create your views here.

def index(request):
    form = BloodPressureForm(request.POST or None, label_suffix="")
    return render(request, "calculator/index.html", {"form": form})

def privacy(request):
    return render(request, "calculator/privacy.html")