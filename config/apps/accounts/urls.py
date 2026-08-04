from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import *
urlpatterns = [

    path("register/", RegisterView.as_view()),
    path("login/",LoginView.as_view()),
    path("refresh/",TokenRefreshView.as_view()),
    path("me/",MeView.as_view()),
    path("logout/",LogoutView.as_view()),
    path("change-password/",ChangePasswordView.as_view()),
    path("forgot-password/",ForgotPasswordView.as_view(),name="forgot-password",),
    path("reset-password/",ResetPasswordView.as_view(),name="reset-password",),
    path("verify-email/",VerifyEmailView.as_view()),

]