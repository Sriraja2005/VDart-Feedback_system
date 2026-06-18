from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, MaxLengthValidator
from django.utils import timezone

class Feedback(models.Model):
    intern = models.OneToOneField('interns.Intern', on_delete=models.CASCADE, related_name='feedback')
    training_rating = models.PositiveSmallIntegerField(validators = [ MinValueValidator(1), MaxValueValidator(5)])
    mentor_rating = models.PositiveSmallIntegerField(validators = [ MinValueValidator(1), MaxValueValidator(5)])
    learning_rating = models.PositiveSmallIntegerField(validators = [ MinValueValidator(1), MaxValueValidator(5)])
    environment_rating = models.PositiveSmallIntegerField(null=True, 
    blank=True,validators = [ MinValueValidator(1), MaxValueValidator(5)])
    project_rating = models.PositiveSmallIntegerField(validators = [ MinValueValidator(1), MaxValueValidator(5)])
    recommendation_score = models.PositiveSmallIntegerField(validators = [ MinValueValidator(1), MaxValueValidator(10)])
    liked_about_internship = models.TextField( validators = [MaxLengthValidator(500)])
    improvement_suggestions = models.TextField( validators = [MaxLengthValidator(500)])
    additional_comments = models.TextField(blank=True, null=True)
    version = models.PositiveSmallIntegerField(default=1)
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_visible = models.BooleanField(default=True)
    hidden_reason = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Feedback  for {self.intern.intern_id} - {self.intern.name} (Version {self.version})"

    class Meta:
        ordering = ['-submitted_at']


class FeedbackHistory(models.Model):
    feedback = models.ForeignKey(Feedback, on_delete=models.CASCADE, related_name='history')
    version = models.PositiveSmallIntegerField()
    copy_all_rating_fields = models.JSONField()
    copy_all_text_fields = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)


  
    
    

    class Meta:
        ordering = ['-created_at']



