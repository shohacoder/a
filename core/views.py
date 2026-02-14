from django.shortcuts import render

from django.http import HttpRequest

from .models import Product, Category


def about_products(request: HttpRequest):
    products = Product.objects.all()

    context = {
        "title" : "Products",
        "products": products
    }

    return render(request, "core/index.html", context)


def about_category(request: HttpRequest):
    category = Category.objects.all()

    context = {
        "title" : "Category",
        "categories" : category
    }

    return render(request, "core/category.html", context)



def contact(request: HttpRequest):

    context = {
        "title" : "Contact",
        "phone" : "+998908370253",
        "telegram" : "Abdurahimov Shohruh",
        "instagram" : "abdurahimov_pyt3"
    }

    return render(request, "core/contact.html", context)


def menu(request: HttpRequest):

    context = {
        "title" : "menu"
    }

    return render(request, "core/menu.html", context)

def company(request: HttpRequest):

    context = {
        "title" : "About company"
    }

    return render(request, "core/company.html", context)





