from django.shortcuts import render,redirect,get_object_or_404
from mib.models import CartItemModel,CartModel,CoffeeModel,CategoryModel,Brand
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required

@login_required
def product_list(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    menus=CoffeeModel.objects.select_related('category').prefetch_related('brand').all()
    categories=CategoryModel.objects.all()
    brands=Brand.objects.all()
    return render(request,'admin/menu_list.html',{'menus':menus,'categories':categories,'brands':brands,})

@login_required
def product_create(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    category=CategoryModel.objects.all()
    brands=Brand.objects.all()
    if request.method=='POST':
       menu=CoffeeModel.objects.create(
           name=request.POST.get('name'),
           brand_id=request.POST.get('brand'),
           price=request.POST.get('price'),
           image=request.FILES.get('image'),
           image1=request.FILES.get('image1'),
           image2=request.FILES.get('image2'),
           description=request.POST.get('description'),  
           category_id=request.POST.get('category'),
           
       )
       menu.save()
       messages.success(request,'Menu create is done..')
       return redirect('product_list')
    return render(request, 'admin/menu_list.html', {'categories': category, 'brands': brands})


@login_required
def product_update(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    categories=CategoryModel.objects.all()
    brands=Brand.objects.all()
    menus=CoffeeModel.objects.select_related('category').prefetch_related('brand').all()
    menu=get_object_or_404(CoffeeModel,id=id)
    if request.method=='POST':
        menu.name=request.POST.get('name')
        menu.price=request.POST.get('price')
        menu.description=request.POST.get('description')
        menu.category_id=request.POST.get('category')
        menu.brand_id=request.POST.get('brand')
        if request.FILES.get('image'):
            menu.image=request.FILES.get('image')
        if request.FILES.get('image1'):
            menu.image1=request.FILES.get('image1')
        if request.FILES.get('image2'):
            menu.image2=request.FILES.get('image2')
        menu.save()
        messages.success(request,'Your update is done..')
        return redirect('product_list')
    return render(request, 'admin/menu_list.html', {'categories': categories, 'brands': brands, 'menu': menu, 'menus': menus})
 
    
@login_required
def product_delete(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    menu=get_object_or_404(CoffeeModel,id=id)
    images=[
        menu.image,
        menu.image1,
        menu.image2,
    ]
    for img in images:
        if img:
            img.delete(save=False)
    menu.delete()
    messages.error(request,'Product delete is real done...')
    return redirect('product_list')
