from django.contrib import admin
from .models import BrandProject
from .models import BlogPost, CurrentProject
from .models import ContactMessage

@admin.register(BrandProject)
class BrandProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "website_url", "is_active", "order")
    list_filter = ("category", "is_active")
    search_fields = ("name", "website_url")
    ordering = ("category", "order", "name")

@admin.register(CurrentProject)
class ProjectUpdateAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "is_active", "updated_at")
    list_filter = ("is_active", "status")
    search_fields = ("title",)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "team", "is_published", "created_at")
    list_filter = ("team", "is_published")
    search_fields = ("title", "excerpt", "content")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "is_read", "created_at")
    list_filter = ("is_read",)
    search_fields = ("full_name", "email", "phone", "subject", "message")