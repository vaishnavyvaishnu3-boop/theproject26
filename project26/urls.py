from django.urls import path
from . import views

urlpatterns = [
    path('',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('profile/',views.profile_create,name='profile'),
    path('list/',views.profile_list,name='profile_list'),
    path('update/',views.profile_update,name='profile_update'),
    path('logout/',views.clogout,name='logout'),
    path('dashboard/',views.dashboard,name='dashboard')

 ]