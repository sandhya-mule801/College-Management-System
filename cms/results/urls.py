from django.urls import path
from . import views

urlpatterns = [
    path('', views.result_list, name='result_list'),
    path('add/', views.add_result, name='add_result'),
    path('<int:id>/', views.view_result, name='view_result'),
    path('pdf/<int:id>/', views.download_result_pdf, name='download_result_pdf'),

]
