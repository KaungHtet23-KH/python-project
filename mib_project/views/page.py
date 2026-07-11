from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Brand,Blog,Order,OrderItem,Invoice
from django.contrib.auth.decorators import login_required,permission_required
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Profile,TeamMember,Table,Blog,Tag,Reservation,Review,Feedback
from django.db.models import Q, Sum, Count
from django.core.paginator import Paginator
from django.utils import timezone
from decimal import Decimal


def index(request):
    menus=CoffeeModel.objects.select_related('category').prefetch_related('brand').all().order_by('-submitted_at')[:6]
    blogs=Blog.objects.all().order_by('-created_at')[:3]
    categories=CategoryModel.objects.all()
    brands=Brand.objects.all().order_by('-created_at')[:8]
    feedbacks=Feedback.objects.all().order_by('-created_at')[:5]
    return render(request,'website/index.html',{'menus':menus,'categories':categories,'brands':brands,'feedbacks':feedbacks,'blogs':blogs})

def about(request):
    blogs=Blog.objects.all().order_by('-created_at')[:4]
    return render(request,'website/about.html',{'blogs':blogs})

def shop(request):
    menus=CoffeeModel.objects.select_related('category').prefetch_related('brand').all()
    categories=CategoryModel.objects.all()
    search=request.GET.get('search','')
    if search:
        menus=menus.filter(
            Q(name__icontains=search) |
            Q(category__name__icontains=search) |
            Q(brand__name__icontains=search)
        )
        if not menus.exists():
            messages.error(request,'Menu not found')
            return redirect('shop')
    else:
        if not CoffeeModel.objects.exists():
            messages.error(request,'Menu is empty...')
    order=request.GET.get('order','')
    if order == 'latest':
        menus=menus.order_by('-submitted_at')
    elif order == 'oldest':
        menus=menus.order_by('submitted_at')
    elif order == 'price_desc':
        menus=menus.order_by('-price')
    elif order == 'price_asc':
        menus=menus.order_by('price')
    elif order == 'name_asc':
        menus=menus.order_by('name')
    elif order == 'name_desc':
        menus=menus.order_by('-name')
    
    paginator=Paginator(menus,6)
    page_number=request.GET.get('page')
    menus=paginator.get_page(page_number)
    context={
        'categories':categories,
        'menus':menus,
        'menus':menus,
        'order':order
    }

    return render(request,'website/shop.html',context)

@login_required
def shop_detail(request,id):
    menu=get_object_or_404(CoffeeModel,id=id)
    related_menu=CoffeeModel.objects.filter(category=menu.category).exclude(id=id)[:6]
    total_review=menu.reviews.count()

    if request.method=='POST':
        if not request.user.is_authenticated:
            messages.error(request,'Please login to post a review...')
            return redirect('login')
        username=request.POST.get('username')
        email=request.POST.get('email')
        rating=request.POST.get('rating')
        description=request.POST.get('description')

        Review.objects.create(
            menu=menu,
            user=request.user if request.user.is_authenticated else None,
            username=username,
            rating=rating,
            email=email,
            description=description,
        )
        messages.success(request,'Thank you for your review....')
        return redirect('shop_detail',id=id)
    images=[
        menu.image,
        menu.image1,
        menu.image2,
    ]
    context={
        'menu':menu,
        'total_review':total_review,
        'related_menu':related_menu,
        'images':images,
    }
    return render(request,'website/shop_detail.html',context)

#===================Blog======================================
def blog(request):
    blogs=Blog.objects.all().order_by('-created_at')
    tags=Tag.objects.all().order_by('-created_at')[:6]
    brands=Brand.objects.all()
    total_brands=Brand.objects.count()
    categories=CategoryModel.objects.all().order_by('-submitted_at')[:6]
    total_category=CategoryModel.objects.count()
    
    search=request.GET.get('search','')
    if search:
        blogs=blogs.filter(
            Q(title__icontains=search) |
            Q(tag__name__icontains=search)
        )
        if not blogs.exists():
            messages.error(request,'Blogs not found,try again...')
            return redirect('blog')
    else:
        if not blogs.exists():
            messages.error(request,'Blog is empty')

    paginator=Paginator(blogs,3)
    page_number=request.GET.get('page')
    blogs=paginator.get_page(page_number)

    return render(request,'website/blog.html',{'blogs':blogs,'tags':tags,'categories':categories,'toatal_category':total_category,'brands':brands,'total_brands':total_brands,})

@login_required
def blog_detail(request,id):
    blog=get_object_or_404(Blog,id=id)
    tags=Tag.objects.all()
    brands=Brand.objects.all()
    total_brands=Brand.objects.count()
    categories=CategoryModel.objects.all()
    total_categories=CategoryModel.objects.count()
    related_post=Blog.objects.filter(tag=blog.tag).exclude(id=id)[:5]
    prev_blog=Blog.objects.filter(created_at__lt=blog.created_at).order_by('-created_at').first()
    next_blog=Blog.objects.filter(created_at__gt=blog.created_at).order_by('created_at').first()
    words=blog.content.split()
    middle=len(words)//2
    first_half=' '.join(words[:middle])
    second_half=' '.join(words[middle:])
    context={
        'blog':blog,
        'prev_blog':prev_blog,
        'next_blog':next_blog,
        'categories':categories,
        'tags':tags,
        'first_half':first_half,
        'second_half':second_half,
        'related_post':related_post,
        'brands':brands,
        'total_brands':total_brands,
        'total_categories':total_categories,
        
    }
 
    return render(request,'website/blog_detail.html',context)

