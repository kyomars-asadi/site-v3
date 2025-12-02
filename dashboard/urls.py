from django.urls import path
from .views import admin_panel, logout_view
app_name = 'dashboard'

urlpatterns = [
    path('', admin_panel, name='admin_panel'),
    path('logout/', logout_view, name='logout'),
    
]
