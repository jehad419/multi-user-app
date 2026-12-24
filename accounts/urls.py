from django.urls import path
from .import views

urlpatterns = [
    path('comapnies/',views.CompanyListCreateView.as_view()),
    path('users/',views.UserListCreateView.as_view()),

    
]
