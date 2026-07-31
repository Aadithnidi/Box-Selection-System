from rest_framework import serializers

from .models import Box, Order, OrderItem, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "length",
            "width",
            "height",
            "weight",
        ]


class BoxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Box
        fields = "__all__"


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            "product",
            "quantity",
        ]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Order
        fields = [
            "id",
            "created_at",
            "items",
        ]

class RecommendationItemSerializer(serializers.Serializer):
    product_id = serializers.PrimaryKeyRelatedField(
    queryset=Product.objects.all(),
    source="product",
)
    quantity = serializers.IntegerField(min_value=1)


class RecommendationRequestSerializer(serializers.Serializer):
    items = RecommendationItemSerializer(many=True)

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError(
                "Order must contain at least one product."
            )
        return value

class RecommendationResponseSerializer(serializers.Serializer):
    box_name = serializers.CharField(allow_null=True)
    cost = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        allow_null=True,
    )
    message = serializers.CharField()