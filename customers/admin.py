from django.contrib import admin

from .models import Reservation , Customer

class customerAdmin(admin.ModelAdmin):
    list_filter = ('first_name', 'last_name')
    search_fields = ('first_name',)
    list_display = ('first_name', 'last_name')

class reservationAdmin(admin.ModelAdmin):
    list_filter = ('customer__first_name', 'customer__last_name')
    search_fields = ('first_name',)
    list_display = ('customer', 'people_count')

# Register your models here.
admin.site.register(Customer , customerAdmin)
admin.site.register(Reservation , reservationAdmin)