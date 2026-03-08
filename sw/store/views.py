from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Product, Category, Review, Wishlist

def home(request):
    return render(request, 'store/home.html', {
        'featured': Product.objects.filter(is_active=True, is_featured=True)[:8],
        'new_arrivals': Product.objects.filter(is_active=True, is_new=True)[:4],
        'bestsellers': Product.objects.filter(is_active=True, is_bestseller=True)[:4],
        'categories': Category.objects.filter(is_featured=True)[:6],
        'on_sale': Product.objects.filter(is_active=True, original_price__isnull=False)[:4],
    })

def category_list(request):
    return render(request, 'store/category_list.html', {
        'categories': Category.objects.all()
    })

def product_list(request):
    qs = Product.objects.filter(is_active=True).select_related('category')
    categories = Category.objects.all()
    cat_slug = request.GET.get('category','')
    q = request.GET.get('q','')
    min_price = request.GET.get('min_price','')
    max_price = request.GET.get('max_price','')
    sort = request.GET.get('sort','newest')
    in_stock = request.GET.get('in_stock','')
    on_sale = request.GET.get('on_sale','')
    if cat_slug: qs = qs.filter(category__slug=cat_slug)
    if q: qs = qs.filter(Q(name__icontains=q)|Q(description__icontains=q))
    if min_price: qs = qs.filter(price__gte=min_price)
    if max_price: qs = qs.filter(price__lte=max_price)
    if in_stock: qs = qs.filter(stock__gt=0)
    if on_sale: qs = qs.filter(original_price__isnull=False)
    sort_map = {'price_asc':'price','price_desc':'-price','name':'name','newest':'-created_at'}
    qs = qs.order_by(sort_map.get(sort,'-created_at'))
    paginator = Paginator(qs, 12)
    page = paginator.get_page(request.GET.get('page'))
    selected_category = categories.filter(slug=cat_slug).first() if cat_slug else None
    return render(request, 'store/product_list.html', {
        'products': page, 'categories': categories,
        'selected_category': selected_category,
        'query': q, 'sort': sort,
        'filters': {'min_price':min_price,'max_price':max_price,'in_stock':in_stock,'on_sale':on_sale},
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    reviews = product.reviews.filter(approved=True)
    related = Product.objects.filter(category=product.category, is_active=True).exclude(pk=product.pk)[:4]
    user_review = None
    wishlist_ids = []
    if request.user.is_authenticated:
        user_review = reviews.filter(user=request.user).first()
        wl,_ = Wishlist.objects.get_or_create(user=request.user)
        wishlist_ids = list(wl.products.values_list('id',flat=True))
    if request.method == 'POST' and request.user.is_authenticated and not user_review:
        body = request.POST.get('body','')
        if body.strip():
            Review.objects.create(product=product, user=request.user,
                rating=int(request.POST.get('rating',5)),
                title=request.POST.get('title',''), body=body)
            messages.success(request, 'Review submitted! Thank you.')
            return redirect('store:product_detail', slug=slug)
    return render(request, 'store/product_detail.html', {
        'product':product,'reviews':reviews,'related':related,
        'user_review':user_review,'wishlist_ids':wishlist_ids,
    })

@login_required
def toggle_wishlist(request, pk):
    product = get_object_or_404(Product, pk=pk)
    wl,_ = Wishlist.objects.get_or_create(user=request.user)
    if product in wl.products.all():
        wl.products.remove(product); in_wl = False
    else:
        wl.products.add(product); in_wl = True
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'in_wishlist':in_wl})
    return redirect(request.META.get('HTTP_REFERER','/'))

@login_required
def wishlist_view(request):
    wl,_ = Wishlist.objects.get_or_create(user=request.user)
    return render(request, 'store/wishlist.html', {'wishlist':wl})

def search_view(request):
    return redirect(f"/products/?q={request.GET.get('q','')}")

def about_view(request):
    return render(request, 'store/about.html')

def contact_view(request):
    if request.method == 'POST':
        messages.success(request, "Thanks! We'll get back to you within 24 hours.")
        return redirect('store:contact')
    return render(request, 'store/contact.html')
