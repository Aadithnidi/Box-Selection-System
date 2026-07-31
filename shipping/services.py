from itertools import permutations

from .models import Box


class BoxRecommendationService:
    """
    Service responsible for recommending the most suitable
    shipping box for an order.
    """

    @staticmethod
    def get_all_orientations(length, width, height):
        """
        Return all unique orientations of a product.
        """
        return set(permutations((length, width, height)))

    @staticmethod
    def fits_in_box(product, box):
        """
        Check whether a product fits inside a box,
        considering all possible orientations.
        """
        return any(
            l <= box.internal_length
            and w <= box.internal_width
            and h <= box.internal_height
            for l, w, h in BoxRecommendationService.get_all_orientations(
                product.length,
                product.width,
                product.height,
            )
        )

    @staticmethod
    def calculate_total_weight(items):
        """
        Calculate the total weight of all products in the order.
        """
        return sum(
            item.product.weight * item.quantity
            for item in items
        )

    @staticmethod
    def recommend(order):
        """
        Recommend the cheapest valid box for the given order.

        Selection priority:
        1. Lowest cost
        2. Smallest internal volume
        3. Alphabetical box name
        """

        # Fetch all order items and related products in one query
        items = list(
            order.items.select_related("product")
        )

        total_weight = BoxRecommendationService.calculate_total_weight(items)

        valid_boxes = []

        for box in Box.objects.all():

            # Skip boxes that cannot support the total weight
            if total_weight > box.max_weight:
                continue

            # Check if every product fits inside the box
            if all(
                BoxRecommendationService.fits_in_box(
                    item.product,
                    box,
                )
                for item in items
            ):

                valid_boxes.append(
                    {
                        "box": box,
                        "volume": box.volume,
                    }
                )

        # No suitable box found
        if not valid_boxes:
            return None

        # Sort by:
        # 1. Lowest cost
        # 2. Smallest volume
        # 3. Alphabetical name
        valid_boxes.sort(
            key=lambda candidate: (
                candidate["box"].cost,
                candidate["volume"],
                candidate["box"].name,
            )
        )

        return valid_boxes[0]["box"]