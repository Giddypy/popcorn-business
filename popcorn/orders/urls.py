from django.urls import path
from . import views



urlpatterns = [
    path('', views.index, name='index'),
    path('home', views.home, name='home'),
    path('branch/<int:pk>/', views.branch_detail, name='branch_detail'),
    path('order/success/<int:order_id>/', views.order_success, name='order_success'),
]


