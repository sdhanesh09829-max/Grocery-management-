from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Ensure this line exists
    path('dashboard/', views.dash_view, name='dash_view'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),   # Logout URL pattern
]
