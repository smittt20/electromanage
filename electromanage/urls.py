"""
URL configuration for electromanage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from electromanage import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls), 
    path("", views.vhome, name="vhome"),
    path("login", views.Login, name="login"),
    # path("logout", views.logout, name="login"),
    path("navigation", views.navigation, name="navigation"), 
    path("register", views.register, name="register"),
    path("contact", views.contact, name="contact"),
    path("service", views.service, name="service"),
    path("adminhome", views.adminhome, name="adminhome"),
    path("forgot", views.forgot, name="forgot"),
    path("home", views.home, name="home"),
    path("review", views.review, name="review"),
    path("inventory", views.inventory, name="inventory"),
    path("stock", views.stock, name="stock"),
    path("complaint",views.complaint, name="complaint"),
    path("adminhome",views.adminhome, name="adminhome"),
    path("adminbase",views.adminbase, name="adminbase"),
    path("header",views.header, name="header"),
    path("alogin",views.alogin, name="alogin"),
    path("manageassist",views.manageassist, name="manageassist"),
    path("complainthis",views.complainthis, name="complainthis"),
    path("orderhistory",views.orderhistory, name="orderhistory"),
]
