from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Bookmark
from pin_quotes.models import Quote

class BookmarkToggleView(LoginRequiredMixin, View):
    def post(self, request, quote_id):
        quote = get_object_or_404(Quote, pk=quote_id)
        bookmark, created = Bookmark.objects.get_or_create(user=request.user, quote=quote)
        if not created:
            bookmark.delete()
        # Redirect back to the same page
        return redirect(request.META.get('HTTP_REFERER', 'home'))
