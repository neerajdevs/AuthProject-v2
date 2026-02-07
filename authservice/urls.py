from django.urls import path
from .api import RegisterAPI , VerifyEmailAPI , email_verified_success
from .views import *

urlpatterns = [
    path('api/register/', RegisterAPI.as_view(), name='register'),
    path('signup/',SignUp, name = "SignUp"),
    path('signin/',SignIn, name = "SignIn"),
    path('verify/<uuid:token>/', VerifyEmailAPI.as_view()),
    path("email-verified/", email_verified_success, name="email-verified"),
    path('logout/' , SignOut , name='Logout')
]
