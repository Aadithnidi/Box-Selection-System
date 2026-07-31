from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Order, OrderItem, Product
from .serializers import (
    RecommendationRequestSerializer,
    RecommendationResponseSerializer,
)
from .services import BoxRecommendationService


class RecommendBoxAPIView(APIView):
    """
    Recommend the best shipping box for an order.
    """

    @transaction.atomic
    def post(self, request):

        serializer = RecommendationRequestSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        order = Order.objects.create()

        for item in serializer.validated_data["items"]:

            OrderItem.objects.create(
                order=order,
                product=item["product"],
                quantity=item["quantity"],
                )

        recommended_box = BoxRecommendationService.recommend(order)

        if recommended_box is None:

            response = {
                "box_name": None,
                "cost": None,
                "message": "No suitable box found.",
            }

        else:

            response = {
                "box_name": recommended_box.name,
                "cost": recommended_box.cost,
                "message": "Suitable box found.",
            }

        output = RecommendationResponseSerializer(response)

        return Response(
            output.data,
            status=status.HTTP_200_OK,
        )