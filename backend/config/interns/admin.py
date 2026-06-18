from django.contrib import admin
from .models import Intern


@admin.register(Intern)
class InternAdmin(admin.ModelAdmin):
    list_display = ('id', 'intern_id', 'name', 'email', 'batch', 'department', 'submission_count', 'feedback_status', 'created_at', 'updated_at')
    list_filter = ('batch', 'department', 'feedback_status')
    search_fields = ('intern_id', 'name', 'email')


