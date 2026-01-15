from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="regpost"),
    path('login/', views.login_view, name='login-post'),
    path('home/', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),
] 
