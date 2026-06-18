from django.contrib import admin
from .models import OTPVerification



@admin.register(OTPVerification)
class OTPVerificationAdmin(admin.ModelAdmin):
    list_display = ('intern', 'intern', 'otp_code', 'resend_count', 'is_verified', 'created_at', 'expires_at', 'verified_at')
    list_filter = ('is_verified', 'created_at')
    search_fields = ('email','intern__name','intern__intern_id')