#==========================Reservation=========================================
def reservation(request):
    tables=Table.objects.all()
    booked_tables=Reservation.objects.filter(status__in=['active', 'pending']).values_list('table_id', flat=True)
    if request.method=='POST':
        if not request.user.is_authenticated:
            messages.error(request,'Please login first..')
            return redirect('login')
        username=request.POST.get('username')      
        people=request.POST.get('people')
        time=request.POST.get('time')
        date=request.POST.get('date')
        table_id=request.POST.get('table')

        
        if Reservation.objects.filter(table_id=table_id, date=date, time=time).exists():
            messages.error(request, 'This table is already reserved for the selected date and time. Please choose another slot.')
            return redirect('reservation')

        Reservation.objects.create(
            username=username,
            user=request.user if request.user.is_authenticated else None,           
            date=date,
            time=time,
            people=people,
            table_id=table_id,
        )
        messages.success(request,'Your reservation is success,See you soon...')
        return redirect('reservation')
    return render(request,'website/reservation.html',{'tables':tables,'booked_tables':booked_tables})
 
@login_required
def finished(request,id):
    reservation=get_object_or_404(Reservation,id=id)
    if reservation.status == 'finished':
        messages.warning(request,'Already finished!')
        return redirect('status_table')
    else:
        reservation.mark_as_finished()
        messages.success(request,'Reservation marked as finished')
        return redirect('status_table')

@login_required
def active_status(request,id):
    reservation=get_object_or_404(Reservation,id=id)
    if reservation.status == 'active':
        messages.warning(request,'Already active!')
        return redirect('status_table')
    else:
        reservation.mark_as_active()
        messages.success(request,'Reservation marked as active')
        return redirect('status_table')

#===========================Our Team===========================================
def our_team(request):
    teams=TeamMember.objects.all()
    return render(request,'website/our_team.html',{'teams':teams})

#========================Service====================================
def service(request):
    feedbacks=Feedback.objects.all().order_by('-created_at')[:6]
    if request.method=='POST':
        if not request.user.is_authenticated:
            messages.error(request,'Please login first..')
            return redirect('login')
        username=request.POST.get('username')
        rating=request.POST.get('rating')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        description=request.POST.get('description')
        Feedback.objects.create(
            username=username,
            user=request.user if request.user.is_authenticated else None,
            rating=rating,
            description=description,
            subject=subject,
            email=email,
        )
        messages.success(request,'Thank  for your feedback')
        return redirect('service')
    context={
        'feedbacks':feedbacks,
    }
    return render(request,'website/service.html',context)


def service_detail(request):
    return render(request,'website/service_detail.html')

#cart page
@login_required
def add_to_cart(request,id):
    product=get_object_or_404(CoffeeModel,id=id)
    cart,created=CartModel.objects.get_or_create(user=request.user)
    item,created=CartItemModel.objects.get_or_create(cart=cart,product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('cart')

@login_required
def cart(request):
    cart, created = CartModel.objects.get_or_create(user=request.user)
    items = cart.item.all()  
    
    total_price = sum(item.total_price for item in items)
    
    total_cart = items.count()
    context = {
        'items': items,
        'total_cart': total_cart,
        'total_price': total_price
    }
    return render(request, 'website/cart.html', context)

def remove_cart(request,id):
    item=get_object_or_404(CartItemModel,id=id,cart__user=request.user)
    
    item.delete()
    messages.error(request,'Cart remove is done')
    return redirect('cart')

@login_required
def update_cart_quantity(request, id, action):
    item = get_object_or_404(CartItemModel, id=id, cart__user=request.user)
    if action == 'increment':
        item.quantity += 1
    elif action == 'decrement':
        if item.quantity > 1:
            item.quantity -= 1
        else:
            item.delete()
            messages.error(request, 'Item removed from cart')
            return redirect('cart')
    item.save()
    return redirect('cart')


@login_required
def checkout(request):
    cart = get_object_or_404(CartModel, user=request.user)
    items = cart.item.all()
    if not items.exists():
        messages.error(request, 'Your cart is empty')
        return redirect('cart')
    
    total_price = sum(item.total_price for item in items)
    tax = total_price * Decimal('0.03')
    grand_total = total_price + tax
    
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', request.user.username)
        customer_email = request.POST.get('customer_email', '')
        customer_address = request.POST.get('customer_address', '')
        
        order = Order.objects.create(
            user=request.user,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_address=customer_address,
            status='paid'
        )
        
        for cart_item in items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.price
            )
        
        invoice_number = f'INV-{timezone.now().year}-{order.id:05d}'
        invoice = Invoice.objects.create(
            order=order,
            invoice_number=invoice_number
        )
        
        cart.item.all().delete()
        
        messages.success(request, 'Order placed successfully!')
        return redirect('invoice_detail', invoice_id=invoice.id)
    
    return render(request, 'website/checkout.html', {
        'items': items,
        'total_price': total_price,
        'tax': tax,
        'grand_total': grand_total
    })