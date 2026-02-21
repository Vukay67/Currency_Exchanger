from django.shortcuts import render
from .models import Currency
from .forms import CurrencyForm

def main_page(request):
    result = None
    result_code = None
    som_value = None
    
    if request.method == "POST":
        form = CurrencyForm(request.POST)
        if form.is_valid():
            value = form.cleaned_data.get("value")
            currency_code = form.cleaned_data.get("currency_code")

            result = value / currency_code.rate_to_som       
            result_code = currency_code.code
            som_value = value
    else:
        form = CurrencyForm()

    currency_list = Currency.objects.all()
    context = {
        'currency_list': currency_list,
        'form': form,
        'result': round(result, 2),
        'result_code': result_code,
        'som_value': som_value
    }

    return render(request, 'index.html', context)