from django.shortcuts import render, redirect

from django.contrib.auth.hashers import check_password
from store.models.customer import Customer
from django.views import View

from store.models.product import Products
from store.models.orders import Order


class CheckOut(View):
    def post(self, request):
        customer_id = request.session.get('customer')
        if not customer_id:
            return redirect('login')

        address = request.POST.get('address', '').strip()
        phone = request.POST.get('phone', '').strip()
        cart = request.session.get('cart') or {}
        if not cart:
            return redirect('cart')

        product_ids = [int(pid) for pid in cart.keys()]
        products = Products.get_products_by_id(product_ids)
        if not products:
            request.session['cart'] = {}
            return redirect('cart')

        for product in products:
            quantity = cart.get(str(product.id))
            if not quantity:
                continue
            order = Order(customer=Customer(id=customer_id),
                          product=product,
                          price=product.price,
                          address=address,
                          phone=phone,
                          quantity=quantity)
            order.placeOrder()

        request.session['cart'] = {}
        return redirect('orders')
