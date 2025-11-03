import django, random, string, os
from django.db import models
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext as _
from uuid import uuid4

def code_generator():
    key = ''.join(random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k=36))
    if User.objects.filter(unique_code=key).exists():
        key = code_generator()
    elif Otp.objects.filter(unique_code=key).exists():
        key = code_generator()
    elif Contacts.objects.filter(unique_code=key).exists():
        key = code_generator()
    elif Registrations.objects.filter(unique_code=key).exists():
        key = code_generator()
    elif Blogs.objects.filter(unique_code=key).exists():
        key = code_generator()
    return key

def blog_image_rename(instance, filename):
    upload_to = 'blogs'
    ext = filename.split('.')[-1]
    # get filename
    filename = '{}.{}'.format(uuid4().hex, ext)
    # return the whole path to the file
    return os.path.join(upload_to, filename)

class Otp(models.Model):
    email = models.EmailField(max_length=255, null=True, blank=True)
    mobile = models.EmailField(max_length=255, null=True, blank=True)
    otp = models.CharField(max_length=255, null=True, blank=True)
    unique_code = models.CharField(max_length=255, unique=True, default = code_generator, editable=False)
    status = models.CharField(max_length=255, default='Unverified')
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)

class CustomUserManager(BaseUserManager):
    def create(self, email, password, **extra_fields):
        if not email:
            raise ValueError(_('Account must have an email address'))

        email = self.normalize_email(email)

        user = self.model(
            email = email,
            **extra_fields
        )
        user.set_password(password)
        user.save()
        return user

    def create_staffuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_manager", False)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        extra_fields.setdefault("is_active", False)
        extra_fields.setdefault("is_online", False)
        return self.create(email=email, password=password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_manager", False)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_online", True)
        return self.create(email=email, password=password, **extra_fields)

class User(AbstractBaseUser):
    username = models.CharField(max_length=255, null=True, blank=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, unique=True)
    mobile = models.CharField(max_length=255, unique=True, null=True, blank=True)
    password = models.CharField(max_length=255, unique=True)
    unique_code = models.CharField(max_length=255, unique=True, default = code_generator, editable=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_manager = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_online = models.BooleanField(default=False)
    otp_enabled = models.CharField(max_length=255, default='Disabled')
    role = models.CharField(max_length=255, default='manager')
    password_reset_code = models.CharField(max_length=255, null=True, blank=True)
    admin = models.EmailField(null=True, blank=True) # Admin
    added_by = models.EmailField(null=True, blank=True) # Added by
    updated_by = models.EmailField(null=True, blank=True) # Updated by
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)

    objects = CustomUserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.username
    
    def get_full_name(self):
        full_name = f'{self.first_name} {self.last_name}'.strip()
        return full_name
    
class Contacts(models.Model):
    name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True)
    mobile = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    unique_code = models.CharField(max_length=255, unique=True, default = code_generator, editable=False)
    status = models.CharField(max_length=255, default='Unverified')
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)
    
class Registrations(models.Model):
    name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True)
    mobile = models.CharField(max_length=255, null=True, blank=True)
    standard = models.CharField(max_length=255, null=True, blank=True)
    father = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    unique_code = models.CharField(max_length=255, unique=True, default = code_generator, editable=False)
    status = models.CharField(max_length=255, default='Unverified')
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)

class Blogs(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)
    thumbnail_image = models.FileField(max_length=255, upload_to=blog_image_rename, null=True, blank=True)
    featured_image = models.FileField(max_length=255, upload_to=blog_image_rename, null=True, blank=True)
    short_description = models.TextField(null=True, blank=True)
    body = models.TextField()
    slug = models.CharField(max_length=255, null=True, blank=True)
    meta_title = models.CharField(max_length=255, null=True, blank=True)
    meta_description = models.TextField()
    meta_keywords = models.TextField()
    unique_code = models.CharField(max_length=255, unique=True, default = code_generator, editable=False)
    status = models.CharField(max_length=255, default='Unverified')
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)

class Metas(models.Model):
    page = models.CharField(max_length=255, null=True, blank=True)
    meta_title = models.CharField(max_length=255, null=True, blank=True)
    meta_description = models.TextField()
    meta_keywords = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True, null=False, blank=False)

