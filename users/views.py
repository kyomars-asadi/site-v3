from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login

# Create your views here.


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)

            # اگر ادمین باشد → برود پنل مدیریت
            if user.is_staff or user.is_superuser:
                return redirect("admin_panel")

            # اگر کاربر معمولی باشد → برود صفحه اصلی
            return redirect("index")

        else:
            messages.error(request, "یوزرنیم یا رمز عبور اشتباه است")
            return redirect("login")

    return render(request, "users/login.html", {"mode": "login"})



def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        pass1 = request.POST.get("pass1")
        pass2 = request.POST.get("pass2")

        # رمز‌ها یکسان نیستند
        if pass1 != pass2:
            messages.error(request, "رمز عبورها یکسان نیست")
            return redirect("register")

        # یوزرنیم تکراری
        if User.objects.filter(username=username).exists():
            messages.error(request, "این یوزرنیم قبلاً ثبت شده")
            return redirect("register")

        # ساخت کاربر
        user = User.objects.create_user(
            username=username,
            password=pass1,
            email=email,
            is_staff=False,
        )

        messages.success(request, "ثبت نام با موفقیت انجام شد")
        return redirect("login")

    return render(request, "users/login.html", {"mode": "register"})

