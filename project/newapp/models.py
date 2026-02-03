from django.contrib.auth.models import User
from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin
from django.utils import timezone
from .usermanage import Usermanger

class User(AbstractBaseUser,PermissionsMixin):
    username=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    is_staff=models.BooleanField(default=True)
    created_at=models.DateTimeField(default=timezone.now)

    objects=Usermanger()

    USERNAME_FIELD="email"
    REQUIRED_FIELDS=["username"]

    def __str__(self):
        return self.email
    

class Friendrequest(models.Model):
    sender=models.ForeignKey(User,on_delete=models.CASCADE,related_name="sent_request")
    reciver=models.ForeignKey(User,on_delete=models.CASCADE,related_name="request_received")
    status=models.CharField(max_length=20,choices=[("pending","pending"),
                                                   ("accepted","accepted"),
                                                   ("rejected","rejected")],default="pending")
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.sender}>>{self.reciver}>>{self.status}'