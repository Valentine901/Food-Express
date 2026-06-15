from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class User(AbstractUser):
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=255)

    phone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{10,15}$',
                message="Enter a valid phone number."
            )
        ]
    )

    is_restaurant_owner = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.last_name


class Transaction(models.Model):

    class PaymentStatus(models.TextChoices):
        PENDING = "Pending"
        SUCCESS = "Success"
        FAILED = "Failed"

    class PaymentMethod(models.TextChoices):
        TRANSFER = "Transfer"
        CARD = "Card"

    method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.TRANSFER
    )

    status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
    )

    order = models.ForeignKey(
        "Order",
        on_delete=models.PROTECT,
        related_name="transactions"
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Transaction {self.id} - {self.total_amount} ({self.status})"



class Restaurant(models.Model):
    name = models.CharField(max_length=50)

    description = models.TextField(
        null=True,
        blank=True
    )
    image = models.ImageField(upload_to="restaurant_images/")

    owner = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    rating = models.FloatField(
        default=0.0,
        validators=[
            MinValueValidator(0.0),
            MaxValueValidator(5.0)
        ]
    )

    def __str__(self):
        return self.name

class Order(models.Model):

    class Status(models.TextChoices):
        PENDING = "Pending"
        DELIVERED = "Delivered"
        CANCELLED = "Cancelled"
        SHIPPED = "Shipped"

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    date = models.DateTimeField(auto_now_add=True)

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.PROTECT,
        related_name="orders"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.user.first_name} ordered"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="order_items")

    food = models.ForeignKey(
        "Food",
        on_delete=models.PROTECT,
        related_name="order_items"
    )

    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"ordered item: {self.food.name}"


class Category(models.Model):
    name = models.CharField(max_length=30, unique=True)

    image = models.ImageField(upload_to="category_images/")
    restaurants = models.ManyToManyField(Restaurant)
    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Food(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="foods"
    )

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="foods"
    )

    name = models.CharField(max_length=100)

    description = models.TextField(
        null=True,
        blank=True
    )

    image = models.ImageField(upload_to="food_images/")

    rating = models.FloatField(
        default=0.0,
        validators=[
            MinValueValidator(0.0),
            MaxValueValidator(5.0)
        ]
    )
    # quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class Cart(models.Model): 
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart belonging to {self.user.email}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items", default=None)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0, validators=[MinValueValidator(1)])

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["cart", "food"],
                name="unique_cart_food",
            )
        ]
    def __str__(self):
        return f"{self.quantity} X {self.food.name}"
