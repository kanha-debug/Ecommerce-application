"""
Run this after migrations to create sample data:
python setup.py
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shopwave.settings')
django.setup()

from django.utils import timezone
from datetime import timedelta
from store.models import Category, Product, Coupon

# Categories
cats = [
    {'name': 'Electronics', 'is_featured': True, 'order': 1},
    {'name': 'Clothing', 'is_featured': True, 'order': 2},
    {'name': 'Home & Living', 'is_featured': True, 'order': 3},
    {'name': 'Books', 'is_featured': True, 'order': 4},
    {'name': 'Sports', 'is_featured': True, 'order': 5},
    {'name': 'Beauty', 'is_featured': True, 'order': 6},
]
for c in cats:
    Category.objects.get_or_create(name=c['name'], defaults=c)
    print(f"Category: {c['name']}")

# Products
elec = Category.objects.get(name='Electronics')
cloth = Category.objects.get(name='Clothing')
home = Category.objects.get(name='Home & Living')
books = Category.objects.get(name='Books')
sports = Category.objects.get(name='Sports')
beauty = Category.objects.get(name='Beauty')

products = [
    {'name': 'Premium Wireless Headphones', 'category': elec, 'price': 89.99, 'original_price': 129.99, 'stock': 50, 'is_featured': True, 'is_new': True, 'description': 'High-quality wireless headphones with 30-hour battery life, active noise cancellation, and premium sound quality.', 'tags': 'audio, wireless, electronics'},
    {'name': 'Minimalist Leather Watch', 'category': elec, 'price': 149.00, 'stock': 30, 'is_featured': True, 'description': 'Elegant minimalist watch with genuine leather strap and Swiss quartz movement.', 'tags': 'watch, accessories, leather'},
    {'name': 'Classic Oxford Shirt', 'category': cloth, 'price': 45.00, 'original_price': 65.00, 'stock': 100, 'is_featured': True, 'is_new': True, 'description': 'Timeless Oxford shirt crafted from 100% premium cotton. Available in multiple colors.', 'tags': 'shirt, cotton, classic'},
    {'name': 'Premium Yoga Mat', 'category': sports, 'price': 55.00, 'stock': 75, 'is_featured': True, 'description': 'Eco-friendly non-slip yoga mat with alignment lines. Extra thick for joint support.', 'tags': 'yoga, fitness, eco'},
    {'name': 'Artisan Coffee Mug', 'category': home, 'price': 28.00, 'stock': 200, 'is_new': True, 'description': 'Hand-thrown ceramic mug with a unique glaze. Each piece is one-of-a-kind, dishwasher safe.', 'tags': 'kitchen, ceramic, handmade'},
    {'name': 'Linen Tote Bag', 'category': cloth, 'price': 35.00, 'original_price': 50.00, 'stock': 60, 'is_new': True, 'description': 'Sustainable natural linen tote bag, perfect for groceries, beach, or everyday use.', 'tags': 'bag, linen, sustainable'},
    {'name': 'Smart LED Desk Lamp', 'category': elec, 'price': 79.00, 'stock': 40, 'is_featured': True, 'description': 'USB-C powered LED lamp with touch controls, 5 brightness levels, and warm/cool light modes.', 'tags': 'lamp, led, smart'},
    {'name': 'Bamboo Cutting Board Set', 'category': home, 'price': 42.00, 'original_price': 58.00, 'stock': 55, 'description': 'Set of 3 eco-friendly bamboo cutting boards in different sizes. Naturally antibacterial.', 'tags': 'kitchen, bamboo, eco'},
    {'name': 'The Art of Cooking', 'category': books, 'price': 34.99, 'original_price': 45.00, 'stock': 120, 'is_featured': True, 'description': 'Master the fundamentals of cooking with this comprehensive guide by award-winning chefs.', 'tags': 'book, cooking, recipe'},
    {'name': 'Hydrating Face Serum', 'category': beauty, 'price': 24.50, 'stock': 85, 'is_new': True, 'description': 'Advanced hydrating serum with hyaluronic acid and vitamin C for radiant, healthy-looking skin.', 'tags': 'beauty, skincare, organic'},
    {'name': 'Mountain Trekking Boots', 'category': sports, 'price': 115.00, 'original_price': 140.00, 'stock': 25, 'description': 'Durable waterproof trekking boots designed for maximum comfort and grip on any terrain.', 'tags': 'shoes, outdoor, mountain'},
    {'name': 'Electric Pour-Over Kettle', 'category': home, 'price': 125.00, 'stock': 15, 'is_featured': True, 'description': 'Precision electric kettle with temperature control and gooseneck spout for the perfect brew.', 'tags': 'coffee, kitchen, electronics'},
    {'name': 'Classic Blue Jeans', 'category': cloth, 'price': 59.90, 'stock': 150, 'description': 'Authentic high-waisted blue jeans with a vintage wash and durable denim construction.', 'tags': 'clothing, denim, jeans'},
]

for p in products:
    obj, created = Product.objects.get_or_create(name=p['name'], defaults=p)
    print(f"{'Created' if created else 'Exists'}: {p['name']}")

# Coupon
Coupon.objects.get_or_create(
    code='WELCOME10',
    defaults={'discount_type': 'pct', 'value': 10, 'min_order': 0, 'valid_until': timezone.now() + timedelta(days=365), 'is_active': True}
)
print("Coupon WELCOME10 ready")
print("\n✅ Sample data created! Visit http://127.0.0.1:8000")
