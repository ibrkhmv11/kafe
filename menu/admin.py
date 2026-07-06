from django.contrib import admin
from django.utils.html import format_html
# Modellar importini tekshiring. Agar model nomi kichik harfda bo'lsa, 'category' deb yozamiz
from .models import category

@admin.register(category)  # 1-marta ro'yxatdan o'tkazish (Dekorator orqali)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'display_image']
    readonly_fields = ['preview_image']

    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return "Rasm yo'q"
    display_image.short_description = 'Rasm'

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="150" style="border-radius: 10px;" />', obj.image.url)
        return "Rasm yuklanmagan"
    preview_image.short_description = 'Rasm ko\'rinishi'

# DIQQAT: Faylning eng pastida turgan admin.site.register(category, CategoryAdmin) qatorini o'chirib tashlang!