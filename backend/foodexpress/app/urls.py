from django.urls import path 
from .views import FoodListView, CategoryListView, RestaurantListView, FoodDetailView, CreateOrderView, OrderListView, CartItemView

urlpatterns = [
    path("foods/", FoodListView.as_view(), name="food_list"),
    path("food/<int:pk>/", FoodDetailView.as_view(), name="single-food"),
    path("categories/", CategoryListView.as_view(), name="category-list"),
    path("restaurants/", RestaurantListView.as_view(), name="restaurant-list"),
    path("orders/create/", CreateOrderView.as_view(), name="create_order"),
    path("orders/", OrderListView.as_view(), name="order_list"),
    path("cart_item/", CartItemView.as_view(), name="cart-item"),
    path("cart_item/<int:item_id>/", CartItemView.as_view(), name="detail"),
]