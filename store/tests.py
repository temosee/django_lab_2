from django.test import TestCase

from .models import Cart, Customer, Product


class CartModelTests(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(name='Иван', email='ivan@example.com')
        self.cart = Cart.objects.create(customer=self.customer)
        self.p1 = Product.objects.create(name='Книга', price=500)
        self.p2 = Product.objects.create(name='Ручка', price=50)
        self.cart.products.add(self.p1, self.p2)

    def test_product_count(self):
        self.assertEqual(self.cart.product_count(), 2)

    def test_total_price(self):
        self.assertEqual(self.cart.total_price(), 550)
