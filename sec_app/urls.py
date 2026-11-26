from django.urls import path, reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path('', views.main_view, name='main'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', views.MyRegistrationView.as_view(), name='register'),
    path('request/', views.CreateRequestView.as_view(), name='request'),
    path('services/', views.ServicesListView.as_view(), name='services'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
]