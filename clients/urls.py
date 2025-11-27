from django.urls import path
from .views import client_list,client_detail

urlpatterns = [
    path('list/', client_list),
    path('detail/', client_detail),
]