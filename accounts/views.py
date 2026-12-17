from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        if password!=confirm_password:
            return render(request,'register.html',{'error':'paasword not matching'})
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'error':'username alredy exists'})
        User.objects.create_user(username=username,password=password)
        return redirect('login')
    return render(request, 'register.html')



def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        
        return render(request,'login.html',{'error':'invalid username or password'})

    return render(request, 'login.html')

@login_required(login_url='login')
def home(request):
    return render(request,'home.html')

def logout_view(request):
    logout(request)
    return redirect('login')
