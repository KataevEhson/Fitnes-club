from django.urls import path
from .views import *

urlpatterns = [
    path('', signin),
    path('home/', home, name='home'),
    path('search/', search, name='search'),
    path('stats/', stats, name='stats'),
    path( 'exercises/', exercises, name='exercises'),
    path('start/<int:pk>/',  start, name='start'),
    path('finish/<int:pk>/',   finish, name='finish'),
    path('register/', register,   name='register'),
    path('confirm/', confirm, name='confirm'),
    path('login/', signin, name='login'),

    path('logout/',    signout, name='logout'),
    path( 'profile/',    profile, name='profile'),
    path('profile/history/', show_profile_history, name='exercise_history'),
    path('panel/',  panel, name='panel'),

    path('add/',   add, name='add'),
    path( 'edit/<int:pk>/', edit, name='edit'),
    path('delete/<int:pk>/', delete,   name='delete'),
]
