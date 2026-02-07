from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import *

# Create your views here.
def dashboard(request):
    user = request.user
    profile = Profile.objects.get(user = user) 
    return render(request , 'dashboard.html', {'profile' : profile})

def profile(request):
    userId = request.user
    profile = Profile.objects.get(user = userId)
    return render(request , 'profile.html' , {'user' : profile})

def profile_edit(request , id):
    user =  request.user.id
    profile = Profile.objects.get(user = id)

    if request.method == 'POST':
        profile.profile_image = request.FILES.get('profile_image')
        profile.username = request.POST.get("username") or profile.username
        profile.first_name = request.POST.get("first_name", "")
        profile.last_name = request.POST.get("last_name", "")
        profile.bio = request.POST.get("bio", "")

            
        if profile.username and profile.first_name:
            profile.is_completed = True

        profile.save()
        return redirect("Profile")

    return render(request , 'profile_edit.html', {'profile' : profile})

