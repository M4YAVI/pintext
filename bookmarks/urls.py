from django.urls import path
from .views import BookmarkToggleView

app_name = 'bookmarks'

urlpatterns = [
    path('toggle/<int:quote_id>/', BookmarkToggleView.as_view(), name='toggle'),
]
