from django.contrib import admin
from .models import order, orderItem
# Register your models here.

class orderadmin(admin.ModelAdmin):
    list_display = ('customer','order_date')
    list_filter = ('customer',)
    search_fields = ('customer',)

class orderitemadmin(admin.ModelAdmin):
    list_display = ('food','discount','quantity')
    list_filter = ('food',)
    search_fields = ('food',)


admin.site.register(order, orderadmin)
admin.site.register(orderItem, orderitemadmin)

