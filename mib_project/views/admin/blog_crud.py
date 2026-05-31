from django.shortcuts import render,redirect,get_object_or_404
from mib.models import CartItemModel,CartModel,CoffeeModel,CategoryModel,Blog,Tag
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required


def blog_list(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    blogs=Blog.objects.all()
    tags=Tag.objects.all()
    return render(request,'admin/blog_list.html',{'blogs':blogs,'tags':tags})

def blog_create(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    tags=Tag.objects.all()
    if request.method=='POST':
        blog=Blog.objects.create(
           title=request.POST.get('title'),
           content=request.POST.get('content'),
           tag_id=request.POST.get('tag'),
           image=request.FILES.get('image'),
           video=request.FILES.get('video'),
        )
        blog.save()
        messages.success(request,'Blog upload is fine....')
        return redirect('blog_list')
    return render(request, 'admin/blog_list.html', {'tags': tags})
    
def blog_update(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    tags=Tag.objects.all()
    blog=get_object_or_404(Blog,id=id)
    if request.method=='POST':
        blog.title=request.POST.get('title')
        blog.content=request.POST.get('content')
        blog.tag_id=request.POST.get('tag')
        if request.FILES.get('image'):
            blog.image=request.FILES.get('image')
        if request.FILES.get('video'):
            blog.video=request.FILES.get('video')
        blog.save()
        messages.success(request,'Blog update is done...')
        return redirect('blog_list')
    return render(request, 'admin/blog_list.html', {'blog': blog, 'tags': tags})
    
def blog_delete(request,id):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    blog=get_object_or_404(Blog,id=id)
    if blog.image:
        blog.image.delete(save=False)
    if blog.video:
        blog.video.delete(save=False)
    blog.delete()
    messages.success(request,'Blog is gone...')
    return redirect('blog_list')
