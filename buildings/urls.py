from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('buildings/', views.buildings_list, name='buildings_list'),
    path('architects/', views.architects_list, name='architects_list'),
    path('contact/', views.contact_view, name='contact'),
    path('upload/', views.upload_building, name='upload_building'),
]