from django.urls import path
from .views import services_list,service_price

urlpatterns = [
    path('list/', services_list),
    path('price/', service_price),
]