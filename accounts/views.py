from django.shortcuts import render
# Create your views here.

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

@login_required
def home(request):
    return HttpResponse("Accesso effettuato.")
# Create your views here.
