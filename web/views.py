from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMessage
from email.utils import formataddr
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK
)
from django.contrib import messages
from django.db.models import Q
from django.conf import settings
from core.models import *

@api_view(['GET'])
@permission_classes([AllowAny])
def Welcome(request):
    blogs = Blogs.objects.all().order_by('-created_at')[:3]

    context = {
        'blogs': blogs,
        'title': 'Gatik School - The Best CBSE School in Kompally',
        'description': 'Gatik School, a leading CBSE day school in Kompally, Hyderabad, Telangana, offers holistic education, activity-based learning & more to nurture global citizens.',
        'keywords': 'cbse schools in hyderabad, best cbse school in telangana, progressive cbse school hyderabad, co-educational day school kompally, holistic education cbse school, activity-based learning cbse hyderabad, integrated programs cbse school, alternative education cbse hyderabad, global citizen development cbse school, leading cbse school in kompally.'
    }
    return render(request, 'index.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def AboutUs(request):
    context = {
        'title': 'Gatik School - The Best CBSE School in Kompally',
        'description': 'Gatik School, a leading CBSE day school in Kompally, Hyderabad, Telangana, offers holistic education, activity-based learning & more to nurture global citizens.',
        'keywords': 'cbse schools in hyderabad, best cbse school in telangana, progressive cbse school hyderabad, co-educational day school kompally, holistic education cbse school, activity-based learning cbse hyderabad, integrated programs cbse school, alternative education cbse hyderabad, global citizen development cbse school, leading cbse school in kompally.'
    }
    return render(request, 'web/about-us.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Gallery(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/gallery.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def AllBlogs(request):
    blogs = Blogs.objects.all()

    context = {
        'blogs': blogs,
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/blogs/all.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def BlogDetails(request, slug):
    blog = Blogs.objects.filter(slug=slug).first()
    lblogs = Blogs.objects.all().order_by('-created_at')[:6]

    context = {
        'blog': blog,
        'lblogs': lblogs,
        'title': blog.meta_title,
        'description': blog.meta_description,
        'keywords': blog.meta_keywords
    }
    return render(request, 'web/blogs/details.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Careers(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/careers.html', context)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def ContactUs(request):
    if request.method == 'GET':
        context = {
            'title': '',
            'description': '',
            'keywords': ''
        }
        return render(request, 'web/contact.html', context)
    elif request.method == 'POST':
        try:
            contact = Contacts(
                name = request.POST['name'],
                email = request.POST['email'],
                mobile = request.POST['mobile'],
                location = request.POST['location'],
                message = request.POST['message'],
            )
            contact.save()

            subject = f'New Contact Us Submission from {request.POST['mobile']}'
            from_email = settings.DEFAULT_FROM_EMAIL
            to_email = [settings.CONTACT_US_EMAIL]  # Define this in settings

            html_content = render_to_string('emails/contact-email.html', {
                'name': request.POST['name'],
                'email': request.POST['email'],
                'mobile': request.POST['mobile'],
                'location': request.POST['location'],
                'message': request.POST['message'],
            })

            email_message = EmailMultiAlternatives(subject, '', from_email, to_email)
            email_message.attach_alternative(html_content, "text/html")
            email_message.send()

            return redirect(ContactThankYou)
        except Exception as e:
            messages.error(request, "Something went wrong!")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
@api_view(['GET'])
@permission_classes([AllowAny])
def ContactThankYou(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/contact-thank.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def LearningAtGatik(request):
    context = {
        'title': 'Holistic & Skill-Based CBSE Learning | Gatik School Hyderabad',
        'description': 'Discover holistic, competency-based learning at Gatik School, Hyderabad, blended with CBSE curriculum, STEM labs, electives, and whole-child development.',
        'keywords': 'competency-based learning cbse school, skill-based learning cbse hyderabad, blended learning programs cbse school, holistic education cbse telangana, activity-based learning cbse curriculum, student-centred learning cbse school, centres of excellence cbse schools, stem and innovation labs in hyderabad schools, whole-child development cbse school, leadership and life skills cbse school.'
    }
    return render(request, 'web/learning-at-gatik.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def EducationMethodology(request):
    context = {
        'title': 'Holistic & Skill-Based CBSE Learning | Gatik School Hyderabad',
        'description': 'Discover holistic, competency-based learning at Gatik School, Hyderabad, blended with CBSE curriculum, STEM labs, electives, and whole-child development.',
        'keywords': 'competency-based learning cbse school, skill-based learning cbse hyderabad, blended learning programs cbse school, holistic education cbse telangana, activity-based learning cbse curriculum, student-centred learning cbse school, centres of excellence cbse schools, stem and innovation labs in hyderabad schools, whole-child development cbse school, leadership and life skills cbse school.'
    }
    return render(request, 'web/learning-at-gatik.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def HolisticLearningAtGatik(request):
    context = {
        'title': 'Holistic Learning at Gatik School Hyderabad | CBSE Curriculum',
        'description': 'Experience holistic learning at Gatik School, Hyderabad, where the CBSE curriculum blends with activity-based learning, integrated programs, and centres of excellence.',
        'keywords': 'holistic learning cbse school hyderabad, whole-child development cbse school, activity-based learning cbse hyderabad, integrated programs cbse school telangana, centres of excellence cbse schools hyderabad, student development through sports and arts, performing arts education cbse hyderabad, innovation and creativity cbse school, values-based education cbse telangana, leadership and life skills cbse school, experiential learning cbse schools in hyderabad'
    }
    return render(request, 'web/holistic-learning.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def WhyGatikSchool(request):
    context = {
        'title': 'Why Gatik School | Holistic CBSE Education in Hyderabad',
        'description': 'Discover why Gatik School, Hyderabad, is a leading CBSE school offering holistic education with activity-based learning and a future-focused curriculum.',
        'keywords': 'cbse school in kompally hyderabad, holistic cbse education hyderabad, activity-based education hyderabad, whole-child development cbse school, values-based cbse school telangana, innovative cbse curriculum hyderabad, leadership and life skills cbse school, student-centered cbse school kompally, future-focused cbse school telangana, experiential learning cbse school hyderabad'
    }
    return render(request, 'web/why-gatik.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def AdvisoryBoard(request):
    context = {
        'title': 'Gatik School - The Best CBSE School in Kompally',
        'description': 'Gatik School, a leading CBSE day school in Kompally, Hyderabad, Telangana, offers holistic education, activity-based learning & more to nurture global citizens.',
        'keywords': 'cbse schools in hyderabad, best cbse school in telangana, progressive cbse school hyderabad, co-educational day school kompally, holistic education cbse school, activity-based learning cbse hyderabad, integrated programs cbse school, alternative education cbse hyderabad, global citizen development cbse school, leading cbse school in kompally.'
    }
    return render(request, 'web/advisory-board.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Programs(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/programs.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Foundational(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/programs.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Preparatory(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/programs.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def MiddleSchool(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/programs.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def SecondarySchool(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/programs.html', context)

@api_view(['GET'])
@permission_classes([AllowAny])
def Admissions(request):
    context = {
        'title': 'Student Admissions at Gatik School Hyderabad | Apply Today',
        'description': 'Apply for admissions at Gatik School, Kompally, a leading CBSE school offering holistic education. Fill the enquiry form, schedule a visit & explore more.',
        'keywords': 'gatik school admissions hyderabad, cbse school admissions kompally, admission process cbse school hyderabad, apply to gatik school telangana, student admissions gatik school, cbse curriculum admissions hyderabad, holistic learning cbse school admissions, student enrollment gatik school hyderabad, best cbse school admissions kompally, cbse school admission procedure hyderabad'
    }
    return render(request, 'web/admissions.html', context)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def InquiryForm(request):
    if request.method == 'GET':
        context = {
            'title': '',
            'description': '',
            'keywords': ''
        }
        return render(request, 'web/inquiry-form.html', context)
    elif request.method == 'POST':
        try:
            apply = Registrations(
                name = request.POST['name'],
                email = request.POST['email'],
                mobile = request.POST['mobile'],
                standard = request.POST['standard'],
                father = request.POST['father'],
                location = request.POST['location'],
                message = request.POST['message'],
            )
            apply.save()

            subject = f'New Registration from {request.POST['mobile']}'
            from_email = settings.DEFAULT_FROM_EMAIL
            to_email = [settings.CONTACT_US_EMAIL]  # Define this in settings

            html_content = render_to_string('emails/contact-email.html', {
                'name': request.POST['name'],
                'class': request.POST['standard'],
                'father': request.POST['father'],
                'email': request.POST['email'],
                'mobile': request.POST['mobile'],
                'location': request.POST['location'],
                'message': request.POST['message'],
            })

            email_message = EmailMultiAlternatives(subject, '', from_email, to_email)
            email_message.attach_alternative(html_content, "text/html")
            email_message.send()

            return redirect(ApplyThankYou)
        except Exception as e:
            messages.error(request, "Something went wrong!")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
@api_view(['GET'])
@permission_classes([AllowAny])
def ApplyThankYou(request):
    context = {
        'title': '',
        'description': '',
        'keywords': ''
    }
    return render(request, 'web/apply-thank.html', context)

