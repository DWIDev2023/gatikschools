import os, uuid
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMessage
from email.utils import formataddr
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.http import HttpResponseBadRequest
from django.urls import reverse, NoReverseMatch
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.utils.text import slugify
from django.contrib.auth import authenticate, login, logout
from django.db.models import Prefetch
from django.apps import apps
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK
)
from django.contrib import messages
from django.db.models import Q
from django.conf import settings
from core.models import User, Blogs
from core.serializer import UserSerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerDashboard(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerProfile(request):


    return render(request, 'admin/profile.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerUpdateProfile(request):
    pass

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerSecurity(request):


    return render(request, 'admin/security.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerUpdatePassword(request):
    pass

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerEnableOtp(request):
    pass

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerDisableOtp(request):
    pass

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerBlogs(request):
    blog_list = Blogs.objects.all()

    page_number = request.GET.get('page', 1)
    paginator = Paginator(blog_list, 10)  # 10 apps per page

    try:
        blogs = paginator.page(page_number)
    except PageNotAnInteger:
        blogs = paginator.page(1)
    except EmptyPage:
        blogs = paginator.page(paginator.num_pages)

    context = {
        'blogs': blogs
    }
    return render(request, 'admin/blogs.html', context)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def ManagerWriteBlog(request):
    if request.method == 'GET':
        return render(request, 'admin/blog-create.html')
    elif request.method == 'POST':
        title = request.POST.get('title')
        blogbody = request.POST.get('blogbody')
        metatitle = request.POST.get('metatitle')
        metakeys = request.POST.get('metakeys')
        metadesc = request.POST.get('metadesc')
        status = request.POST.get('status')

        required_fields = {
            'title': title, 'blogbody': blogbody, 'metatitle': metatitle, 'metakeys': metakeys, 'metadesc': metadesc, 'status': status
        }

        missing = [field for field, value in required_fields.items() if not value]
        if missing:
            messages.error(request, f"Missing required fields: {', '.join(missing)}")
            return redirect(request.META.get('HTTP_REFERER'))

        try:
            blog = Blogs.objects.create(
                title=title,
                featured_image=request.FILES.get('fimage'),
                thumbnail_image=request.FILES.get('timage'),
                body=blogbody,
                meta_title=metatitle,
                meta_description=metadesc,
                meta_keywords=metakeys,
                slug=slugify(title),
                status=status,
            )
            messages.success(request, "New blog published successfully.")
        except Exception as e:
            messages.error(request, f"Something went wrong: {e}")
            return redirect(request.META.get('HTTP_REFERER'))

        return redirect(request.META.get('HTTP_REFERER'))

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerViewBlog(request, slug):
    blog = Blogs.objects.filter(slug=slug).first()

    context = {
        'blog': blog
    }
    return render(request, 'admin/blog-view.html', context)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def ManagerUpdateBlog(request):
    if request.method == 'POST':
        blog = Blogs.objects.filter(unique_code=request.POST['blog']).first()

        has_changes = False

        if request.FILES.get('fimage', False):
            blog.featured_image.delete(save=False)
            blog.featured_image = request.FILES.get('fimage', False)
            has_changes = True
            
        if request.FILES.get('timage', False):
            blog.thumbnail_image.delete(save=False)
            blog.thumbnail_image = request.FILES.get('timage', False)
            has_changes = True

        if request.POST['title'] != '' and request.POST['title'] != blog.title:
            blog.title = request.POST['title']
            blog.slug = slugify(request.POST['title'])
            has_changes = True
        if request.POST['blogbody'] != '' and request.POST['blogbody'] != blog.body:
            blog.body = request.POST['blogbody']
            has_changes = True
        if request.POST['metatitle'] != '' and request.POST['metatitle'] != blog.meta_title:
            blog.meta_title = request.POST['metatitle']
            has_changes = True
        if request.POST['metadesc'] != '' and request.POST['metadesc'] != blog.meta_description:
            blog.meta_description = request.POST['metadesc']
            has_changes = True
        if request.POST['metakeys'] != '' and request.POST['metakeys'] != blog.meta_keywords:
            blog.meta_keywords = request.POST['metakeys']
            has_changes = True
        if request.POST['status'] != '' and request.POST['status'] != blog.status:
            blog.status = request.POST['status']
            has_changes = True

        if has_changes:
            blog.save()
            messages.success(request, "Blog details updated successfully!")
        else:
            messages.info(request, "No changes detected.")

        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerMetaTags(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerCretaeMetaTag(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerFetchMetaTag(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerUpdateMetaTag(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerDeleteMetaTag(request):


    return render(request, 'admin/dashboard.html')

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ManagerPages(request):


    return render(request, 'admin/dashboard.html')

