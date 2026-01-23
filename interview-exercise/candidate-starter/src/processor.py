"""
Order Processing

TODO: Implement order processing functions.

The processor should:
1. Generate a unique order ID
2. Calculate the order total
3. Update the order status
4. Store the order
"""

import uuid
from typing import Optional

from src.models import Order, OrderStatus
from src.validator import validate_order


# In-memory storage for orders
# Key: order_id, Value: Order object
_orders_db: dict[str, Order] = {}


class OrderProcessingError(Exception):
    """Raised when order processing fails."""
    pass


def generate_order_id() -> str:
    """
    Generate a unique order ID.
    
    Returns:
        A unique string ID (e.g., "ORD-abc123")
        
    Hint: You can use uuid.uuid4() to generate unique IDs
    """
    # TODO: Implement this
    # Format: "ORD-" followed by some unique characters
    pass


def process_order(order: Order) -> Order:
    """
    Process an order: validate, calculate total, assign ID, and store.
    
    Args:
        order: The Order to process
        
    Returns:
        The processed Order with order_id, total, and status updated
        
    Raises:
        OrderProcessingError: If validation fails
        
    Example:
        >>> order = Order(customer_id="C1", items=[...], shipping_address=...)
        >>> processed = process_order(order)
        >>> processed.order_id is not None
        True
        >>> processed.status == OrderStatus.PROCESSED
        True
    """
    # TODO: Step 1 - Validate the order
    # If invalid, raise OrderProcessingError with the error messages
    
    # TODO: Step 2 - Generate order ID
    
    # TODO: Step 3 - Calculate total
    
    # TODO: Step 4 - Update status to PROCESSED
    
    # TODO: Step 5 - Store the order
    
    # TODO: Return the processed order
    pass


def get_order(order_id: str) -> Optional[Order]:
    """
    Retrieve an order by ID.
    
    Args:
        order_id: The order ID to look up
        
    Returns:
        The Order if found, None otherwise
    """
    # TODO: Implement this
    pass


def get_orders_by_customer(customer_id: str) -> list[Order]:
    """
    Get all orders for a customer.
    
    Args:
        customer_id: The customer ID to filter by
        
    Returns:
        List of orders for that customer (empty list if none)
    """
    # TODO: Implement this
    pass


def clear_orders() -> None:
    """Clear all stored orders. Useful for testing."""
    _orders_db.clear()
