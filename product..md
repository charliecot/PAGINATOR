from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Product  # example model

def product_list(request):
    products = Product.objects.all()  # 1. Get all products from DB

    paginator = Paginator(products, 2)  # 2. Split products into pages, 2 per page

    page_number = request.GET.get("page")  # 3. Check the URL for ?page=...
    page_obj = paginator.get_page(page_number)  # 4. Get the right page

    return render(request, "product_list.html", {"page_obj": page_obj})

 Get all products.

Split them into pages (2 per page).

Get the current page from the URL.

Pass only that page’s products to the template.


#PAGINATE CONTROL  TEMPLATE

page_obj is the page object Django gives you.

It knows:

page_obj.number → current page number

page_obj.has_previous → whether there’s a previous page

page_obj.previous_page_number → the page number before the current one

page_obj.has_next → whether there’s a next page

page_obj.next_page_number → the page number after the current one

page_obj.paginator.num_pages → total number of pages

page_obj.paginator.page_range → list of all page numbers (like [1, 2, 3, 4, 5])






