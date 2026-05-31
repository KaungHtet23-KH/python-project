from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required
from mib.models import *

@login_required
def brand_list(request):
    brands=Brand.objects.all()
    if request.method=='POST':
        name=request.POST.get('name')
        image=request.FILES.get('image')
        Brand.objects.create(
            name=name,
            image=image,
        )
        messages.success(request,'Brand create is done...')
        return redirect('brand_list')
    return render(request,'admin/brand_list.html',{'brands':brands})

@login_required
def brand_update(request,id):
    brand=get_object_or_404(Brand,id=id)
    brands=Brand.objects.all()
    if request.method=='POST':
        brand.name=request.POST.get('name')
        if request.FILES.get('image'):
            brand.image=request.FILES.get('image')
        brand.save()
        messages.success(request,'Brand update is done.....')
        return redirect('brand_list')
    return render(request, 'admin/brand_list.html', {'brand': brand, 'brands': brands})

@login_required
def brand_delete(request,id):
    brand=get_object_or_404(Brand,id=id)
    if brand.image:
        brand.image.delete(save=False)
    brand.delete()
    messages.success(request,'Brand item is out of computer...')
    return redirect('brand_list')

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method=='POST':
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        position=request.POST.get('position')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        bio=request.POST.get('bio')
        photo=request.FILES.get('photo')
        
        request.user.first_name=first_name
        request.user.last_name=last_name
        request.user.email=email
        request.user.save()

        profile.position=position
        profile.phone=phone
        profile.address=address
        profile.bio=bio
        if photo:
            profile.photo=photo
        profile.save()
        messages.success(request,'Your profile has been updated successfully.')
        return redirect ('profile')
    
    base_template = 'admin/components/base.html' if (request.user.is_staff or request.user.is_superuser) else 'website/components/base.html'
    
    return render(request,'website/profile.html',{'profile':profile, 'base_template': base_template})


