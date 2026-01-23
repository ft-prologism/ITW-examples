"""
Order Processing - Complete Solution
"""

import uuid
from typing import Optional

from src.models import Order, OrderStatus
from src.validator import validate_order


_orders_db: dict[str, Order] = {}


class OrderProcessingError(Exception):
    """Raised when order processing fails."""
    pass


def generate_order_id() -> str:
    """Generate a unique order ID."""
    return f"ORD-{uuid.uuid4().hex[:8]}"


def process_order(order: Order) -> Order:
    """Process an order: validate, calculate total, assign ID, and store."""
    # Step 1: Validate
    is_valid, errors = validate_order(order)
    if not is_valid:
        raise OrderProcessingError(f"Validation failed: {', '.join(errors)}")
    
    # Step 2: Generate order ID
    order.order_id = generate_order_id()
    
    # Step 3: Calculate total
    order.total = order.calculate_total()
    
    # Step 4: Update status
    order.status = OrderStatus.PROCESSED
    
    # Step 5: Store
    _orders_db[order.order_id] = order
    
    return order


def get_order(order_id: str) -> Optional[Order]:
    """Retrieve an order by ID."""
    return _orders_db.get(order_id)


def get_orders_by_customer(customer_id: str) -> list[Order]:
    """Get all orders for a customer."""
    return [order for order in _orders_db.values() if order.customer_id == customer_id]


def clear_orders() -> None:
    """Clear all stored orders."""
    _orders_db.clear()
