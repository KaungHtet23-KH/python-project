from django.shortcuts import render,redirect,get_object_or_404
from mib.models import CartItemModel,CartModel,CoffeeModel,CategoryModel,Blog,Tag
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required

@login_required
def tag_list(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    tags=Tag.objects.all()
    context={
        'tags':tags,
    }
    return render(request,'admin/tag_list.html',context)

@login_required
def tag_create(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    if request.method=='POST':
        name=request.POST.get('name')
        Tag.objects.create(
            name=name,
           
        )
        messages.success(request,'Tag create is done...')
        return redirect('tag_list')
    return render(request, 'admin/tag_list.html')

@login_required
def tag_update(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    tag=get_object_or_404(Tag,id=id)
    if request.method=='POST':
        tag.name=request.POST.get('name')
        tag.save()
        messages.success(request,'Tag update is done...')
        return redirect('tag_list')
    return render(request, 'admin/tag_list.html', {'tag': tag})
    
def tag_delete(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    tag=get_object_or_404(Tag,id=id)
    tag.delete()
    messages.success(request,'Tag delete is done..')
    return redirect('tag_list')