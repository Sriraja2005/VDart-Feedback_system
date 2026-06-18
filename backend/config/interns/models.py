from django.db import models


class Intern(models.Model):
    status_choices = [('NOT_STARTED', 'not_started'), ('EDITABLE', 'editable'), ('LOCKED', 'locked')]
    intern_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    batch = models.CharField(max_length=50)
    department = models.CharField(max_length=100, blank=True, null=True)
    submission_count = models.PositiveSmallIntegerField(default=0)
    feedback_status = models.CharField(max_length=20, choices=status_choices, default='NOT_STARTED')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    
    def __str__(self):
        return f"{self.intern_id} - {self.name}"

# Create your models here.
