# 🌹 FoolhWalaDai - Flower Ecommerce Shop

A modern Django-based flower ecommerce platform with smart delivery logistics, admin dashboard, and mock payment integration.

## ✨ Features

### 🛍️ Shopping Experience
- **Product Browsing**: Beautiful product grid with descriptions and pricing
- **Shopping Cart**: Session-based cart management with real-time updates
- **Add/Remove Items**: Easy cart item management
- **Cart Count Badge**: Visual indicator of items in cart

### 🚚 Smart Delivery System
- **1:00 PM Cut-off Logic**: Orders placed after 1 PM deliver from day after tomorrow
- **Sunday Exclusion**: No deliveries on Sundays
- **Available Delivery Dates**: 5 future dates for customer selection
- **Delivery Information Display**: Clear delivery timeline on checkout

### 💳 Payment Options
- **Cash on Delivery (COD)**: Pay when flowers are delivered
- **Mock Payment Gateway**: Test payment processing system
  - Simulates payment confirmation
  - Test card details provided (This card number is hardcoded for mock testing only and does not process real transactions.)
  - Payment status tracking

### 👤 User Authentication
- **User Registration**: Create new customer accounts
- **Login/Logout**: Secure authentication system
- **Profile Management**: Track order information
- **Admin Restrictions**: Prevent admin users from shopping

### 📊 Admin Dashboard
- **Order Statistics**: 
  - Total orders count
  - Total revenue calculation
  - Today's orders and revenue
  - Best-selling products
- **Recent Orders Table**: Last 10 orders with payment status
- **Order Management**: View all customer orders
- **Payment Tracking**: Track payment method and status

### 🔒 Security Features
- **Custom User Model**: Enhanced authentication
- **Staff Restrictions**: Admin users cannot access shopping features
- **Session-based Cart**: Secure shopping cart storage
- **CSRF Protection**: Django's built-in CSRF middleware
- **SQL Injection Prevention**: Django ORM protection

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
cd /Users/ranishbhattarai/Desktop/ecommerce
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser (admin account)**
```bash
python manage.py createsuperuser
```

6. **Start development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Shop: http://localhost:8000/
- Admin: http://localhost:8000/admin/
- Login: http://localhost:8000/accounts/login/
- Register: http://localhost:8000/accounts/register/

## 📁 Project Structure

```
ecommerce/
├── accounts/                      # User authentication
│   ├── models.py                 # CustomUser model
│   ├── views.py                  # Login, Register, Logout views
│   ├── urls.py                   # Auth URL routing
│   └── migrations/               # Database migrations
│
├── store/                         # Main shop application
│   ├── models.py                 # Product, Order, OrderItem models
│   ├── views.py                  # Shopping, checkout, payment views
│   ├── urls.py                   # Store URL routing
│   ├── utils.py                  # Delivery date calculation
│   ├── context_processors.py     # Global context data
│   ├── admin.py                  # Django admin configuration
│   └── migrations/               # Database migrations
│
├── core/                         # Django project settings
│   ├── settings.py              # Project configuration
│   ├── urls.py                  # Main URL configuration
│   ├── wsgi.py                  # WSGI application
│   └── asgi.py                  # ASGI application
│
├── templates/                    # HTML templates
│   ├── base.html                # Master template with navbar
│   ├── accounts/
│   │   ├── login.html           # Login page
│   │   └── register.html        # Registration page
│   └── store/
│       ├── home.html            # Product listing
│       ├── cart.html            # Shopping cart
│       ├── checkout.html        # Checkout form
│       ├── checkout_success.html # Order confirmation
│       ├── mock_payment.html    # Payment gateway
│       └── admin_dashboard.html # Admin panel
│
├── db.sqlite3                   # SQLite database
├── manage.py                    # Django management script
└── requirements.txt             # Python dependencies
```

## 🗄️ Database Models

### CustomUser
- Extends Django's AbstractUser
- Supports email, username, password authentication

### Product
- `name`: Product name
- `image`: Product image
- `description`: Product description
- `price`: Product price (Decimal)

### Order
- `user`: Foreign key to CustomUser
- `full_name`: Delivery name
- `address`: Delivery address
- `phone`: Contact number
- `total_price`: Order total
- `payment_method`: COD or Mock Payment
- `payment_status`: Pending/Completed/Failed
- `created_at`: Order timestamp

