from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
from cart.cart import Cart
from store.models import Coupon
from .models import Order, OrderItem
from .forms import CheckoutForm

def checkout_view(request):
    cart = Cart(request)
    if not len(cart):
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:detail')
    coupon=None; discount=0
    cid = request.session.get('coupon_id')
    if cid:
        try:
            coupon = Coupon.objects.get(pk=cid, is_active=True)
            discount = coupon.calc_discount(cart.subtotal)
        except Coupon.DoesNotExist: pass
    subtotal = cart.subtotal
    shipping = 0 if subtotal >= settings.FREE_SHIPPING_THRESHOLD else settings.SHIPPING_COST
    tax = round((subtotal-discount)*settings.TAX_RATE, 2)
    total = round(subtotal-discount+shipping+tax, 2)
    form = CheckoutForm(request.POST or None, user=request.user if request.user.is_authenticated else None)
    if request.method == 'POST' and form.is_valid():
        order = form.save(commit=False)
        if request.user.is_authenticated: order.user = request.user
        order.subtotal=subtotal; order.discount=discount; order.shipping_cost=shipping
        order.tax=tax; order.total=total
        order.coupon_code = coupon.code if coupon else ''
        
        # Payment Logic: 'card' and 'netbanking' go to a gateway simulation
        is_simulation = order.payment_method in ['card', 'netbanking']
        order.is_paid = False if is_simulation else (order.payment_method == 'upi')
        order.status = 'pending'
        order.save()
        
        for item in cart:
            OrderItem.objects.create(order=order,product=item['product'],name=item['product'].name,
                sku=item['product'].sku,quantity=item['qty'],unit_price=item['price'])
            if not is_simulation: # Only deduct stock now for COD/UPI
                p=item['product']; p.stock=max(0,p.stock-item['qty']); p.save(update_fields=['stock'])
        
        if not is_simulation: # Finalize COD/UPI now
            if coupon: coupon.used_count+=1; coupon.save(update_fields=['used_count'])
            cart.clear()
            request.session.pop('coupon_id',None)
            messages.success(request, f'Order {order.order_number} placed successfully!')
            return redirect('orders:success', order_number=order.order_number)
        else:
            # For Card/Netbanking, go to payment simulation
            return redirect('orders:payment_gateway', order_number=order.order_number)

    return render(request, 'orders/checkout.html', {
        'form':form,'cart':cart,'coupon':coupon,'discount':discount,
        'subtotal':subtotal,'shipping':shipping,'tax':tax,'total':total,
    })

def payment_gateway(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'success':
            order.is_paid = True
            order.status = 'confirmed'
            order.save()
            # Deduct stock on successful payment
            for item in order.items.all():
                if item.product:
                    item.product.stock = max(0, item.product.stock - item.quantity)
                    item.product.save(update_fields=['stock'])
            
            # Clear cart if it hasn't been cleared (might happen if user revisits)
            cart = Cart(request)
            if len(cart):
                cart.clear()
            
            messages.success(request, 'Payment Successful! Your order has been placed.')
            return redirect('orders:success', order_number=order.order_number)
        else:
            messages.error(request, 'Payment Failed or Cancelled.')
            return redirect('orders:checkout')
            
    return render(request, 'orders/payment_gateway.html', {'order': order})

def order_success(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    return render(request, 'orders/success.html', {'order':order})

def order_detail(request, order_number):
    if request.user.is_authenticated:
        order = get_object_or_404(Order, order_number=order_number, user=request.user)
    else:
        order = get_object_or_404(Order, order_number=order_number)
    return render(request, 'orders/order_detail.html', {'order':order})

@login_required
def order_cancel(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    if request.method == 'POST':
        if order.status in ('pending','confirmed'):
            for item in order.items.filter(product__isnull=False):
                item.product.stock+=item.quantity; item.product.save(update_fields=['stock'])
            order.status='cancelled'; order.save(update_fields=['status'])
            messages.success(request, f'Order {order.order_number} cancelled.')
        else: messages.error(request, 'This order cannot be cancelled.')
    return redirect('accounts:orders')
