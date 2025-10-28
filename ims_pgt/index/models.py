from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,PermissionsMixin
from django.utils import timezone
# Create your models here.


class CustomUserManager(BaseUserManager):
    def create_user(self, username=None, password=None, **extrafields):
        if not username:
            raise ValueError('User must have a username')
        if not password:
            raise ValueError('User must have a password') 
        user=self.model(username=username,**extrafields)
        user.set_password(password)
        user.save()
        return user 

    def create_superuser(self,username,password=None,**extra_fields):
        extra_fields.setdefault("is_staff",True)
        extra_fields.setdefault("is_superuser",True)
        extra_fields.setdefault('role',1)
        return self.create_user(username, password ,**extra_fields)


ROLE_CHOICE=[
    (1,'Admin'),
    (2,'Mentor'),
    (3,'Student')
]

class CustomUser(AbstractBaseUser,PermissionsMixin):
    username=models.CharField(max_length=100,unique=True)
    email=models.EmailField(blank=True,null=True)
    is_active=models.BooleanField(default=True,verbose_name='active')
    is_staff=models.BooleanField(default=False)
    role = models.IntegerField(choices=ROLE_CHOICE, null=True)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_approved = models.BooleanField(default=True)


    USERNAME_FIELD='username'
    REQUIRED_FIELDS=[]
    objects=CustomUserManager()

    def __str__(self):
        return self.username
    
       
class Course(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in months")  # Updated to months
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): 
        return self.name
    
class Subject(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects')
    
    def __str__(self):
        return self.name
    

class Batch(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE, related_name='batches')
    batch_name = models.CharField(max_length=255)
    start_date = models.DateField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    

    def __str__(self):
        return f"{self.batch_name} ({self.course.name})"