from django.urls import path
from .views import car_list, car_detail

urlpatterns = [
    path('list/', car_list),
    path('detail/', car_detail),
]