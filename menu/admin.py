from django.contrib import admin

from .models import category, Food
# Register your models here.

class categoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    list_filter = ('name',)

class foodAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    list_filter = ('name',)


admin.site.register(category, categoryAdmin)
admin.site.register(Food, foodAdmin)