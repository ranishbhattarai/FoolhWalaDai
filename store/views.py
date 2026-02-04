from django.shortcuts import redirect, render
from .models import OrderItem, product,Order
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .utils import get_available_delivery_dates
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count
from datetime import datetime, timedelta
# Create your views here.
def add_to_cart(request, product_id):
    # Prevent admin/staff from adding to cart - silently redirect
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('home')
    
    cart=request.session.get('cart', {})
    product_id_str = str(product_id)
    cart[product_id_str]=cart.get(product_id_str,0)+1
    request.session['cart']=cart
    return redirect('home')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        del cart[product_id_str]
    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    # Prevent admin/staff from viewing cart - silently redirect without message
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('home')
    
    cart=request.session.get('cart', {})
    cart_items=[]
    grand_total=0
    for product_id_str, quantity in cart.items():
        try:
            prod=product.objects.get(id=int(product_id_str))
            total_price=prod.price * quantity
            grand_total+=total_price
            cart_items.append({'product': prod, 'quantity': quantity, 'total_price': total_price})
        except (product.DoesNotExist, ValueError):
            continue
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'grand_total': grand_total})

def home(request):
    products = product.objects.all()
    return render(request, 'store/home.html', {'products': products})

@staff_member_required
def admin_dashboard(request):
    # Get statistics
    total_orders = Order.objects.count()
    total_revenue = Order.objects.aggregate(total=Sum('total_price'))['total'] or 0
    total_products = product.objects.count()
    
    # Recent orders (last 10)
    recent_orders = Order.objects.select_related('user').prefetch_related('orderitem_set__product').order_by('-created_at')[:10]
    
    # Orders today
    today = datetime.now().date()
    orders_today = Order.objects.filter(created_at__date=today).count()
    revenue_today = Order.objects.filter(created_at__date=today).aggregate(total=Sum('total_price'))['total'] or 0
    
    # Best selling products
    best_sellers = OrderItem.objects.values('product__name').annotate(
        total_quantity=Sum('quantity'),
        total_revenue=Sum('product__price')
    ).order_by('-total_quantity')[:5]
    
    context = {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'total_products': total_products,
        'recent_orders': recent_orders,
        'orders_today': orders_today,
        'revenue_today': revenue_today,
        'best_sellers': best_sellers,
    }
    return render(request, 'store/admin_dashboard.html', context)

@login_required(login_url='login')
def checkout(request):
    # Prevent admin/staff from checking out
    if request.user.is_staff:
        messages.warning(request, 'Admin users cannot checkout. Access the Admin Dashboard instead.')
        return redirect('home')
    
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')

    cart_items = []
    grand_total = 0
    for product_id_str, quantity in cart.items():
        try:
            prod = product.objects.get(id=int(product_id_str))
            total_price = prod.price * quantity
            grand_total += total_price
            cart_items.append({'product': prod, 'quantity': quantity, 'total_price': total_price})
        except (product.DoesNotExist, ValueError):
            continue

    # Get available delivery dates based on cut-off time
    delivery_dates = get_available_delivery_dates()
    
    if request.method == 'POST':
        full_name = request.POST['full_name']
        address = request.POST['address']
        phone = request.POST.get('phone', '')
        delivery_date = request.POST.get('delivery_date')
        payment_method = request.POST.get('payment_method', 'cod')

        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            address=address,
            phone=phone,
            total_price=grand_total,
            payment_method=payment_method,
            payment_status='pending'
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity']
            )

        request.session['cart'] = {}
        
        # If mock payment, redirect to payment gateway
        if payment_method == 'mock':
            return redirect('mock_payment', order_id=order.id)
        else:
            # COD - show success page immediately
            return render(request, 'store/checkout_success.html', {'order': order})

    return render(request, 'store/checkout.html', {
        'cart_items': cart_items, 
        'grand_total': grand_total,
        'delivery_dates': delivery_dates
    })

def mock_payment(request, order_id):
    """Mock payment gateway page"""
    try:
        order = Order.objects.get(id=order_id, user=request.user)
    except Order.DoesNotExist:
        return redirect('home')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'confirm':
            # Mark order as paid
            order.payment_status = 'completed'
            order.save()
            return redirect('payment_success', order_id=order.id)
        elif action == 'cancel':
            # Delete the order if cancelled
            order.delete()
            messages.info(request, 'Payment cancelled. Order has been removed.')
            return redirect('home')
    
    return render(request, 'store/mock_payment.html', {'order': order})

@login_required(login_url='login')
def payment_success(request, order_id):
    """Payment success confirmation page"""
    try:
        order = Order.objects.get(id=order_id, user=request.user)
    except Order.DoesNotExist:
        return redirect('home')
    
    return render(request, 'store/checkout_success.html', {'order': order})