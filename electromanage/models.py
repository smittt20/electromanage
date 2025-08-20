from django.db import models
from django.contrib.auth.models import User


class Assistant(models.Model):
    user =models.ForeignKey(User,on_delete=models.CASCADE)
    email =models.CharField(max_length=30,null=True)
    contact=models.CharField(max_length=10,null=True)
    userpic =models.FileField(null=True)
    regdate=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.user.username

class Inventory(models.Model):
    assistant =models.ForeignKey(Assistant,on_delete=models.CASCADE)
    monitor = models.CharField(null=True,max_length=10)
    cpu = models.CharField(null=True,max_length=10)
    motherboard = models.CharField(null=True,max_length=10)
    keyboard = models.CharField(null=True,max_length=10)
    harddisk = models.CharField(null=True,max_length=10)
    ram = models.CharField(null=True,max_length=10)
    rom = models.CharField(null=True,max_length=10)
    mouse = models.CharField(null=True,max_length=10)
    coolingfan = models.CharField(null=True,max_length=10)
    order = models.CharField(null=True,max_length=10)
    status =models.CharField(max_length=10)
    date = models.DateTimeField(auto_now_add=True)    
    def __str__(self):
        return "order"
    
class Complaint(models.Model):
    assistant =models.ForeignKey(Assistant,on_delete=models.CASCADE)
    lab =models.CharField(max_length=30,null=True)
    pcno =models.CharField(max_length=30,null=True)
    msg =models.CharField(max_length=300,null=True)
    status =models.CharField(max_length=10)
    date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.lab