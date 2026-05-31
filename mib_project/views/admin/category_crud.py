from django.shortcuts import render,redirect,get_object_or_404
from mib.models import CartItemModel,CartModel,CoffeeModel,CategoryModel,Table
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required


def category_list(request):
    categories=CategoryModel.objects.all()
    return render(request,'admin/category_list.html',{'categories':categories,})


def category_create(request):
    if request.method=='POST':
        category=CategoryModel.objects.create(
            name=request.POST.get('name'),
            image=request.FILES.get('image')
        )
        category.save()
        messages.success(request,'Category create done..')
        return redirect('category_list')
    return render(request, 'admin/category_list.html')


def category_update(request,id):
    category=get_object_or_404(CategoryModel,id=id)
    if request.method=='POST':
        category.name=request.POST.get('name')
        if request.FILES.get('image'):
            category.image=request.FILES.get('image')
        category.save()
        messages.success(request,'Category update is done...')
        return redirect('category_list')
    return render(request, 'admin/category_list.html', {'category': category})

def category_delete(request,id):
    category=get_object_or_404(CategoryModel,id=id)
    if category.image:
        category.image.delete(save=False)
    category.delete()
    messages.error(request,'Category is flyaway like she....')
    return redirect('category_list')

#Table CRUD===================================================================================================

@login_required
def table_list(request):
    tables=Table.objects.all()
    return render(request,'admin/table_list.html',{'tables':tables,})
   

@login_required
def table_create(request):
    if request.method=='POST':
        table=Table.objects.create(
            name=request.POST.get('name'),
            image=request.FILES.get('image'),
            description=request.POST.get('description')
        )
        table.save()
        messages.success(request,'Table create is done...')
        return redirect('table_list')
    return render(request, 'admin/table_list.html')

@login_required
def table_update(request,id):
    table=get_object_or_404(Table,id=id)
    if request.method=='POST':
        table.name=request.POST.get('name')
        table.description=request.POST.get('description')
        if request.FILES.get('image'):
            table.image=request.FILES.get('image')
        table.save()
        messages.success(request,'Table update is done...')
        return redirect('table_list')
    return render(request, 'admin/table_list.html', {'table': table})
    
def table_delete(request,id):
    table=get_object_or_404(Table,id=id)
    if table.image:
        table.image.delete(save=False)
    table.delete()
    messages.error(request,'Table delete is done')
    return redirect('table_list')