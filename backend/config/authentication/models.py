from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator

# Create your models here.

class OTPVerification(models.Model):
    
    intern = models.ForeignKey('interns.Intern', on_delete=models.CASCADE, related_name='otp_verifications')
    otp_code = models.CharField(max_length=6,validators=[MinLengthValidator(6)])
    resend_count = models.PositiveSmallIntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    verified_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.intern.intern_id} - {self.otp_code}"
    
    class Meta:
        ordering = ['-created_at']
