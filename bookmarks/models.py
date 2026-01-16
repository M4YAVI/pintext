from django.db import models
from django.conf import settings

class Bookmark(models.Model):
    quote = models.ForeignKey('pin_quotes.Quote', on_delete=models.CASCADE, related_name='bookmarked_by')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('quote', 'user')

    def __str__(self):
        return f"{self.user} bookmarked {self.quote}"
