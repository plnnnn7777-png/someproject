from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "duration_minutes")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "description")
    exclude = ("is_featured",)

@admin.register(Specialist)
class SpecialistAdmin(admin.ModelAdmin):
    list_display = ("name", "position", "experience", "is_active")
    search_fields = ("name", "position", "bio")
    list_filter = ("is_active", "position")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "service", "date", "time", "specialist")
    list_filter = ("date", "service", "specialist")
    search_fields = ("customer_name", "customer_phone", "notes")
    date_hierarchy = "date"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "service", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("customer_name", "comment", "service__title")
    date_hierarchy = "created_at"


    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock")
    list_filter = ("category",)
    search_fields = ("name", "description", "category")
    list_editable = ("price", "stock")   