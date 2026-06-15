from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.core.validators import MinLengthValidator
from .models import User, Food, Category, Restaurant, Order, OrderItem, CartItem, Cart 


class FoodRestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ("id", "name", "image")

class UserRestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "first_name", "last_name")

class FoodDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Food 
        fields = ("id", "name", "price", "image")

class OrderItemSerializer(serializers.ModelSerializer):
    food = FoodDetailSerializer(read_only=True)
    food_id = serializers.IntegerField(write_only=True)
    class Meta:
        model = OrderItem
        fields = ("id", "food", "food_id", "quantity",)

class OrderListSerializer(serializers.ModelSerializer):
    user = UserRestaurantSerializer(read_only=True)
    restaurant = FoodRestaurantSerializer(read_only=True)
    class Meta:
        model = Order 
        fields = ("id", "total_price", "date", "user", "restaurant", "status")


class OrderSerializer(serializers.ModelSerializer):
    user =  UserRestaurantSerializer(read_only=True)
    restaurant = FoodRestaurantSerializer(read_only=True)
    order_items = OrderItemSerializer(many=True)
    # This allow the client to send only integer for the primary key
    restaurant_id = serializers.PrimaryKeyRelatedField(
        queryset=Restaurant.objects.all(),
        source='restaurant',
        write_only=True
    )

    class Meta:
        model = Order 
        fields = ("id", "date", "total_price", "restaurant", "status", "restaurant_id", "user", "order_items")
        read_only_fields = ["status", "user"]
    
    def create(self, validated_data):
        # get logged in user from context
        user = self.context["request"].user
        items_data = validated_data.pop("order_items")
        restaurant = validated_data.pop("restaurant")

        order = Order.objects.create(
            user=user,
            total_price=validated_data["total_price"],
            restaurant=restaurant,
            status=validated_data.get("status", "Pending")
        )

        for item_data in items_data:
            # {id: 1, name:"burger", price:260}
            food_id = item_data.pop("food_id")
            food_instance = Food.objects.get(id=food_id)

            OrderItem.objects.create(
                order=order,
                food=food_instance,
                **item_data
            )
        
        return order 


class CategorySerializer(serializers.ModelSerializer):
    restaurants = FoodRestaurantSerializer(read_only=True, many=True)
    class Meta:
        model = Category 
        fields = ("id", "name", "image", "restaurants")

class FoodCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category 
        fields = ("id", "name", "image")

class FoodListSerializer(serializers.ModelSerializer):
    category = FoodCategorySerializer(read_only=True)
    restaurant = FoodRestaurantSerializer(read_only=True)
    price = serializers.CharField()
    class Meta:
        model = Food 
        fields = ("id", "name", "price", "rating", "image","restaurant", "description", "category", "is_available")

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[MinLengthValidator(6)])
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User 
        fields = ("first_name", "last_name","email", "phone", "address", "password", "confirm_password")
        extra_kwargs = {
            "first_name": {"required": True},
            "last_name": {"required": True},
            "email": {"required": True},
            "phone": {"required": True},
        }

    def validate(self, attrs):
        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError({"password": "Password do not match."})
        return attrs
    

    def create(self, validate_data):
        self.validated_data.pop("confirm_password")
        user = User.objects.create_user(
            username=validate_data["email"],
            email=validate_data["email"],
            first_name=validate_data["first_name"],
            last_name=validate_data["last_name"],
            phone=validate_data["phone"],
            address=validate_data["address"]

        )

        user.set_password(validate_data["password"])
        user.save()
        return user
    
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["name"] = user.first_name
        return token
    # check user
    def validate(self, attrs):
        # running standard credentials validation
        data = super().validate(attrs)
        # extract user meta data from the validated db
        user = self.user 

        data["user"]  = { # type: ignore
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,#type:ignore
            "email": user.email,#type:ignore
            "phone": user.phone, #type:ignore
            "is_restaurant_owner": user.is_restaurant_owner, #type:ignore
            "is_staff": user.is_staff,#type:ignore
            "address":user.address #type:ignore
        }

        return data


class RestaurantSerializer(serializers.ModelSerializer):
    owner = UserRestaurantSerializer(read_only=True)
    class Meta:
        model = Restaurant 
        fields = ("id", "name", "description", "rating", "image", "owner")


class FoodMinimalSerializer(serializers.ModelSerializer):
    restaurant_name = serializers.CharField(source="restaurant.name", read_only=True)
    class Meta:
        model = Food
        fields = ("id", "name", "price", "image", "restaurant_name")


class CartItemSerializer(serializers.ModelSerializer):
    food = FoodMinimalSerializer(read_only=True)
    food_id = serializers.PrimaryKeyRelatedField(
        queryset=Food.objects.filter(is_available=True),
        write_only=True,
        source="food"
    )

    class Meta:
        model = CartItem
        fields = ["id", "food", "food_id", "quantity"]

    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError("Quantity cannot be less than 1.")
        return value
    