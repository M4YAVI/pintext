from django.urls import path
from .views import QuoteListView, QuoteCreateView, QuoteDetailView

app_name = 'pin_quotes'

urlpatterns = [
    path('', QuoteListView.as_view(), name='list'),
    path('tag/<slug:tag_slug>/', QuoteListView.as_view(), name='list_by_tag'),
    path('new/', QuoteCreateView.as_view(), name='create'),
    path('<int:pk>/', QuoteDetailView.as_view(), name='detail'),
]
