# AI-Assisted Box Selection System

A Django REST API that recommends the most suitable shipping box for an order based on product dimensions, weight, box capacity, and cost.

## GitHub Repository Link

https://github.com/Aadithnidi/Box-Selection-System

---

## Project Overview

This project simulates an e-commerce warehouse box selection system.

When an order is received, the system evaluates all available shipping boxes and recommends the most suitable one by considering:

- Product dimensions
- Product weight
- Box internal dimensions
- Maximum supported weight
- Shipping box cost

If multiple boxes satisfy the requirements, the system recommends the **lowest-cost** valid box.

---

## Features

- Product Management
- Shipping Box Management
- Order Management
- Automatic Box Recommendation
- Product Rotation Support
- Weight Capacity Validation
- Cheapest Box Selection
- REST API using Django REST Framework
- Django Admin Interface
- Unit and API Test Coverage

---

## Tech Stack

- Python 3.12
- Django 6.x
- Django REST Framework
- SQLite
- unittest (Django Test Framework)

---

## Project Structure

```
Box Selection System/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── shipping/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── README.md
├── AI_USAGE.md
└── TEST_OUTPUT.md
```

---

## Database Design

### Product

Stores product information.

Fields:

- Name
- Length
- Width
- Height
- Weight

---

### Box

Stores available shipping boxes.

Fields:

- Name
- Internal Length
- Internal Width
- Internal Height
- Maximum Weight
- Cost

---

### Order

Represents a customer order.

---

### OrderItem

Associates products with an order and stores quantity.

---

## Recommendation Algorithm

The recommendation engine performs the following steps:

1. Calculates the total weight of the order.
2. Iterates through every available shipping box.
3. Rejects boxes that exceed the maximum weight.
4. Checks whether each product fits inside the box.
5. Supports all six possible product orientations.
6. Collects all valid boxes.
7. Selects the lowest-cost valid box.
8. If costs are equal, selects the smallest volume.
9. If still tied, selects alphabetically.

### Time Complexity

```
O(B × P)
```

Where:

- **B** = Number of boxes
- **P** = Number of products in the order

---

## API Endpoint

### Recommend Shipping Box

```
POST /api/recommend/
```

### Request

```json
{
    "items": [
        {
            "product_id": 1,
            "quantity": 2
        },
        {
            "product_id": 2,
            "quantity": 1
        }
    ]
}
```

### Successful Response

```json
{
    "box_name": "Medium Box",
    "cost": "150.00",
    "message": "Suitable box found."
}
```

### Failure Response

```json
{
    "box_name": null,
    "cost": null,
    "message": "No suitable box found."
}
```

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
```

Move into the project directory.

```bash
cd Box Selection System
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Apply database migrations.

```bash
python manage.py migrate
```

Create a superuser (optional).

```bash
python manage.py createsuperuser
```

Start the development server.

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/admin/
```

---

## Running Tests

Execute all unit and API tests.

```bash
python manage.py test
```

---

## Testing Summary

The project includes tests for:

- Product fit validation
- Product rotation
- Weight validation
- Cheapest box selection
- No valid box scenarios
- Successful API responses
- Invalid product requests
- Empty order requests

---

## Design Decisions

- Business logic is separated into `services.py`.
- Django REST Framework serializers handle request validation.
- Views remain lightweight and only coordinate requests.
- Product rotation is supported by checking all unique orientations.
- Decimal fields are used for dimensions, weights, and costs to avoid floating-point precision issues.
- Recommendation logic is independent of the API implementation, improving maintainability and testability.

---

## Future Improvements

Potential enhancements include:

- Full 3D bin-packing algorithm.
- Inventory management integration.
- Multiple warehouse support.
- Shipping provider integration.
- Authentication and authorization.
- PostgreSQL deployment.
- Docker support.
- CI/CD pipeline using GitHub Actions.

---

## Author
Aadith Nidi

