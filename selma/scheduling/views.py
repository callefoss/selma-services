from django.shortcuts import render
from django.http import HttpResponse
from .utils import run_calendar

# Create your views here.

def calendar(request):
    c = run_calendar()
    return HttpResponse("<p>Calendar</p>")
