from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='map'),
    path('api/powerlines/', views.powerlines_geojson, name='powerlines'),
    path('add/', views.add_line, name='add_line'),
    path('edit/<int:pk>/', views.edit_line, name='edit_line'),  # новая вкладка
]