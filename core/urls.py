from django.urls import path, include
from . import views

urlpatterns = [
    path('sign-in', views.SignIn, name='SignIn'),
    path('sign-up', views.SignUp, name='SignUp'),
    path('sign-out', views.SignOut, name='SignOut'),
    path('verify-account/<str:code>', views.VerifyAccount, name='VerifyAccount'),
    path('forgot-password', views.ForgotPassword, name='ForgotPassword'),
    path('verify-email/<str:code>', views.VerifyEmail, name='VerifyEmail'),
    path('reset-password', views.ResetPassword, name='ResetPassword'),

    path('', include('web.urls')),
    path('', include('manager.urls')),
]