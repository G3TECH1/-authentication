from django.shortcuts import render, redirect
from .models import Auth_user
from .form import user_registrationform, Login_form
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.


def index(request):
    if request.method == "POST":
        form = user_registrationform(request.POST)

        if form.is_valid():
            form.save()
            return redirect(login_view)
    else:
        form = user_registrationform()
    return render(request, "index.html", {'Reg_form':form})

def login_view(request):
    if request.method == 'POST':
        form = Login_form(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect(home)
            else:
                messages.error(request, "Username or Password is not valid")
    else:
        user = None
        form = Login_form()
    return render(request, "login.html", {"login_form": form, "user":user})


def logout_view(request):
    logout(request)
    return redirect(login_view)


@login_required(login_url='login-post')
def home(request):
    return render(request, "home.html")

