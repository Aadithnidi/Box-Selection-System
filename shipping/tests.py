from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Box, Order, OrderItem, Product
from .services import BoxRecommendationService


class BoxRecommendationServiceTests(TestCase):

    def setUp(self):
        # Products
        self.laptop = Product.objects.create(
            name="Laptop",
            length=Decimal("30"),
            width=Decimal("20"),
            height=Decimal("5"),
            weight=Decimal("2"),
        )

        self.monitor = Product.objects.create(
            name="Monitor",
            length=Decimal("45"),
            width=Decimal("30"),
            height=Decimal("10"),
            weight=Decimal("5"),
        )

        # Boxes
        self.small_box = Box.objects.create(
            name="Small Box",
            internal_length=Decimal("35"),
            internal_width=Decimal("25"),
            internal_height=Decimal("10"),
            max_weight=Decimal("5"),
            cost=Decimal("100"),
        )

        self.medium_box = Box.objects.create(
            name="Medium Box",
            internal_length=Decimal("50"),
            internal_width=Decimal("40"),
            internal_height=Decimal("20"),
            max_weight=Decimal("10"),
            cost=Decimal("150"),
        )

        self.large_box = Box.objects.create(
            name="Large Box",
            internal_length=Decimal("60"),
            internal_width=Decimal("50"),
            internal_height=Decimal("30"),
            max_weight=Decimal("25"),
            cost=Decimal("250"),
        )

    def create_order(self, product, quantity):
        """
        Helper method to reduce duplicate code.
        """
        order = Order.objects.create()

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
        )

        return order

    def test_product_fits_box(self):
        self.assertTrue(
            BoxRecommendationService.fits_in_box(
                self.laptop,
                self.small_box,
            )
        )

    def test_product_does_not_fit_box(self):
        self.assertFalse(
            BoxRecommendationService.fits_in_box(
                self.monitor,
                self.small_box,
            )
        )

    def test_recommend_cheapest_valid_box(self):
        order = self.create_order(self.laptop, 1)

        recommended = BoxRecommendationService.recommend(order)

        self.assertEqual(
            recommended,
            self.small_box,
        )

    def test_recommend_larger_box_when_needed(self):
        order = self.create_order(self.monitor, 1)

        recommended = BoxRecommendationService.recommend(order)

        self.assertEqual(
            recommended,
            self.medium_box,
        )

    def test_no_box_available_due_to_weight(self):
        order = self.create_order(self.laptop, 20)

        recommended = BoxRecommendationService.recommend(order)

        self.assertIsNone(recommended)

    def test_no_box_available_due_to_size(self):

        giant = Product.objects.create(
            name="Industrial Machine",
            length=Decimal("200"),
            width=Decimal("200"),
            height=Decimal("200"),
            weight=Decimal("10"),
        )

        order = self.create_order(giant, 1)

        recommended = BoxRecommendationService.recommend(order)

        self.assertIsNone(recommended)

class RecommendationAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.product = Product.objects.create(
            name="Laptop",
            length=Decimal("30"),
            width=Decimal("20"),
            height=Decimal("5"),
            weight=Decimal("2"),
        )

        self.box = Box.objects.create(
            name="Small Box",
            internal_length=Decimal("35"),
            internal_width=Decimal("25"),
            internal_height=Decimal("10"),
            max_weight=Decimal("5"),
            cost=Decimal("100"),
        )

        self.url = reverse("recommend-box")

    def test_successful_recommendation(self):

        payload = {
            "items": [
                {
                    "product_id": self.product.id,
                    "quantity": 1,
                }
            ]
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["box_name"],
            "Small Box",
        )

    def test_empty_order(self):

        payload = {
            "items": []
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            400,
        )

    def test_invalid_product(self):

        payload = {
            "items": [
                {
                    "product_id": 999,
                    "quantity": 1,
                }
            ]
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            400,
        )