from django.urls import path

from . import views

urlpatterns = [
    path('', views.software_list, name='software_list'),
    path('anfrage/', views.request_product, name='request_product'),
    path('anfrage/erfolg/', views.request_success, name='request_success'),
]
