from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class MemberProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='member_profile')
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"MemberProfile({self.user.username})"


class Notification(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"Notification(to={self.member.user.username}, read={self.is_read})"

# Create your models here.
