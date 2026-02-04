def cart_count(request):
    """
    Context processor to make cart count available in all templates
    """
    cart = request.session.get('cart', {})
    total_items = sum(cart.values())
    return {'cart_count': total_items}
