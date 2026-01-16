from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from taggit.models import Tag
from .models import Quote
from .forms import QuoteForm
from comments.forms import CommentForm

class QuoteListView(ListView):
    model = Quote
    template_name = 'pin_quotes/quote_list.html'
    context_object_name = 'quotes'
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset()
        tag_slug = self.kwargs.get('tag_slug')
        if tag_slug:
            tag = get_object_or_404(Tag, slug=tag_slug)
            queryset = queryset.filter(tags__in=[tag])
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.kwargs.get('tag_slug'):
            context['current_tag'] = self.kwargs.get('tag_slug')
        return context

class QuoteCreateView(LoginRequiredMixin, CreateView):
    model = Quote
    form_class = QuoteForm
    template_name = 'pin_quotes/quote_form.html'
    success_url = reverse_lazy('pin_quotes:list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class QuoteDetailView(DetailView):
    model = Quote
    template_name = 'pin_quotes/quote_detail.html'
    context_object_name = 'quote'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comments.select_related('user').order_by('created_at')
        return context
