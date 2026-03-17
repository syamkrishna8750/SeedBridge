from datetime import datetime

from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class investor_table(models.Model):
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    photo=models.FileField()
    qualification = models.CharField(max_length=100)
    industry = models.CharField(max_length=100)
    proof = models.FileField()
    phone = models.BigIntegerField()
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.BigIntegerField()
    description=models.TextField(default='')
    status = models.CharField(max_length=100)


class user_table(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(max_length=100)
    photo = models.FileField()
    email = models.EmailField()
    proof = models.FileField()
    phone = models.BigIntegerField()
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.BigIntegerField()
    status = models.CharField(max_length=100)

class expert_table(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    photo = models.FileField()
    phone = models.BigIntegerField()
    email = models.CharField(max_length=100)


class user_skill(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    skill = models.CharField(max_length=500)
    details = models.TextField()

class user_ideas (models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    idea = models.CharField(max_length=500)
    details = models.TextField()
    date = models.DateField()

class complaint_table(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE,default=1)
    complaint = models.CharField(max_length=500)
    reply =models.CharField(max_length=500)
    date= models.DateField(default=datetime.now().today())

class feedback_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    INVESTOR = models.ForeignKey(investor_table, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=500)
    rating = models.FloatField()
    date = models.DateField()

class startup_table(models.Model):
    EXPERT = models.ForeignKey(expert_table, on_delete=models.CASCADE)
    ideas = models.CharField(max_length=500)
    details = models.TextField()
    date = models.DateField()

class doubt_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    EXPERT = models.ForeignKey(expert_table, on_delete=models.CASCADE)
    doubt = models.CharField(max_length=500)
    reply = models.CharField(max_length=500)
    date = models.DateField()


class ChatTable(models.Model):
    SENDER = models.ForeignKey(User, on_delete=models.CASCADE, related_name='SENDER')
    RECEIVER = models.ForeignKey(User, on_delete=models.CASCADE, related_name='RECEIVER')
    message = models.TextField()
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)


class scheme_table(models.Model):
    EXPERT = models.ForeignKey(expert_table, on_delete=models.CASCADE)
    title = models.CharField(max_length=500)
    details = models.TextField()
    date = models.DateField()

class notification_table(models.Model):
    EXPERT = models.ForeignKey(expert_table, on_delete=models.CASCADE)
    notification = models.TextField(max_length=500)
    details = models.TextField()
    date = models.DateField()

class requestinvestors_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    INVESTOR = models.ForeignKey(investor_table, on_delete=models.CASCADE)
    title = models.CharField(max_length=500)
    details = models.TextField()
    file = models.FileField()
    date = models.DateField()
    status = models.CharField(max_length=500)

class investorsoffer_table(models.Model):
    INVESTOR = models.ForeignKey(investor_table, on_delete=models.CASCADE)
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    title = models.CharField(max_length=500)
    details = models.TextField()
    proposal = models.FileField()
    date = models.DateField()
    status = models.CharField(max_length=500)

class investordetails_table(models.Model):
    INVESTOR = models.ForeignKey(investor_table, on_delete=models.CASCADE)
    investingcategory = models.CharField(max_length=500)
    details = models.TextField()



