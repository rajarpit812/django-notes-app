# in notes/models.py
from django.db import models
from django.contrib.auth.models import User
from taggit.managers import TaggableManager

class Note(models.Model):
    # This links the Note to a specific User
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True, null=True) # Allow blank notes
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Features from our blueprint
    pinned = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False) # For recycle bin

    # From the django-taggit package we installed
    tags = TaggableManager(blank=True)

    def __str__(self):
        return self.title