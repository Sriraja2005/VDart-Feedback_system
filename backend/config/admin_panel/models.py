from django.db import models
from django.contrib.auth.models import User

class AdminProfile(models.Model):
    ROLE_CHOICES = [
        ('ADMIN', 'admin'),
        ('SUPER_ADMIN', 'super_admin'),
        ('HR', 'hr'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='ADMIN')
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return f"{self.user.username} - {self.role}"

    class Meta:
        verbose_name = 'Admin Profile'
        verbose_name_plural = 'Admin Profiles'