from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser): 

    class Role(models.TextChoices):
        ADMIN = "ADMIN","Admin"
        RECRUITER = "RECRUITER","Recruiter"
        CANDIDATE = "CANDIDATE","Candidate"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20,choices=Role.choices,default=Role.CANDIDATE)
    phone = models.CharField(max_length=15,blank=True)
    profile_picture = models.ImageField(upload_to="profile/",blank=True,null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email


