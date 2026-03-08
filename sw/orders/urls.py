from django.urls import path
from . import views
app_name = 'orders'
urlpatterns = [
    path('checkout/', views.checkout_view, name='checkout'),
    path('payment/<str:order_number>/', views.payment_gateway, name='payment_gateway'),
    path('success/<str:order_number>/', views.order_success, name='success'),
    path('<str:order_number>/', views.order_detail, name='detail'),
    path('<str:order_number>/cancel/', views.order_cancel, name='cancel'),
]
