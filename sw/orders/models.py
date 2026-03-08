import random, string
from django.db import models
from django.conf import settings

class Order(models.Model):
    STATUS = [('pending','Pending'),('confirmed','Confirmed'),('processing','Processing'),
              ('shipped','Shipped'),('delivered','Delivered'),('cancelled','Cancelled')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    status = models.CharField(max_length=20, choices=STATUS, default='pending')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255)
    address2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='United States')
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping_cost = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    coupon_code = models.CharField(max_length=50, blank=True)
    notes = models.TextField(blank=True)
    payment_method = models.CharField(max_length=50, default='card')
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: ordering = ['-created_at']
    def save(self,*a,**k):
        if not self.order_number:
            self.order_number = 'SW-'+''.join(random.choices(string.digits,k=8))
        super().save(*a,**k)
    @property
    def status_css(self):
        m = {'pending':'warning','confirmed':'info','processing':'primary','shipped':'secondary','delivered':'success','cancelled':'danger'}
        return m.get(self.status,'secondary')
    def __str__(self): return self.order_number

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey('store.Product', on_delete=models.SET_NULL, null=True)
    name = models.CharField(max_length=500)
    sku = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    line_total = models.DecimalField(max_digits=10, decimal_places=2)
    def save(self,*a,**k):
        self.line_total = self.unit_price * self.quantity
        super().save(*a,**k)
    def __str__(self): return f'{self.quantity}x {self.name}'
