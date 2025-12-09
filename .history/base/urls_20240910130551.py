from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Ensure this line exists
    path('dash_view/', views.dash_view, name='dash_view'),
    path('login_view/', views.login_view, name='login_view'),
    path('logout_view/', views.logout_view, name='logout_out'),   # Logout URL pattern
    path('add_data/',views.add_data,name='add_data'),
    path('adddata/',views.adddata,name='adddata'),
    path('view_data/',views.view_data,name='view_data'),
    
]
