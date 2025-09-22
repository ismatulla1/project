from django.shortcuts import render
from django.http import HttpResponse


def hello(request,name):
    return HttpResponse(f"salom, {name}")

def hello(request):
    data = request.GET
    name = data.get("name")
    year = data.get("year")
    if name and year:
        return HttpResponse(f"Salom {name} siz {2025-int(year)}")