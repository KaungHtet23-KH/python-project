from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Brand,Blog,TeamMember
from django.contrib.auth.decorators import login_required,permission_required
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Profile,TeamMember,Table,Blog,Tag,Reservation,Review,Feedback
from django.db.models import Q, Sum, Count
from django.core.paginator import Paginator

@login_required
def dashboard(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    total_menus=CoffeeModel.objects.count()
    total_brands=Brand.objects.count()
    total_categories=CategoryModel.objects.count()
    total_blogs=Blog.objects.count()
    total_member=TeamMember.objects.count()
    total_table=Table.objects.count()
    context={
        'total_menus':total_menus,
        'total_brands':total_brands,
        'total_categories':total_categories,
        'total_blogs':total_blogs,
        'total_member':total_member,
        'total_table':total_table,
    }
    return render(request,'admin/index.html',context)

@login_required
def status_table(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    reservations = Reservation.objects.all().order_by('-submited_at')
    return render(request, 'admin/status_table.html', {'reservations': reservations})

@login_required
def invoice(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    return render(request,'admin/invoice.html')