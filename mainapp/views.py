from django.shortcuts import render,redirect
from .models import *
from .forms import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login


# Create your views here.

def index(request):
    sliders=slider.objects.all()

    kafshor_products = Product.objects.filter(category="kafshor")
    chasb_products = Product.objects.filter(category="chasb")
    steel_products = Product.objects.filter(category="steel")

    indAbout=indexAbout.objects.first()

    return render(request, "mainapp/index.html", {
        "sliders":sliders,
        "kafshor": kafshor_products,
        "chasb": chasb_products,
        "steel": steel_products,
        "indAbout":indAbout,
    })


def contact_view(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('contact')  
    else:
        form = ContactMessageForm()
    return render(request, 'mainapp/contact.html', {'form': form})



def about(request):
    about = AboutContent.objects.first()  # فقط یک رکورد برای محتوای صفحه درباره ما
    team_members = TeamMember.objects.all()  # همه اعضای تیم
    context = {
        'about': about,
        'team_members': team_members
    }
    return render(request, 'mainapp/about.html', context)



