from django.shortcuts import render
from .models import Product

# Create your views here.


def homepage(request):
    product = Product.objects.all()
    context = {
        'product': product,

    }
    return render(request, 'myapp/index.html', context=context)