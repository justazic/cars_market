from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def client_list(request):
    return HttpResponse("Mijozlar royxati: Azizbek, Sardor, Diyor")

def client_detail(request):
    return HttpResponse("Mijoz Azizbek: Malibu 2 Premier Buyurtma bergan")
