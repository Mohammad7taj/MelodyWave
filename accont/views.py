from django.shortcuts import render , redirect
from accont.forms import LoginForm , RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.hashers import check_password , make_password
from .models import CustomUser
from ahang.models import Ahang , Author , Category



from django.contrib.auth.decorators import login_required , user_passes_test

def login_view(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, 'خوش آمدید')
                return redirect("hes")
            else:
                form.add_error(None, "نام کاربری یا رمز عبور اشتباه است")
    return render(request, "accont/login.html", {"form":form})

def is_staff_user(user):
    return user.is_staff

def register(request):
    form= RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'ثبت نام انجام شد')
            return redirect("log")
    return render(request, "accont/register.html", {"form":form})

@login_required
def logout_view(request):
    logout(request)
    return redirect("home")



@login_required
def hes(request):
    hesabs = request.user
    return render(request, 'accont/accont.html', {
        'hesab': hesabs,
    })


@login_required
@user_passes_test(is_staff_user)
def admin(request):
    return render(request, 'accont/admin.html')

    
def admin1(request):
    ahangs = Ahang.objects.all().order_by('title')
    return render(request, 'accont/admin1.html', {'ahangs': ahangs})

def admin2(request):
    aths = Author.objects.all().order_by('name')
    return render(request, 'accont/admin2.html', {'aths': aths})

def admin3(request):
    catis = Category.objects.all().order_by('name')
    return render(request, 'accont/admin3.html', {'catis': catis})

