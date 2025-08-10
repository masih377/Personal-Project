from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['Fullname', 'Email', 'phonenumber', 'Message']
        widgets = {
            'Fullname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'Email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email'}),
            'phonenumber': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your phone'}),
            'Message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your message', 'rows': 5}),
        }
        labels = {
            'Fullname': 'Name',
            'Email': 'Email',
            'phonenumber': 'Phone',
            'Message': 'Message',
        }