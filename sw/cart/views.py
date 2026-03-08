from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.conf import settings
from store.models import Product, Coupon
from .cart import Cart

def cart_detail(request):
    cart = Cart(request)
    coupon = None; discount = 0
    cid = request.session.get('coupon_id')
    if cid:
        try:
            coupon = Coupon.objects.get(pk=cid, is_active=True)
            discount = coupon.calc_discount(cart.subtotal)
        except Coupon.DoesNotExist: pass
    subtotal = cart.subtotal
    shipping = 0 if subtotal >= settings.FREE_SHIPPING_THRESHOLD else settings.SHIPPING_COST
    tax = round((subtotal - discount) * settings.TAX_RATE, 2)
    total = round(subtotal - discount + shipping + tax, 2)
    return render(request, 'cart/cart.html', {
        'cart':cart,'coupon':coupon,'discount':discount,
        'subtotal':subtotal,'shipping':shipping,'tax':tax,'total':total,
        'free_shipping_threshold':settings.FREE_SHIPPING_THRESHOLD,
    })

@require_POST
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    cart = Cart(request)
    added = cart.add(product, quantity=int(request.POST.get('quantity', 1)))
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        if added:
            return JsonResponse({'count': len(cart), 'message': f'"{product.name}" added to cart!'})
        return JsonResponse({'count': len(cart), 'message': f'Cannot add more of "{product.name}" (out of stock)', 'status': 'error'})
    
    if added:
        messages.success(request, f'"{product.name}" added to cart!')
    else:
        messages.error(request, f'Cannot add more of "{product.name}" (out of stock)')
    return redirect(request.META.get('HTTP_REFERER', '/'))

@require_POST
def buy_now(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    cart = Cart(request)
    cart.add(product, quantity=int(request.POST.get('quantity', 1)))
    return redirect('orders:checkout')

@require_POST
def cart_remove(request, pk):
    Cart(request).remove(get_object_or_404(Product, pk=pk))
    return redirect('cart:detail')

@require_POST
def cart_update(request, pk):
    Cart(request).update(get_object_or_404(Product, pk=pk), int(request.POST.get('quantity',1)))
    return redirect('cart:detail')

@require_POST
def apply_coupon(request):
    code = request.POST.get('code','').strip()
    cart = Cart(request)
    try:
        c = Coupon.objects.get(code__iexact=code, is_active=True)
        valid,msg = c.is_valid_for(cart.subtotal)
        if valid:
            request.session['coupon_id'] = c.pk
            messages.success(request, f'Coupon "{c.code}" applied! You save ₹{c.calc_discount(cart.subtotal):.2f}')
        else: messages.error(request, msg)
    except Coupon.DoesNotExist: messages.error(request, 'Invalid coupon code.')
    return redirect('cart:detail')

def remove_coupon(request):
    request.session.pop('coupon_id', None)
    messages.info(request, 'Coupon removed.')
    return redirect('cart:detail')

@require_POST
def cart_clear(request):
    Cart(request).clear()
    return redirect('cart:detail')
