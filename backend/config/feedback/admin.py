from django.contrib import admin
from .models import FeedbackHistory, Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('intern','version','recommendation_score','submitted_at','is_visible')
    list_filter = ('training_rating', 'mentor_rating', 'learning_rating', 'environment_rating', 'project_rating', 'recommendation_score', 'submitted_at', 'is_visible')
    search_fields = ('intern__name','intern__intern_id')

@admin.register(FeedbackHistory)
class FeedbackHistoryAdmin(admin.ModelAdmin):
    list_display = ('feedback','version','copy_all_rating_fields','copy_all_text_fields','created_at')
   






