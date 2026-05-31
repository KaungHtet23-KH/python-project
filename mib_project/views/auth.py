from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.core.mail import send_mail
from django.conf import settings
import random
import string
import secrets
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from mib.models import *


def register_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request,'Username is already have..')
            return redirect('register')
        else:
            alphabet=string.ascii_uppercase+string.digits
            otp=''.join(secrets.choice(alphabet)for i in range(8))
            html_message=render_to_string('otp_email.html',{'otp':otp})
            plain_message=strip_tags(html_message)
            request.session['user_data']={
                'username':username,
                'email':email,
                'password':password,
                'otp':otp,
            }
            send_mail(
                'Your Veritification code',
                f'Your OTP code is {otp}',
                settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                html_message=html_message,
                fail_silently=False,
            )
            messages.info(request,'Your code is send to your email')
            return redirect('otp')
    return render(request,'website/login.html')

def verify_otp(request):
    if 'user_data' not in request.session:
        return redirect('register')
    if request.method=='POST':
        user_otp=request.POST.get('otp')
        user_data=request.session.get('user_data')
        if user_otp == user_data['otp']:
            user=User.objects.create_user(
                username=user_data['username'],
                password=user_data['password'],
                email=user_data['email']
            )
            Profile.objects.create(user=user)
            del request.session['user_data']
            messages.success(request,'Your registeration is done.Check login...')
            return redirect('login')
        else:
            messages.error(request,'Invalid OTP.Try again...')
    return render(request,'website/verify_otp.html')

def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'login is done...')
            if user.is_superuser or user.is_staff:
                return redirect('dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request,'Invalid username or password ')
    return render(request,'website/login.html')

def logout_view(request):
    logout(request)
    messages.success(request,'Logout is done...')
    return redirect('home')
   