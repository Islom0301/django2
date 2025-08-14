from django.shortcuts import render
from django.views import View
from .models import Product  # Model

class ProductView(View):  # View nomi boshqacha
    def get(self, request):
        products = Product.objects.all()
        context = {'products': products}
        return render(request, 'product.html', context)

