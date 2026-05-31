from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from mib.models import (
    CartItemModel, CartModel, CategoryModel, CoffeeModel, Brand, Blog, 
    Profile, TeamMember, Table, Tag, Reservation, Review, Feedback
)
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q, Sum, Count
from django.core.paginator import Paginator

@login_required
def member_list(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    team_members=TeamMember.objects.all()
    return render(request,'admin/member_list.html',{'team_members':team_members})

@login_required
def member_create(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    if request.method=='POST':
        team_member=TeamMember.objects.create(
            member=request.POST.get('member'),
            member_position=request.POST.get('position'),
            facebook=request.POST.get('facebook'),
            image=request.FILES.get('image'),
            tiktok=request.POST.get('tiktok'),
            instagram=request.POST.get('instagram')
        )
        team_member.save()
        messages.success(request,'Member create is done...')
        return redirect('member_list')
    team_members=TeamMember.objects.all()
    return render(request,'admin/member_list.html',{'team_members':team_members})

@login_required
def member_update(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    team_member=get_object_or_404(TeamMember,id=id)
    if request.method=='POST':
        team_member.member=request.POST.get('member')
        team_member.member_position=request.POST.get('position')
        team_member.facebook=request.POST.get('facebook')
        team_member.tiktok=request.POST.get('tiktok')
        team_member.instagram=request.POST.get('instagram')
        if request.FILES.get('image'):
            team_member.image=request.FILES.get('image')
        team_member.save()
        messages.success(request,'Member update is done...')
        return redirect('member_list')
    team_members=TeamMember.objects.all()
    return render(request,'admin/member_list.html',{'team_member':team_member,'team_members':team_members})

@login_required
def member_delete(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    team_member=get_object_or_404(TeamMember,id=id)
    if team_member.image:
        team_member.image.delete(save=False)
    team_member.delete()
    messages.success(request,'Member delete is done...')
    return redirect('member_list')

