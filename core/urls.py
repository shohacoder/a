from django.urls import path

from .views import *


urlpatterns = [
    path("about_product/", about_products ),
    path("about_category/", about_category),
    path("contact/", contact),
    path("menu/", menu),
    path("company/", company)
]