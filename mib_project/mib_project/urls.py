"""
URL configuration for mib_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from views.auth import *
from views.contact import *
from views.page import *
from views.admin.blog_crud import *
from views.admin.category_crud import *
from views.admin.product import *
from views.admin.tag_crud import *
from views.admin.page import *
from views.admin.member import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index,name='home'),
    path('dashboard/',dashboard,name='dashboard'),
    path('status/table/', status_table, name='status_table'),
    path('finished/<int:id>/', finished, name='finished'),
    path('active/<int:id>/', active_status, name='active_status'),
    path('about/',about,name='about'),
    path('invoices/list/',invoice,name='invoice_list'),
    path('invoice/create/', create_invoice, name='create_invoice'),
    path('invoice/',invoice,name='invoice'),
    path('invoice/detail/<int:invoice_id>/', invoice_detail, name='invoice_detail'),
    path('orders/', order_list, name='order_list'),
    path('checkout/', checkout, name='checkout'),
    #Blog
    path('blog/',blog,name='blog'),
    path('blog/detail/<int:id>',blog_detail,name='blogef'),
    path('blog/list/',blog_list,name='blog_list'),
    path('blog/create/',blog_create,name='blog_create'),
    path('blog/update/<int:id>',blog_update,name='blog_update'),
    path('blog/delete/<int:id>',blog_delete,name='blog_delete'),
    #Member crud
    path('member/list/',member_list,name='member_list'),
    path('member/create/',member_create,name='member_create'),
    path('member/update/<int:id>',member_update,name='member_update'),
    path('member/delete/<int:id>',member_delete,name='member_delete'),
    #table crud
    path('table/list/',table_list,name='table_list'),
    path('table/create/',table_create,name='table_create'),
    path('table/update/<int:id>',table_update,name='table_update'),
    path('table/delete/<int:id>',table_delete,name='table_delete'),
    #menu crud
    path('product/list/',product_list,name='product_list'),
    path('product/create/',product_create,name='product_create'),
    path('product/update/<int:id>',product_update,name='product_update'),
    path('product/delete/<int:id>',product_delete,name='product_delete'),
    #category crud
    path('category/list/',category_list,name='category_list'),
    path('category/create/',category_create,name='category_create'),
    path('category/update/<int:id>',category_update,name='category_update'),
    path('category/delete/<int:id>',category_delete,name='category_delete'),
    #tag crud
    path('tag/list/',tag_list,name='tag_list'),
    path('tag/create/',tag_create,name='tag_create'),
    path('tag/update/<int:id>',tag_update,name='tag_update'),
    path('tag/delete/<int:id>',tag_delete,name='tag_delete'),
    #Brand crud
    path('brand/list/',brand_list,name='brand_list'),
    path('brand/update/<int:id>',brand_update,name='brand_update'),
    path('brand/delete/<int:id>',brand_delete,name='brand_delete'),
    #team
    path('our/team/',our_team,name='myteam'),
    #login
    path('login/',login_view,name='login'),
    path('verify/otp/',verify_otp,name='otp'),
    path('register/',register_view,name='register'),
    path('logout/',logout_view,name='logout'),
    #login--end----
    path('profile/',profile_view,name='profile'),
    path('reservation/',reservation,name='reservation'),
    path('shop',shop,name='shop'),
    path('shop/detail/<int:id>',shop_detail,name='shop_detail'),
    path('service/',service,name='service'),
    path('service/detail/',service_detail,name='service_detail'),
    path('add/to/cart/<int:id>',add_to_cart,name='add_cart'),
    path('cart/',cart,name='cart'),
    path('remove/cart/<int:id>',remove_cart,name='remove_cart'),
    path('update/cart/<int:id>/<str:action>/', update_cart_quantity, name='update_cart'),
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)+ static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
