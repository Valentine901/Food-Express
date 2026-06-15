from rest_framework import status 
from rest_framework.response import Response 
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import get_object_or_404
from .serializers import RegisterSerializer, CustomTokenObtainPairSerializer, FoodListSerializer, CategorySerializer, RestaurantSerializer, OrderSerializer,  OrderListSerializer, CartItemSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import Food, Category, Restaurant, Order, CartItem, Cart


class CartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # create a cart if no existing one
        user_cart, created = Cart.objects.get_or_create(user=request.user)

        # filter cartitem by owner
        items = CartItem.objects.filter(cart=user_cart)
        # bundle the json and send to my client
        serializer = CartItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        # get posted request from client
        serializer = CartItemSerializer(data=request.data)

        # if they sent all the fields
        if serializer.is_valid():
            # validate them one after another
            food_instance = serializer.validated_data["food"]
            quantity = serializer.validated_data.get("quantity")


            cart, _ = Cart.objects.get_or_create(user=request.user) 
            
            cart_item, item_created = CartItem.objects.get_or_create(
                cart=cart,
                food=food_instance,
                defaults={"quantity":quantity}
            )
            
            if not item_created:
                cart_item.quantity += quantity #type:ignore
                cart_item.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, item_id):
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)

        serializer = CartItemSerializer(cart_item, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, item_id):
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        cart_item.delete()
        return Response({"message":"Item completely deleted"}, status=status.HTTP_204_NO_CONTENT)
            

class OrderListView(APIView):
    # allow only the owner which is the authenticated user to see their orders
    permission_classes = [IsAuthenticated]
    def get(self, request):
        queryset = Order.objects.filter(user=request.user)
        serializer = OrderListSerializer(queryset, many=True,  context={"request":request})
        return Response(serializer.data, status=status.HTTP_200_OK)

class CreateOrderView(APIView):
    # allow only logged in users
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = OrderSerializer(data=request.data, context={"request":request})

        if serializer.is_valid():
            order_instance = serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RestaurantListView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        queryset = Restaurant.objects.all()
        serializer = RestaurantSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CategoryListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        queryset = Category.objects.all()
        serializer = CategorySerializer(queryset, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)
        
    
class FoodListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        queryset = Food.objects.filter(is_available=True)

        restaurant_id = request.query_params.get("restaurant_id")

        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)

        category_id = request.query_params.get("category_id")

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        serializer = FoodListSerializer(queryset, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class FoodDetailView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, pk):
        # try:
        #     food = Food.objects.get(id=pk)
        #     serializer = FoodListSerializer(food, many=False)
        #     return Response(serializer.data, status=status.HTTP_200_OK)
        # except Food.DoesNotExist:
        #     return Response({"error":"Food not food"}, status=status.HTTP_404_NOT_FOUND)
            
        food_item = get_object_or_404(Food, id=pk)
        serializer = FoodListSerializer(food_item, many=False)
        return Response(serializer.data, status=status.HTTP_200_OK)

# authentication section 
class CustomTokenObtainPairView(TokenObtainPairView):
    # Swap out the default token serializer with our customized class
    serializer_class = CustomTokenObtainPairSerializer

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)