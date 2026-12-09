from django.shortcuts import render
from django.views.generic import TemplateView
from shop.models import ProductModel, ProductStatusType,ProductCategoryModel


class OrderCheckoutView(TemplateView):
    template_name = "order/checkout.html"