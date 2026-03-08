import uuid
from django.db import models
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['order','name']
    def save(self,*a,**k):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*a,**k)
    @property
    def image_url(self):
        if self.image: return self.image.url
        img_map = {
            'Electronics': 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=600&fit=crop',
            'Clothing': 'https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?w=600&fit=crop',
            'Home & Living': 'https://images.unsplash.com/photo-1484101403633-562f891dc89a?w=600&fit=crop',
            'Books': 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=600&fit=crop',
            'Sports': 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=600&fit=crop',
            'Beauty': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=600&fit=crop'
        }
        return img_map.get(self.name, 'https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=600&fit=crop')
    @property
    def image_url(self):
        if self.image: return self.image.url
        img_map = {
            'Electronics': 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=800&q=80',
            'Clothing': 'https://images.unsplash.com/photo-1445205170230-053b830c6039?w=800&q=80',
            'Home & Living': 'https://images.unsplash.com/photo-1484101403633-562f891dc89a?w=800&q=80',
            'Books': 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=800&q=80',
            'Sports': 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=800&q=80',
            'Beauty': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=800&q=80'
        }
        return img_map.get(self.name, 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=80')
    def __str__(self): return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    name = models.CharField(max_length=500)
    slug = models.SlugField(unique=True, blank=True, max_length=500)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    image2 = models.ImageField(upload_to='products/', blank=True, null=True)
    image3 = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_new = models.BooleanField(default=False)
    is_bestseller = models.BooleanField(default=False)
    sku = models.CharField(max_length=100, unique=True, blank=True)
    tags = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['-created_at']
    def save(self,*a,**k):
        if not self.slug: self.slug = slugify(self.name)
        if not self.sku: self.sku = str(uuid.uuid4())[:8].upper()
        super().save(*a,**k)
    @property
    def discount_pct(self):
        if self.original_price and self.original_price > self.price:
            return int((1 - self.price/self.original_price)*100)
        return 0
    @property
    def avg_rating(self):
        from django.db.models import Avg
        r = self.reviews.filter(approved=True)
        return round(r.aggregate(Avg('rating'))['rating__avg'],1) if r.exists() else 0
    @property
    def review_count(self): return self.reviews.filter(approved=True).count()
    @property
    def in_stock(self): return self.stock > 0
    @property
    def tag_list(self): return [t.strip() for t in self.tags.split(',') if t.strip()]
    @property
    def image_url(self):
        if self.image: return self.image.url
        img_map = {
            'Classic Blue Jeans': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600&fit=crop',
            'Electric Pour-Over Kettle': 'https://images.unsplash.com/photo-1594914141274-78328ccb39f7?w=600&fit=crop',
            'Mountain Trekking Boots': 'https://images.unsplash.com/photo-1520639889456-20d4323e66b9?w=600&fit=crop',
            'Hydrating Face Serum': 'https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600&fit=crop',
            'The Art of Cooking': 'https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=600&fit=crop',
            'Bamboo Cutting Board Set': 'https://images.unsplash.com/photo-1584263347416-85a696b4eda7?w=600&fit=crop',
            'Smart LED Desk Lamp': 'https://images.unsplash.com/photo-1534073828943-f801091bb18c?w=600&fit=crop',
            'Linen Tote Bag': 'https://images.unsplash.com/photo-1544816155-12df9643f363?w=600&fit=crop',
            'Artisan Coffee Mug': 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=600&fit=crop',
            'Premium Yoga Mat': 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=600&fit=crop',
            'Classic Oxford Shirt': 'https://images.unsplash.com/photo-1598033129183-c4f50c717658?w=600&fit=crop',
            'Premium Wireless Headphones': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&fit=crop'
        }
        return img_map.get(self.name, 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&fit=crop')
    def __str__(self): return self.name

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    title = models.CharField(max_length=200, blank=True)
    body = models.TextField()
    approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('product','user')
        ordering = ['-created_at']
    def __str__(self): return f'{self.user.email} - {self.product.name}'

class Coupon(models.Model):
    TYPES = [('pct','Percentage'),('fixed','Fixed')]
    code = models.CharField(max_length=50, unique=True)
    discount_type = models.CharField(max_length=10, choices=TYPES, default='pct')
    value = models.DecimalField(max_digits=8, decimal_places=2)
    min_order = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valid_until = models.DateTimeField()
    max_uses = models.PositiveIntegerField(null=True, blank=True)
    used_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.code
    def is_valid_for(self, total):
        from django.utils import timezone
        if not self.is_active: return False,'Coupon inactive.'
        if timezone.now() > self.valid_until: return False,'Coupon expired.'
        if self.max_uses and self.used_count >= self.max_uses: return False,'Usage limit reached.'
        if float(total) < float(self.min_order): return False,f'Min order ₹{self.min_order} required.'
        return True,'Valid'
    def calc_discount(self, total):
        if self.discount_type == 'pct': return round(float(total)*float(self.value)/100, 2)
        return min(float(self.value), float(total))

class Wishlist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    products = models.ManyToManyField(Product, blank=True)
    def __str__(self): return f'Wishlist: {self.user.email}'
