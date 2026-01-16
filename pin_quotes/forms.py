from django import forms
from .models import Quote

class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ('content', 'author', 'source', 'tags')
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter the quote text...'}),
            'author': forms.TextInput(attrs={'placeholder': 'Who said it?'}),
            'source': forms.TextInput(attrs={'placeholder': 'Where is it from? (Book, Movie, etc.)'}),
            'tags': forms.TextInput(attrs={'placeholder': 'philosophy, life, movies (comma separated)'}),
        }
