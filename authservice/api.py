from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from django.shortcuts import get_object_or_404
from .models import EmailVerification , User
from django.core.mail import send_mail
from django.conf import settings
from UserProfile.models import Profile
from django.shortcuts import render , redirect


class RegisterAPI(APIView):
    authentication_classes = []  # public
    permission_classes = []      # public

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "message": "Registered successfully",
                "email": user.email,
                "role": user.role
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def email_verified_success(request):
    return render(request, "email_verified.html")

class VerifyEmailAPI(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, token):
        verification = get_object_or_404(EmailVerification, token=token)

        if verification.is_expired():
            verification.delete()
            return Response(
                {"error": "Verification link expired"},
                status=400
            )

        user = verification.user
        user.is_active = True
        user.save()

        Profile.objects.create(user=user)
        verification.delete()

       
        return redirect("email-verified")
    
class ResendVerificationAPI(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        email = request.data.get("email")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"message": "If email exists, link sent"})

        if user.is_active:
            return Response({"message": "Account already verified"})

        EmailVerification.objects.filter(user=user).delete()

        verification = EmailVerification.objects.create(user=user)

        verify_url = f"http://127.0.0.1:8000/api/auth/verify/{verification.token}/"

        send_mail(
            "Verify your email",
            f"Click to verify: {verify_url}",
            settings.DEFAULT_FROM_EMAIL,
            [user.email]
        )

        return Response({"message": "Verification email sent"})

