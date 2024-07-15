from django.shortcuts import render

# Create your views here.


def panels(request):
    return render(request, "panels.html", {})
