from django.urls import path, include
from . import views

urlpatterns = [
    path('manager/dashboard', views.ManagerDashboard, name='ManagerDashboard'),
    
    path('manager/profile', views.ManagerProfile, name='ManagerProfile'),
    path('manager/update-profile', views.ManagerUpdateProfile, name='ManagerUpdateProfile'),

    path('manager/security', views.ManagerSecurity, name='ManagerSecurity'),
    path('manager/update-password', views.ManagerUpdatePassword, name='ManagerUpdatePassword'),
    path('manager/enable-otp-authentication', views.ManagerEnableOtp, name='ManagerEnableOtp'),
    path('manager/disable-otp-authentication', views.ManagerDisableOtp, name='ManagerDisableOtp'),
    
    path('manager/all-blogs', views.ManagerBlogs, name='ManagerBlogs'),
    path('manager/write-new-blog', views.ManagerWriteBlog, name='ManagerWriteBlog'),
    path('manager/view-blog-details/<str:slug>', views.ManagerViewBlog, name='ManagerViewBlog'),
    path('manager/update-blog-details', views.ManagerUpdateBlog, name='ManagerUpdateBlog'),

    path('manager/all-meta-tags', views.ManagerMetaTags, name='ManagerMetaTags'),
    path('manager/create-meta-tags', views.ManagerCretaeMetaTag, name='ManagerCretaeMetaTag'),
    path('manager/fetch-meta-tags', views.ManagerFetchMetaTag, name='ManagerFetchMetaTag'),
    path('manager/update-meta-tags', views.ManagerUpdateMetaTag, name='ManagerUpdateMetaTag'),
    path('manager/delete-meta-tags', views.ManagerDeleteMetaTag, name='ManagerDeleteMetaTag'),

    path('manager/all-pages', views.ManagerPages, name='ManagerPages'),
    

]