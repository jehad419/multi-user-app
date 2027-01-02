from django.urls import path
from .import views

urlpatterns = [
    path('companies/',views.CompanyListCreateView.as_view()),
    path('companies/<int:pk>/',views.CompanyDetilView.as_view()),
    path('users/',views.UserListCreateView.as_view()),
    path('users/<int:pk>/',views.UserDetailView.as_view()),


    
]
