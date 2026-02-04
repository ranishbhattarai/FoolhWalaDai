from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove_from_cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('mock-payment/<int:order_id>/', views.mock_payment, name='mock_payment'),
    path('payment-success/<int:order_id>/', views.payment_success, name='payment_success'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]