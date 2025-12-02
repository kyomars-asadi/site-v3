from django import forms
from .models import ContactMessage



class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'اسم شما'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ایمیل شما'}),
            'message': forms.Textarea(attrs={'placeholder': 'یک پیام بنویس', 'rows': 4}),
        }
