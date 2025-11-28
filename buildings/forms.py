from django import forms
from .models import Building


class BuildingForm(forms.ModelForm):
    class Meta:
        model = Building
        fields = ['name', 'architect', 'image', 'description']

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100,
                           label='お名前',
                           widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='メールアドレス',
                             widget=forms.EmailInput(attrs={'class': 'form-control'}))
    phone = forms.CharField(max_length=20,
                            label='電話番号',
                            required=False,
                            widget=forms.TextInput(attrs={'class': 'form-control'}))
    message = forms.CharField(label='お問い合わせ内容',
                              widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))