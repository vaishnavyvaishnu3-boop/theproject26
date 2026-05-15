from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm,UserForm
from django.contrib.auth.models import User


def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('login')
    return render(request,'register.html',{'form':form})

def login_view(request):
    form = AuthenticationForm(request,data=request.POST or None)

    if form.is_valid():
        user = form.get_user()
        login(request,user)
        return redirect('dashboard')

    return render(request,'login.html',{'form':form})

def profile_list(request):

    user = request.user
    form = UserForm(instance=user)

    return render(request,'profile_list.html',{'form':form})

def profile_create(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserForm()
    return render(request,'profile.html',{'form':form})

def profile_update(request):
    user =request.user

    if request.method == "POST":
        form = UserForm(request.POST,instance=user)

        if form.is_valid():
            form.save()
            return redirect('profile_list')

    else:
        form = UserForm(instance=user)
    return render(request,"profile_update.html",{'form':form})


def dashboard(request):
    return render(request,'dashboard.html')

def clogout(request):
    logout(request)
    return redirect('login')
