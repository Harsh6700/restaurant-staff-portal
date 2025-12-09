from django.contrib import admin
from django.utils.html import mark_safe
from .models import Section, Staff, Shift

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'section', 'hire_date', 'photo_tag')
    list_filter = ('role', 'section')
    search_fields = ('name', 'role')
    readonly_fields = ('photo_tag',)

    def photo_tag(self, obj):
        if obj.photo:
            return mark_safe(f'<img src="{obj.photo.url}" width="60" height="60" style="border-radius: 5px;" />')
        return "No Image"

    photo_tag.short_description = 'Photo Preview'


@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ('staff', 'date', 'start_time', 'end_time')
    list_filter = ('date', 'staff')