### OrderItem
- `order`: Foreign key to Order
- `product`: Foreign key to Product
- `quantity`: Item quantity

## 🔗 URL Routing

### Store URLs (/)
- `/` - Homepage with products
- `/add_to_cart/<id>/` - Add product to cart
- `/remove_from_cart/<id>/` - Remove from cart
- `/cart/` - View shopping cart
- `/checkout/` - Checkout form
- `/mock-payment/<order_id>/` - Payment gateway
- `/payment-success/<order_id>/` - Order confirmation
- `/admin-dashboard/` - Admin statistics (Staff only)

### Account URLs (/accounts/)
- `/accounts/login/` - User login
- `/accounts/register/` - User registration
- `/accounts/logout/` - User logout

## 💳 Payment Integration

### Cash on Delivery (COD)
- Default payment method
- Payment marked as "Pending" until delivery
- Order confirmed immediately

### Mock Payment
- Test payment gateway
- Test card: 4111 1111 1111 1111
- Confirms/cancels orders
- Updates payment status to "Completed" on success

## 🎨 UI/UX Features

- **Responsive Design**: Mobile-first with Tailwind CSS
- **Modern Colors**: Rose/Pink gradient theme
- **Professional Typography**: Playfair Display (serif) + Poppins (sans-serif)
- **Smooth Animations**: Hover effects and transitions
- **Accessibility**: Semantic HTML and proper ARIA labels

## 📊 Admin Features

- **Dashboard Access**: `/admin-dashboard/` (Staff only)
- **Statistics Cards**: Orders, Revenue, Today's data
- **Recent Orders Table**: Last 10 orders with payment info
- **Best Sellers**: Top 5 products by quantity
- **Order Details**: Customer info, payment method, status
- **Django Admin**: `/admin/` for full model management

## 🛡️ Security Features

- **Custom Authentication**: CustomUser model prevents conflicts
- **CSRF Protection**: Token-based form validation
- **Session Security**: Encrypted session storage
- **Admin Restrictions**: Non-shopping modes for staff
- **Input Validation**: Django forms and model validation
- **SQL Safety**: ORM protection against SQL injection

## 🧪 Testing

### Test Login
- **Username**: admin
- **Password**: (set during superuser creation)

### Test Payment
- Use "Mock Payment" option during checkout
- Confirm payment on the mock gateway
- Order will show as "Completed"

### Test COD
- Use "Cash on Delivery" option
- Order shows immediately with "Pending" status
- Admin can track payment status

## 📝 Configuration

### Settings (core/settings.py)
```python
AUTH_USER_MODEL = 'accounts.CustomUser'
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
PAYMENT_METHODS = [('cod', 'Cash on Delivery'), ('mock', 'Mock Payment')]
```

### Delivery Logic (store/utils.py)
- Cut-off time: 13:00 (1:00 PM)
- Delivery days: Monday - Saturday
- Available dates: Next 5 business days
- Sunday exclusion: Always skipped

## 🚀 Deployment Notes

For production deployment:
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS` with your domain
3. Use environment variables for sensitive data
4. Set up proper database (PostgreSQL recommended)
5. Configure static and media files storage
6. Set up SSL/HTTPS
7. Use a production WSGI server (Gunicorn)

## 📦 Dependencies

- **Django 4.2.9**: Web framework
- **Pillow 10.1.0**: Image processing
- **python-decouple 3.8**: Environment configuration
- **Tailwind CSS**: Styling (CDN)
- **Google Fonts**: Typography

## 🤝 Contributing

To add new features:
1. Create a feature branch
2. Make changes
3. Run migrations if model changes
4. Test thoroughly
5. Submit pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues or questions:
- Check the documentation
- Review Django docs: https://docs.djangoproject.com
- Check project structure above

## 🎯 Future Enhancements

- [ ] Payment gateway integration (Stripe, Khalti)
- [ ] Order tracking with real-time updates
- [ ] Email notifications for orders
- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Inventory management
- [ ] Discount codes and promotions
- [ ] Multi-language support
- [ ] Analytics dashboard
- [ ] SMS notifications

## 🌍 Localization

- **Currency**: Nepali Rupees (₨)
- **Language**: English
- **Timezone**: Nepal Standard Time

---

**Made with ❤️ for flower lovers**
