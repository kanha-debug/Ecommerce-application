from django.urls import path
from . import views
app_name = 'cart'
urlpatterns = [
    path('', views.cart_detail, name='detail'),
    path('add/<int:pk>/', views.cart_add, name='add'),
    path('buy/<int:pk>/', views.buy_now, name='buy_now'),
    path('remove/<int:pk>/', views.cart_remove, name='remove'),
    path('update/<int:pk>/', views.cart_update, name='update'),
    path('clear/', views.cart_clear, name='clear'),
    path('coupon/apply/', views.apply_coupon, name='apply_coupon'),
    path('coupon/remove/', views.remove_coupon, name='remove_coupon'),
]
