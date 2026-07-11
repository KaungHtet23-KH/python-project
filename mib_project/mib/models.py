from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.core.exceptions import ValidationError
# Create your models here.

class CategoryModel(models.Model):
    name=models.CharField(max_length=255,blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    submitted_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Brand(models.Model):
    name=models.CharField(max_length=255,blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class CoffeeModel(models.Model):
    name=models.CharField(max_length=255,blank=True,null=True)
    brand=models.ForeignKey(Brand,on_delete=models.CASCADE,blank=True,null=True)
    category=models.ForeignKey(CategoryModel,on_delete=models.CASCADE,blank=True,null=True)
    price=models.DecimalField(decimal_places=2,max_digits=8,blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    image1=models.ImageField(upload_to='uploads/',blank=True,null=True)
    image2=models.ImageField(upload_to='uploads/',blank=True,null=True)
    description=models.TextField(blank=True,null=True)

    submitted_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,blank=True,null=True)
    position=models.CharField(max_length=255,blank=True,null=True)
    photo=models.ImageField(upload_to='uploads/',blank=True,null=True)
    username=models.CharField(max_length=255,blank=True,null=True)
    phone=models.CharField(max_length=255,blank=True,null=True)
    address=models.TextField(blank=True,null=True)
    bio=models.TextField(blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
class CartModel(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)

class CartItemModel(models.Model):
    product=models.ForeignKey(CoffeeModel,on_delete=models.CASCADE,blank=True,null=True)
    cart=models.ForeignKey(CartModel,on_delete=models.CASCADE,related_name='item')
    quantity=models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.product.price * self.quantity

class Feedback(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,blank=True,null=True)
    username=models.CharField(max_length=255,blank=True,null=True)
    subject=models.TextField(blank=True,null=True)
    email=models.EmailField(blank=True,null=True)
    rating=models.IntegerField(choices=[(i,str(i)) for i in range(1,6) ],blank=True,null=True)
    description=models.TextField(blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}-{self.username}-{self.rating}'

class Table(models.Model):
    name=models.CharField(max_length=255,blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    description=models.TextField(blank=True,null='True')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Reservation(models.Model):
    STATUS_CHOICES=[('pending','Pending'),('active','Active'),('finished','Finished')]
    user=models.ForeignKey(User,on_delete=models.CASCADE,blank=True,null=True)
    username=models.CharField(max_length=255,blank=True,null=True)
    table=models.ForeignKey(Table,on_delete=models.CASCADE,blank=True,null=True)
    people=models.PositiveIntegerField(default=1)
    description=models.TextField(blank=True,null=True)
    status=models.CharField(max_length=255,choices=STATUS_CHOICES,default='pending')
    date=models.DateField(blank=True,null=True)
    time=models.TimeField(blank=True,null=True)
    phone=models.CharField(max_length=255,blank=True,null=True)
    submited_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=['table','date','time']

    def __str__(self):
        return f'{self.user}-{self.username}-{self.people}-{self.table}-{self.status}'
    
    def mark_as_finished(self):
        if self.status != 'finished':
            self.status = 'finished'
            self.save()

    def mark_as_active(self):
        if self.status != 'active':
            self.status = 'active'
            self.save()
    
class Tag(models.Model):
    name=models.CharField(max_length=255,blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Blog(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,blank=True,null=True)
    tag=models.ForeignKey(Tag,on_delete=models.CASCADE,blank=True,null=True)
    title=models.CharField(max_length=255,blank=True,null=True)
    content=models.TextField(blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    video=models.FileField(upload_to='uploads',blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
        
    def __str__(self):
        return self.title
    
class TeamMember(models.Model):
    member=models.CharField(max_length=255,blank=True,null=True)
    image=models.ImageField(upload_to='uploads/',blank=True,null=True)
    member_position=models.CharField(max_length=255,blank=True,null=True)
    facebook=models.URLField(blank=True,null=True)
    tiktok=models.CharField(max_length=255,blank=True,null=True)
    instagram=models.CharField(max_length=255,blank=True,null=True)

    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.member

class Review(models.Model):
    menu=models.ForeignKey(CoffeeModel,on_delete=models.CASCADE,related_name='reviews')
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    username=models.CharField(max_length=255,blank=True,null=True)
    rating=models.IntegerField(choices=[(i,str(i))for i in range(1,6)],blank=True,null=True)
    email=models.EmailField(blank=True,null=True)
    description=models.TextField(blank=True,null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.menu.name}-{self.rating}-{self.username}'


class Order(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('paid', 'Paid'), ('cancelled', 'Cancelled')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    customer_name = models.CharField(max_length=255, blank=True, null=True)
    customer_email = models.EmailField(blank=True, null=True)
    customer_address = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=3.00)

    def __str__(self):
        return f'Order {self.id} - {self.customer_name}'

    @property
    def subtotal(self):
        return sum(item.total_price for item in self.items.all())

    @property
    def tax(self):
        return self.subtotal * (self.tax_rate / 100)

    @property
    def grand_total(self):
        return self.subtotal + self.tax


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(CoffeeModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f'{self.quantity}x {self.product.name}'

    @property
    def total_price(self):
        return self.price * self.quantity


class Invoice(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='invoice')
    invoice_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Invoice {self.invoice_number}'




