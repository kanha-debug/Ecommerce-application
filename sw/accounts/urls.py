from django.urls import path
from . import views
app_name = 'accounts'
urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('addresses/', views.addresses_view, name='addresses'),
    path('addresses/add/', views.address_add_view, name='address_add'),
    path('addresses/<int:pk>/delete/', views.address_delete_view, name='address_delete'),
    path('orders/', views.orders_view, name='orders'),
]
