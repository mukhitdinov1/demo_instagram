from django.contrib import admin
from .models import Instagram


@admin.register(Instagram)
class InstagramAdmin(admin.ModelAdmin):
    list_display = ('title','author','created_at')
    prepopulated_fields = {'slug':('title',)}