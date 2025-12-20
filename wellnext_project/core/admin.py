from django.contrib import admin
from .models import Profile, Post, Comment

# This makes the lists appear in your Admin Panel
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'wellnext_id') # Shows Username and ID columns

admin.site.register(Post)
admin.site.register(Comment)