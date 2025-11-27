from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def services_list(request):
    return HttpResponse("Xizmatlar: Moy almashtirish, Tex korik")

def service_price(request):
    return HttpResponse("Moy almashtirish 220.000 som")

