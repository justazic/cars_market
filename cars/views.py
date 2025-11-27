from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def car_list(request):
    return HttpResponse("Avtomobillar: Malibu, Captiva, Cobalt, Spark")

def car_detail(request):
    return HttpResponse("Tanlangan mashina: Malibu 2 premier, 2022-yil")

