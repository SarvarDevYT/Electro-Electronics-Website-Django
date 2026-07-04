from django.shortcuts import render
from .models import Person, Product

def index(request):
    people = Person.objects.all()
    products = Product.objects.all()
    return render(request, 'index.html', {'people': people, 'products': products})

def bestseller(request):
    return render(request, 'bestseller.html')

def cart(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'cheackout.html')

def contact(request):
    return render(request, 'contact.html')

def shop(request):
    return render(request, 'shop.html')

def single(request):
    return render(request, 'single.html')

def page_404(request):
    return render(request, '404.html')

