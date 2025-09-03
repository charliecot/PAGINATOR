from django.shortcuts import render
# Create your views here.
from django.core.paginator import Paginator
from django.shortcuts import render


from .models import Product  # example model

def product_list(request):
    products = Product.objects.all()  # queryset
    paginator = Paginator(products, 3)  # Show 10 products per page

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)  # returns Page object

    return render(request, "product_list.html", {"page_obj": page_obj})

