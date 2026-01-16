from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Comment
from .forms import CommentForm
from pin_quotes.models import Quote

class CommentAddView(LoginRequiredMixin, View):
    def post(self, request, quote_id):
        quote = get_object_or_404(Quote, pk=quote_id)
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.quote = quote
            comment.save()
        return redirect('pin_quotes:detail', pk=quote_id)
