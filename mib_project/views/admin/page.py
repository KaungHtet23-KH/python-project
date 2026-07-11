from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Brand,Blog,TeamMember,Order,OrderItem,Invoice
from django.contrib.auth.decorators import login_required,permission_required
from mib.models import CartItemModel,CartModel,CategoryModel,CoffeeModel,Profile,TeamMember,Table,Blog,Tag,Reservation,Review,Feedback
from django.db.models import Q, Sum, Count
from django.core.paginator import Paginator
from django.utils import timezone
from decimal import Decimal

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
def order_list(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'admin/order_list.html', {'orders': orders})


@login_required
def invoice(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    invoices = Invoice.objects.all().order_by('-created_at')
    return render(request,'admin/invoice_list.html', {'invoices': invoices})


@login_required
def invoice_detail(request, invoice_id):
    if not (request.user.is_superuser or request.user.is_staff or request.user.is_authenticated):
        return redirect('home')
    invoice = get_object_or_404(Invoice, id=invoice_id)
    return render(request, 'admin/invoice.html', {'invoice': invoice, 'order': invoice.order, 'items': invoice.order.items.all()})

@login_required
def create_invoice(request):
    if not (request.user.is_superuser or request.user.is_staff):
        return redirect('home')
    products = CoffeeModel.objects.all()
    
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        customer_email = request.POST.get('customer_email')
        customer_address = request.POST.get('customer_address')
        tax_rate = Decimal(request.POST.get('tax_rate', '3.00'))
        
        order = Order.objects.create(
            user=request.user,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_address=customer_address,
            tax_rate=tax_rate,
            status='paid'
        )
        
        product_ids = request.POST.getlist('product_id[]')
        quantities = request.POST.getlist('quantity[]')
        prices = request.POST.getlist('price[]')
        
        for i in range(len(product_ids)):
            if product_ids[i]:
                product = get_object_or_404(CoffeeModel, id=product_ids[i])
                quantity = int(quantities[i])
                price = Decimal(prices[i])
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=price
                )
        
        invoice_number = f'INV-{timezone.now().year}-{order.id:05d}'
        Invoice.objects.create(
            order=order,
            invoice_number=invoice_number
        )
        
        messages.success(request, 'Invoice created successfully!')
        return redirect('invoice_list')
    
    return render(request, 'admin/create_invoice.html', {'products': products})