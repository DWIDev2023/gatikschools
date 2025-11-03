import django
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
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.http import HttpResponseBadRequest
from django.contrib.auth import authenticate, login, logout
from django.apps import apps
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK
)
from django.contrib import messages 
from .models import *
from .serializer import *
from django.db.models import Q
from django.conf import settings

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def SignUp(request):
    if request.method == 'GET':
        return render(request, 'auth/sign-up.html')
    elif request.method == 'POST':
        # Collect data from the request
        email = request.data.get("email")
        password = request.data.get("password")
        first_name = request.data.get("first_name")
        last_name = request.data.get("last_name")
        mobile = request.data.get("mobile")

        # Validation for missing fields
        if not all([email, password, first_name, last_name, mobile]):
            messages.error(request, "Please provide all the details.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
        # Check if the email already exists
        if User.objects.filter(email=email).exists():
            messages.info(request, "An account with this email already exists!")
            return redirect(SignIn)
        
        # Create User account
        account = User(
            username = email,
            first_name = first_name,
            last_name = last_name,
            email = email,
            mobile = mobile,
            password = make_password(password),
            role = 'manager',
            added_by = email,
            admin = email
        )
        account.save()

        # Generate OTP for account verification
        otp_code = random.randint(1000000, 9999999)
        otp = Otp(
            email=email,
            mobile=mobile,
            otp=otp_code
        )
        otp.save()

        html_mail = render_to_string('emails/account-verification-otp.html', {
            'name': first_name,
            'otp': otp_code
        })
        plain_message = strip_tags(html_mail)

        message = EmailMultiAlternatives(
            subject = 'Account Verification OTP',
            body = plain_message,
            from_email = None,
            to = [email]
        )
        message.attach_alternative(html_mail, 'text/html')
        
        try:
            message.send()
        except Exception as e:
            # Log and show fallback message
            messages.error(request, "Account created but failed to send OTP.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

        messages.success(request, "Your account has been created successfully!")
        return redirect(VerifyAccount, otp.otp_code)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def SignIn(request):
    if request.method == 'GET':
        return render(request, 'auth/sign-in.html')
    elif request.method == 'POST':
        email = request.data.get("email")
        password = request.data.get("password")

        if email is None or password is None:
            messages.error(request, "Please enter correct credentials." )
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
        # Check if user exists
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.warning(request, "Your account is not created! Please sign up first.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
        # If user exists, check if the account is active
        if user.is_active:
            auth_user = authenticate(email=email, password=password)

            if not auth_user:
                messages.warning(request, "Invalid credentials. Please check your email or password.")
                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

            login(request, auth_user)
            user.is_online = True
            user.save()

            # Generate and send authentication token
            token, created = Token.objects.get_or_create(user=user)
            if created:
                token.save()

            return redirect('ManagerDashboard')
        else:
            otp_code = random.randint(1000000, 9999999)
            otp = Otp(
                email=email,
                otp=otp_code
            )
            otp.save()

            html_mail = render_to_string('emails/account-verification-otp.html', {
                'name': user.first_name,
                'otp': otp_code
            })
            plain_message = strip_tags(html_mail)

            message = EmailMultiAlternatives(
                subject = 'Account Verification OTP',
                body = plain_message,
                from_email = None,
                to = [request.POST['email']]
            )
            message.attach_alternative(html_mail, 'text/html')
            send_mail(message)

            messages.success(request, "Your account is inactive. Please verify your account.")
            return redirect(VerifyAccount, otp.code)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def VerifyAccount(request, code):
    if request.method == 'GET':
        otp = Otp.objects.filter(code=code).first()

        if otp:
            # Pass OTP object in the context to be used in the template
            return render(request, 'auth/verify-account.html', {'otp': otp})
        else:
            messages.error(request, "Invalid verification code!")
            return redirect(SignIn)
    elif request.method == 'POST':
        fetch = Otp.objects.filter(code=request.POST['code']).first()

        if not fetch:
            messages.error(request, "Invalid OTP code.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

        otp = ''.join([request.POST.get(f'o{i}') for i in range(1, 8)])

        if fetch.otp == otp:
            # Mark OTP as verified
            fetch.status = 'Verified'
            fetch.save()

            account = User.objects.filter(email=fetch.email).first()
            if account:
                account.is_active = True
                account.save()

                messages.success(request, "Your account has been verified successfully!")
                return redirect(SignIn)
            else:
                messages.error(request, "Account associated with this OTP not found.")
                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        else:
            messages.warning(request, "Incorrect OTP entered. Please try again." )
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def ForgotPassword(request):
    if request.method == 'GET':
        return render(request, 'auth/forgot-password.html')
    elif request.method == 'POST':
        # Check if the email exists in the User model
        email = request.data.get('email')
        if not email:
            messages.error(request, "Please provide a valid email.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
        if User.objects.filter(email=email).exists():
            account = User.objects.filter(email=email).first()

            # Generate a random OTP
            otp_code = random.randint(1000000, 9999999)
            # Create the OTP record
            otp = Otp(
                email = account.email,
                mobile = account.mobile,
                otp = str(otp_code), # OTP should be stored as string
            )
            otp.save()
            oid = otp.id

            if oid:
                html_mail = render_to_string('emails/email-verification-otp.html', {
                    'name': account.first_name,
                    'otp': otp
                })
                plain_message = strip_tags(html_mail)

                message = EmailMultiAlternatives(
                    subject = 'Account Verification OTP',
                    body = plain_message,
                    from_email = None,
                    to = [request.POST['email']]
                )
                message.attach_alternative(html_mail, 'text/html')
                send_mail(message)

                messages.success(request, "OTP for account password reset has been sent successfully!")
                return redirect(VerifyEmail, otp.code)
        else:
            messages.error(request, "This email  is not registered!!")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def VerifyEmail(request, code):
    if request.method == 'GET':
        otp = Otp.objects.filter(code=code).first()

        if otp:
            # Pass OTP object in the context to be used in the template
            return render(request, 'auth/verify-email.html', {'otp': otp})
        else:
            messages.error(request, "Invalid verification code!")
    elif request.method == 'POST':
        fetch = Otp.objects.filter(code=request.POST['code']).first()

        if not fetch:
            messages.error(request, "Invalid OTP code.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

        # Concatenate the OTP digits (if using the individual fields o1, o2, etc.)
        otp = ''.join([request.POST.get(f'o{i}') for i in range(1, 8)])

        if fetch.otp == otp:
            # Mark the OTP as verified
            fetch.status = 'Verified'
            fetch.save()

            # Generate a random password reset code
            reset_code = ''.join(random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k=36))

            # Retrieve the user account linked to the OTP
            account = User.objects.filter(email=fetch.email).first()
            if account:
                # Activate the account and assign a password reset code
                account.is_active = True
                account.password_reset_code = reset_code
                account.save()

            messages.success(request, "Your account has been verified successfully!")
            return redirect(ResetPassword, code=reset_code)
        else:
            messages.error(request, "Incorrect OTP entered. Please try again." )
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def ResetPassword(request, code):
    if request.method == 'GET':
        account = User.objects.filter(unique_code=code).first()

        if not account:
            messages.error(request, "Invalid or expired password reset link.")
            return redirect('ForgotPassword')  # Redirect to the forgot password page

        return render(request, 'auth/reset-password.html', account)
    elif request.method == 'POST':
        # Retrieve the account again using the password_reset_code
        account = User.objects.filter(password_reset_code=code).first()

        if not account:
            messages.error(request, "Invalid or expired password reset link.")
            return redirect('ForgotPassword')  # Redirect to the forgot password page
        
        if request.POST['password'] == request.POST['cpassword']:
            account.password = make_password(request.POST['password'])
            account.is_online = False
            account.password_reset_code = ''  # Clear the password reset code after successful reset
            account.save()

            request.user.auth_token.delete()
            request.session.flush()
            logout(request)
            messages.error(request, "Your account password changed successfully!" )
            return redirect(SignIn)
        else:
            messages.error(request, "Password and confirm password did not match!" )
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def SignOut(request):
    acc = User.objects.filter(unique_code = request.user.unique_code)
    acc.is_online = False
    acc.update()

    request.session.flush()
    logout(request)
    return redirect(SignIn)