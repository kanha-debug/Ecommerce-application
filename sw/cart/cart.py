from django.conf import settings
from store.models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_KEY)
        if not cart:
            cart = self.session[settings.CART_SESSION_KEY] = {}
        self.cart = cart

    def add(self, product, quantity=1):
        pid = str(product.pk)
        if pid not in self.cart:
            self.cart[pid] = {'qty':0,'price':str(product.price)}
        old_qty = self.cart[pid]['qty']
        self.cart[pid]['qty'] = min(self.cart[pid]['qty']+quantity, product.stock)
        self._save()
        return self.cart[pid]['qty'] > old_qty

    def remove(self, product):
        self.cart.pop(str(product.pk), None); self._save()

    def update(self, product, quantity):
        pid = str(product.pk)
        if pid in self.cart:
            if quantity <= 0: self.remove(product)
            else: self.cart[pid]['qty'] = min(quantity, product.stock); self._save()

    def clear(self):
        self.cart = {}
        self.session[settings.CART_SESSION_KEY] = {}
        self.session.modified = True

    def _save(self):
        self.session[settings.CART_SESSION_KEY] = self.cart
        self.session.modified = True

    def __iter__(self):
        products = Product.objects.filter(pk__in=self.cart.keys())
        # Create a deep copy for iteration to avoid polluting session with non-serializable objects
        cart_data = {str(k): v.copy() for k, v in self.cart.items()}
        for p in products:
            item = cart_data[str(p.pk)]
            item['product'] = p
            item['total'] = round(float(item['price'])*item['qty'],2)
            yield item

    def __len__(self): return sum(i['qty'] for i in self.cart.values())

    @property
    def subtotal(self): return round(sum(float(i['price'])*i['qty'] for i in self.cart.values()),2)
