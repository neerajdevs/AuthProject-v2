from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login , logout
from .models import User
from .services import register_user


def SignUp(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "Email already exists"
            })

        register_user(email, password)

        return render(request, "send_email.html", {
            "success": "Registration successful. Check your email."
        })

    return render(request, "register.html")



def SignIn(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)

        if user is None:
            return render(request, "login.html", {
                "error": "Invalid credentials"
            })

        if not user.is_active :
            return render(request, "login.html", {
                "error": "Please verify your email first"
            })
        
        login(request, user)
        return redirect('Dashboard')

    return render(request, "login.html")

def SignOut(request):
    logout(request)
    return redirect('Index')