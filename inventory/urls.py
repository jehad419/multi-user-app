from unicodedata import category

from django.urls import path
from .import views

urlpatterns = [
    path('customer/', views.CustomerListCreateView.as_view()),
    path('customer/<int:pk>/', views.CustomerDetailView.as_view()),
    path('category/', views.CategoryListCreateView.as_view()),
    path('category/<int:pk>/', views.CategoryDetailView.as_view()),
    path('product/', views.ProductListCreateView.as_view()),
    path('product/<int:pk>/', views.ProductDetailView.as_view()),





]