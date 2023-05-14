from django import forms
from .models import Page

class PageForm(forms.ModelForm):

    class Meta:
        model= Page
        fields=['title','archivo']
        widgets= {
            'title': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Título'}),
            'archivo': forms.ClearableFileInput(attrs={'class':'form-control-file mt-3'}),
        }
        labels={
            'title':''
        }
