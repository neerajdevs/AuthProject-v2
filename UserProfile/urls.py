from django.urls import path, include
from .views import *

urlpatterns = [
    path('dashboard/', dashboard, name='Dashboard'),
    path('profile/', profile, name='Profile'),
    path('profile-edit/<id>/', profile_edit, name='ProfileEdit'),
]

