from django.contrib import admin
from mib.models import CoffeeModel,Table,Tag,TeamMember,Blog,CategoryModel,CartModel,Brand

# Register your models here.
admin.site.register(CoffeeModel)
admin.site.register(Brand)
admin.site.register(Blog)
admin.site.register(Table)
admin.site.register(Tag)
admin.site.register(CategoryModel)
admin.site.register(TeamMember)
admin.site.register(CartModel)