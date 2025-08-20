from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from datetime import date
from .models import *

# def index(request):
#     if not request.user.is_staff:
#         return redirect('login')
#     return render(request, "index.html")

def Login(request):
    if request.method == "POST":
        username= request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            error = "no"
        else:
            error = "yes"
    return render(request, "login.html",locals())

def navigation(request):
    return render(request, "navigation.html" , locals())

def register(request):
    error=""
    if request.method=="POST":
        first_name=request.POST["first_name"] 
        last_name=request.POST["last_name"] 
        username=request.POST["username"] 
        email=request.POST["email"] 
        phone_number=request.POST["phone_number"] 
        pic=request.FILES["pic"] 
        password=request.POST["password"] 
        try:
            user=User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                password=password,
            )
            Assistant.objects.create(
                user=user,
                userpic=pic,
                email=email,
                contact=phone_number,
                status="pending"
            )
            error="no"
        except: 
            error="yes"    
    return render(request, "register.html" , locals())

def contact(request):
    return render(request, "contact.html" , locals())

def service(request):
    return render(request, "service.html" , locals())

def adminhome(request):
    return render(request, "adminhome.html" , locals())

def forgot(request):
    return render(request, "forgot.html" , locals())

def home(request):
    return render(request, "home.html" , locals())

def vhome(request):
    return render(request, "vhome.html" , locals())

def review(request):
    return render(request, "review.html" , locals())

def inventory(request): 
    user=request.user
    assist = Assistant.objects.get(user=user)
    if request.method == "POST":
        monitor=request.POST["monitor_qty"]
        cpu=request.POST["cpu_qty"]
        motherboard=request.POST["motherboard_qty"]
        harddisk=request.POST["harddisk_qty"]
        rom=request.POST["rom_qty"]
        keyboard=request.POST["keyboard_qty"]
        mouse=request.POST["mouse_qty"]
        ram=request.POST["ram_qty"]
        coolingfan=request.POST["coolingfan_qty"]
        try:
            Inventory.objects.create(
                assistant=assist,
                monitor=monitor,
                cpu=cpu,
                motherboard=motherboard,
                harddisk=harddisk,
                rom=rom,
                keyboard=keyboard,
                mouse=mouse,
                ram=ram,
                coolingfan=coolingfan,
                status="pending"
            )
            error="no"
        except: 
            error="yes" 
    return render(request, "inventory.html" , locals())

def stock(request):
    return render(request, "stock.html" , locals())

def complaint(request):
    user=request.user
    assist = Assistant.objects.get(user=user)
    if request.method == "POST":
        lab=request.POST["lab"] 
        pcno=request.POST["pcno"] 
        msg=request.POST["msg"]  
        try:
            Complaint.objects.create(
                assistant=assist,
                lab=lab,
                pcno=pcno,
                msg=msg,
                status="pending"
            )
            error="no"
        except: 
            error="yes" 
    return render(request, "complaint.html" , locals())

def adminhome(request):
    return render(request, "adminhome.html" , locals())

def adminbase(request):
    return render(request, "adminbase.html" , locals())

def header(request):
    return render(request, "header.html" , locals())

def alogin(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username, password=password)
        try:
            if user.is_staff:
                login(request, user)
                error = "no"
            else:
                error = "yes"
        except:
            error = "yes"
    return render(request, "alogin.html" , locals())

def manageassist(request):
    return render(request, "manageassist.html" , locals())

def complainthis(request):
    user = request.user
    assist = Assistant.objects.get(user=user)
    complaint = Complaint.objects.filter(assistant=assist)
    return render(request, "complainthis.html" , locals())

def orderhistory(request):
    user = request.user
    assist = Assistant.objects.get(user=user)
    inventory = Inventory.objects.filter(assistant=assist)
    return render(request, "orderhistory.html" , locals())