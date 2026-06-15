from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Food, Category, Transaction, Restaurant, Order, OrderItem, Profile, CartItem, Cart

# Register your models here.
admin.site.register(User, UserAdmin)
admin.site.register(Category)
admin.site.register(Food)
admin.site.register(Profile)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Transaction)
admin.site.register(Restaurant)
admin.site.register(CartItem)
admin.site.register(Cart)