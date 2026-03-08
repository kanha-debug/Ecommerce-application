# ShopWave - Django E-Commerce

A full-featured e-commerce web application built with Django, HTML, CSS, and JavaScript.

## Features
- Product catalog with categories, filtering, and search
- Shopping cart (session-based)
- User registration & login (email-based auth)
- Checkout with address management
- Order tracking
- Product reviews & ratings
- Wishlist
- Coupon/discount codes
- Django Admin panel

## Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create admin user
python manage.py createsuperuser

# 5. Run the server
python manage.py runserver
```

Then open: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin/

## Add Sample Data
1. Go to admin panel
2. Add Categories (mark some as is_featured=True)
3. Add Products (mark some as is_featured=True, is_new=True)
4. Visit the homepage!

## Stack
- Python / Django 4.2
- SQLite (dev) / PostgreSQL (prod)
- HTML5 / CSS3 / Vanilla JavaScript
- Session-based cart
- Django's built-in auth (custom User model)
