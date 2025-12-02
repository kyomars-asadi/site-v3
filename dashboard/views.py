from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import user_passes_test

# فقط ادمین اجازه داشته باشد وارد شود
def is_admin(user):
    return user.is_staff or user.is_superuser

@user_passes_test(is_admin)
def admin_panel(request):
    return render(request, "dashboard/admin_panel.html")

def logout_view(request):
    logout(request)
    return redirect('index')