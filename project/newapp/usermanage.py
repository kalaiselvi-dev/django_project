from django.contrib.auth.models import BaseUserManager  #tells django how to create user and superuser if it not create ,abstract base manager is confuse 

class Usermanger(BaseUserManager):

    def create_user(self,username,email,password=None):
        if not email:
            raise ValueError("Email is required")
        user=self.model(
            email=self.normalize_email(email),
            username=username 
        )
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self,username,email,password):
        user=self.create_user(email,username,password)  # calling create_user()
        user.is_staff=True
        user.is_superuser=True
        user.save()
        return user