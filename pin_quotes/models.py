from django.db import models
from django.conf import settings
from taggit.managers import TaggableManager

class Quote(models.Model):
    content = models.TextField()
    author = models.CharField(max_length=255)
    source = models.CharField(max_length=255, blank=True, help_text="Book, Movie, Song, etc.")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='quotes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    tags = TaggableManager()

    def __str__(self):
        return f"{self.author}: {self.content[:50]}..."
