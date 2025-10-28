from django.contrib import admin
from .models import MemberProfile, Notification


@admin.register(MemberProfile)
class MemberProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'created_at')
    search_fields = ('user__username', 'user__email', 'phone_number')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('member', 'message', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('member__user__username', 'message')

# Register your models here.
