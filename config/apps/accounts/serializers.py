from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth import get_user_model
from .models import User

User=get_user_model()

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token["email"] = user.email
        token["role"] = user.role
        token["username"] = user.username

        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        if not self.user.is_verified:
            raise serializers.ValidationError({"detail": "Please verify your email before logging in."})
        data["user"] = {
            "id": self.user.id,
            "username": self.user.username,
            "email": self.user.email,
            "role": self.user.role,
        }

        return data
    
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("email","password","username","role",)

    def create(self, validated_data):
        password=validated_data.pop("password")
        user= User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id","username","email","role","phone","profile_picture","is_verified","created_at")

class LogoutSerializer(serializers.Serializer):
    refresh=serializers.CharField()

    def save(self):
        refresh_token=self.validated_data["refresh"]
        token = RefreshToken(refresh_token)
        token.blacklist()

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

    def validate_new_password(self,value):
        validate_password(value) 
        return value

    def validate(self,attrs):
        user = self.context["request"].user  
        if not user.check_password(attrs["old_password"]):
            raise serializers.ValidationError({"old_password":"Old password is incorrect."})
        return attrs

class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError("No user found with this email.")
        return value

class ResetPasswordSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        if attrs["new_password"] != attrs["confirm_password"]:
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )

        try:
            uid = force_str(urlsafe_base64_decode(attrs["uid"]))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            raise serializers.ValidationError(
                {"uid": "Invalid reset link."}
            )

        if not PasswordResetTokenGenerator().check_token(
            user,
            attrs["token"],
        ):
            raise serializers.ValidationError(
                {"token": "Invalid or expired token."}
            )

        attrs["user"] = user
        return attrs

    def save(self):
        user = self.validated_data["user"]
        user.set_password(self.validated_data["new_password"])
        user.save()
        return user

class VerifyEmailSerializer(serializers.Serializer):

    uid = serializers.CharField()

    token = serializers.CharField()

    def save(self):

        uid = force_str(
            urlsafe_base64_decode(
                self.validated_data["uid"]
            )
        )

        user = User.objects.get(pk=uid)

        if not PasswordResetTokenGenerator().check_token(
            user,
            self.validated_data["token"],
        ):
            raise serializers.ValidationError(
                "Invalid verification link."
            )

        user.is_verified = True

        user.save()

        return user