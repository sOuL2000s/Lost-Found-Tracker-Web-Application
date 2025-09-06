# items/forms.py

from django import forms
from .models import LostFoundItem

class LostFoundItemForm(forms.ModelForm):
    date_lost_found = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label="Date Lost/Found"
    )
    
    class Meta:
        model = LostFoundItem
        fields = ['title', 'description', 'category', 'item_type',
                  'location_description', 'date_lost_found', 'contact_phone', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Red Leather Wallet'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe the item in detail'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'item_type': forms.RadioSelect(attrs={'class': 'form-check-input'}), # Use radio buttons for Lost/Found
            'location_description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Near fountain in Central Park'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., +1 (555) 123-4567'}),
            # 'image': forms.FileInput(attrs={'class': 'form-control-file'}), # Handled by default.
        }
        labels = {
            'item_type': 'Is this item lost or found?',
            'location_description': 'Where was it lost/found?',
            'contact_phone': 'Your Phone Number (Optional)',
        }