from django.urls import path
from . import views

urlpatterns = [
    path('', views.Welcome, name='Welcome'),
    
    path('about-us', views.AboutUs, name='AboutUs'),
    path('gallery', views.Gallery, name='Gallery'),

    path('blogs', views.AllBlogs, name='AllBlogs'),
    path('blog/<str:slug>', views.BlogDetails, name='BlogDetails'),
    
    path('careers-at-gatik-school', views.Careers, name='Careers'),

    path('contact-us', views.ContactUs, name='ContactUs'),
    path('contact-thank-you', views.ContactThankYou, name='ContactThankYou'),

    path('learning-at-gatik', views.LearningAtGatik, name='LearningAtGatik'),
    path('methodology-of-education', views.EducationMethodology, name='EducationMethodology'),
    path('holistic-learning-at-gatik', views.HolisticLearningAtGatik, name='HolisticLearningAtGatik'),
    path('why-gatik-school', views.WhyGatikSchool, name='WhyGatikSchool'),
    path('advisory-board', views.AdvisoryBoard, name='AdvisoryBoard'),
    path('admissions', views.Admissions, name='Admissions'),
    
    path('programs', views.Programs, name='Programs'),
    path('foundational-program', views.Foundational, name='Foundational'),
    path('preparatory-program', views.Preparatory, name='Preparatory'),
    path('middle-school-program', views.MiddleSchool, name='MiddleSchool'),
    path('secondary-school-program', views.SecondarySchool, name='SecondarySchool'),

    path('inquiry-form', views.InquiryForm, name='InquiryForm'),
    path('apply-thank-you', views.ApplyThankYou, name='ApplyThankYou'),


]