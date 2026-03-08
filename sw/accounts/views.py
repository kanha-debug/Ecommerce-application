from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfileForm, AddressForm
from .models import Address

def register_view(request):
    if request.user.is_authenticated: return redirect('store:home')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Welcome, {user.first_name}! Account created successfully.')
        return redirect('store:home')
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated: return redirect('store:home')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, f'Welcome back, {form.get_user().first_name}!')
        return redirect(request.GET.get('next', '/'))
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been signed out.')
    return redirect('store:home')

@login_required
def dashboard_view(request):
    from orders.models import Order
    from store.models import Wishlist
    orders = Order.objects.filter(user=request.user)
    recent_orders = orders.order_by('-created_at')[:5]
    wishlist = Wishlist.objects.get_or_create(user=request.user)[0]
    
    context = {
        'recent_orders': recent_orders,
        'order_count': orders.count(),
        'wishlist_count': wishlist.products.count(),
        'address_count': request.user.addresses.count()
    }
    return render(request, 'accounts/dashboard.html', context)

@login_required
def profile_view(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Profile updated.')
        return redirect('accounts:profile')
    return render(request, 'accounts/profile.html', {'form': form})

@login_required
def addresses_view(request):
    return render(request, 'accounts/addresses.html', {'addresses': request.user.addresses.all()})

@login_required
def address_add_view(request):
    form = AddressForm(request.POST or None)
    if form.is_valid():
        addr = form.save(commit=False)
        addr.user = request.user
        if addr.is_default: request.user.addresses.update(is_default=False)
        addr.save()
        messages.success(request, 'Address saved.')
        return redirect('accounts:addresses')
    return render(request, 'accounts/address_form.html', {'form': form, 'action': 'Add'})

@login_required
def address_delete_view(request, pk):
    addr = get_object_or_404(Address, pk=pk, user=request.user)
    if request.method == 'POST':
        addr.delete()
        messages.success(request, 'Address removed.')
    return redirect('accounts:addresses')

@login_required
def orders_view(request):
    from orders.models import Order
    return render(request, 'accounts/orders.html', {'orders': Order.objects.filter(user=request.user).order_by('-created_at')})
