
from django.shortcuts import render
from .models import Product

def home(request):
    in_stock = Product.objects.filter(in_stock=True)
    out_of_stock = Product.objects.filter(in_stock=False)
    return render(request, 'inventory/index.html', 
                 {'in_stock': in_stock, 'out_of_stock': out_of_stock})
