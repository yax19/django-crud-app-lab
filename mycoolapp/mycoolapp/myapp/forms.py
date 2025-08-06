from django import forms
from .models import PrimaryModel, SecondaryModel, TertiaryModel

class PrimaryModelForm(forms.ModelForm):
    class Meta:
        model = PrimaryModel
        fields = ['name', 'description']

class SecondaryModelForm(forms.ModelForm):
    class Meta:
        model = SecondaryModel
        fields = ['primary_model', 'name', 'description']

class TertiaryModelForm(forms.ModelForm):
    class Meta:
        model = TertiaryModel
        fields = ['name', 'description', 'primary_models']
