from django import forms
from .models import Currency

class CurrencyForm(forms.Form):
    value = forms.FloatField(
        label="Сумма в сомах (KGS)",
        widget=forms.NumberInput(attrs={
            "class": "input",
            "placeholder": "Введите любую сумму"
        })
    )
    currency_code = forms.ModelChoiceField(
        label="Валюта",
        queryset=Currency.objects.all(),
        widget=forms.Select(attrs={
            "class": "select",
        })
    )