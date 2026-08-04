from rest_framework import generics,status
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import *
from apps.common.services.email_service import EmailService


class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({"message":"Logged out successfully"},status=status.HTTP_200_OK)

class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        serializer=ChangePasswordSerializer(data=request.data,context={"request":request})
        serializer.is_valid(raise_exception=True)
        request.user.set_password(serializer.validated_data["new_password"])
        request.user.save()
        return Response({"message":"Password changed successfully"},status=status.HTTP_200_OK)

class ForgotPasswordView(APIView):

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        user = User.objects.get(email=email)

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = PasswordResetTokenGenerator().make_token(user)

        reset_link = (f"http://localhost:3000/reset-password/{uid}/{token}/")

        # Send Email
        EmailService.send_html_email(
            subject="Reset Your Password",
            template_name="emails/password_reset.html",
            context={
                "first_name": user.first_name,
                "reset_link": reset_link,
            },
            recipients=[user.email],
        )

        return Response({"message": "Password reset email has been sent successfully."},status=status.HTTP_200_OK,)

class ResetPasswordView(APIView):
    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Password reset successfully."},status=status.HTTP_200_OK,)

class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # Welcome Email
        EmailService.send_html_email(
            subject="Welcome to ATS",
            template_name="emails/welcome.html",
            context={
                "first_name": user.first_name,
            },
            recipients=[user.email],
        )

        # Generate verification link
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = PasswordResetTokenGenerator().make_token(user)
        verification_link = (f"http://localhost:3000/verify-email/{uid}/{token}/")

        # Email Verification
        EmailService.send_html_email(
            subject="Verify Your Email",
            template_name="emails/email_verification.html",
            context={
                "first_name": user.first_name,
                "verification_link": verification_link,
            },
            recipients=[user.email],
        )

        return Response({"message": ("User registered successfully. ""Please check your email to verify your account.")},status=status.HTTP_201_CREATED,)
            
class VerifyEmailView(APIView):

    def post(self, request):

        serializer = VerifyEmailSerializer(
            data=request.data
)

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response({"message": "Email verified successfully."})

class MeView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    