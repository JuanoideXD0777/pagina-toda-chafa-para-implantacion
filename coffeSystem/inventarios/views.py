from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def inicio(request):
    if request.method == "POST":
        usrin = request.POST.get("username")
        pswin = request.POST.get("password")
        usr = authenticate(request, username=usrin, password=pswin)
        if usr is not None:
            login(request, usr)
            return redirect('home')
        else:
            return render(request, 'login.html', {"error":"usuario o contraseña incorrectos"})
    return render(request, 'login.html')

def logout_rq(request):
    logout(request)
    return redirect('inicio')

@login_required
def home(request):
    return render(request, 'menu.html')
