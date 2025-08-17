from django.contrib.auth.models import User
from django.db import models
from GatePass1 import settings
from account.models import UserAccount


# Create your models here.


class Resident(UserAccount):
    is_resident = models.BooleanField(default=False)



class House(models.Model):
    house_number = models.PositiveIntegerField(unique=True)
    address = models.CharField(max_length=255, blank=False, null=False)
    resident = models.ForeignKey(Resident, on_delete=models.PROTECT)

class Invite(models.Model):
    code = models.CharField(max_length=10, unique=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=False, blank=False)
    status = models.BooleanField(default=True)
    house = models.ForeignKey(House, on_delete=models.PROTECT)

class Visit(models.Model):
    first_name = models.CharField(max_length=255, blank=False, null=False)
    last_name = models.CharField(max_length=255, blank=False, null=False)
    email = models.EmailField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=11, blank=False, null=False)
    invite = models.ForeignKey(Invite, on_delete=models.PROTECT)
