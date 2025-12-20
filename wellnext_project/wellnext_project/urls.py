from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.register_view, name='register'),
    path('home/', views.home_view, name='home'),
    path('login/', views.login_by_id_view, name='login'),
    
    # New Dark Mode URL
    path('toggle-dark/', views.toggle_dark_mode, name='toggle_dark'),

    path('profile/', views.profile_view, name='profile'),
    path('user/<int:user_id>/', views.view_user_profile, name='view_user'),
    path('logout/', views.logout_view, name='logout'),
]