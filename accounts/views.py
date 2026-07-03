from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login,logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
# Create your views here.
def register(request):
    if(request.method=='POST'):
        uname=request.POST.get('username')
        email=request.POST.get('email')
        passw=request.POST.get('password')
        cpass=request.POST.get('confirm-password')
        if passw!=cpass:
            messages.error(request,"Password mismatch")
        elif User.objects.filter(email=email).exists():
            messages.error(request,"Email already exist")
        elif User.objects.filter(username=uname).exists():
            messages.error(request,"User Already Exist")
        else:
            try:
                User.objects.create_user(
                    username=uname,
                    email=email,
                    password=passw
                )
                messages.success(request,"Registration Successful")
                return redirect("login")
            except Exception as e:
                messages.error(request,f"Error {e}")
    return render(request,'register.html')




def user_login(request):
    if(request.method=='POST'):
       uname=request.POST.get('username')
       passw=request.POST.get('password')

       try:
            user=authenticate(username=uname,password=passw)
            if user is not None:
              login(request, user)
              messages.success(request, f"Hello {user.username}, Welcome Back!")
              return redirect('home')
            else:
               messages.error(request,"username/PAssword doesnot exist")
               return render(request,"login.html")
       except Exception as e:
           messages.error(request,f'error {e}')
    return render(request,'login.html')

@login_required
def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('user_login')
