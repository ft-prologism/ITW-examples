# Technical Exercise: Order Processing System

## Overview

Build a simple order processing system in Python. This exercise evaluates your ability to:
- Write clean, readable Python code
- Handle data validation
- Work with classes and functions
- Handle errors gracefully
- Write basic tests


## The Challenge

You're building an order processing service. Orders come in, get validated, processed, and stored.

```
Order Input → Validation → Processing → Storage
```

## What You Need to Implement

### Part 1: Data Models (20 min)

Complete the classes in `src/models.py`:
- `OrderItem`: represents a product in an order
- `ShippingAddress`: delivery address
- `Order`: the complete order

### Part 2: Order Validation (25 min)

Complete `src/validator.py`:
- Validate that all required fields are present
- Check that quantities are positive
- Check that prices are positive
- Return clear error messages

### Part 3: Order Processing (25 min)

Complete `src/processor.py`:
- Calculate order totals
- Generate unique order IDs
- Update order status
- Store orders (in-memory dict is fine)

### Part 4: Error Handling (20 min)

- Handle invalid input gracefully
- Use custom exceptions where appropriate
- Never crash on bad data

## Getting Started

1. Look at the test file first: `tests/test_orders.py`
2. Implement the code to make tests pass
3. Run tests often: `python -m pytest tests/ -v`

## Running Tests

```bash
# Install pytest
pip install pytest

# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_orders.py -v
```

## Example Usage

```python
from src.models import Order, OrderItem, ShippingAddress
from src.validator import validate_order
from src.processor import process_order

# Create an order
item = OrderItem(product_id="PROD-001", quantity=2, unit_price=29.99)
address = ShippingAddress(
    street="123 Main St",
    city="Paris",
    postal_code="75001",
    country="France"
)
order = Order(customer_id="CUST-123", items=[item], shipping_address=address)

# Validate
is_valid, errors = validate_order(order)
if not is_valid:
    print(f"Validation errors: {errors}")

# Process
processed_order = process_order(order)
print(f"Order {processed_order.order_id} total: {processed_order.total}")
```

## Evaluation Criteria

- **Code Quality**: Clean, readable, well-organized
- **Correctness**: All tests pass
- **Error Handling**: Graceful handling of edge cases
- **Python Practices**: Good use of language features

## Tips

- Read the tests to understand expected behavior
- Start simple, then refine
- Use type hints where you can
- Ask questions if something is unclear

Good luck!
