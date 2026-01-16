from django.urls import path
from .views import CommentAddView

app_name = 'comments'

urlpatterns = [
    path('add/<int:quote_id>/', CommentAddView.as_view(), name='add'),
]
