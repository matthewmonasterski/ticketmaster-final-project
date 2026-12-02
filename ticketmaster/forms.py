from django import forms
from .models import SavedEvent


class NoteForm(forms.ModelForm):
    class Meta:
        model = SavedEvent
        fields = ['note']
        widgets = {
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 4,
                                          'placeholder': 'e.g., Going with Sam, budget $80'}),
        }