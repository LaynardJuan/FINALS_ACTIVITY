from django.contrib import admin

from .models import Profile, Post


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "username", "location")


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("profile", "content", "created_at")
