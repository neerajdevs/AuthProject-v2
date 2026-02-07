from rest_framework import serializers
from django.core.mail import send_mail
from django.conf import settings
from .models import EmailVerification
from .models import User
from .services import register_user

class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, min_length=6)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already registered")
        return value
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already registered")
        return value

  
    def create(self, validated_data):
        return register_user(
            validated_data['email'],
            validated_data['username'],
            validated_data['password']
        )


