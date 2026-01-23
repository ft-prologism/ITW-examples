"""
Data Models for Order Processing

TODO: Complete the classes below.

Each class should:
- Store the required data
- Have a clear __init__ method
- Optionally have a __repr__ for debugging
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class OrderStatus(Enum):
    """Possible order statuses."""
    PENDING = "pending"
    VALIDATED = "validated"
    PROCESSED = "processed"
    FAILED = "failed"


@dataclass
class OrderItem:
    """
    Represents a single item in an order.
    
    Attributes:
        product_id: Unique product identifier (e.g., "PROD-001")
        quantity: Number of items (must be positive)
        unit_price: Price per item (must be positive)
    """
    # TODO: Define the attributes
    # Hint: use the @dataclass decorator - attributes are already started for you
    
    product_id: str
    quantity: int
    unit_price: float
    
    @property
    def subtotal(self) -> float:
        """Calculate subtotal for this item."""
        # TODO: Implement this
        pass


@dataclass
class ShippingAddress:
    """
    Shipping address for an order.
    
    Attributes:
        street: Street address
        city: City name
        postal_code: Postal/ZIP code
        country: Country name
    """
    # TODO: Define the attributes
    
    street: str
    city: str
    postal_code: str
    country: str


@dataclass
class Order:
    """
    Represents a customer order.
    
    Attributes:
        customer_id: Unique customer identifier
        items: List of OrderItem objects
        shipping_address: ShippingAddress object
        order_id: Unique order ID (generated during processing)
        status: Current order status
        total: Total order amount (calculated during processing)
    """
    customer_id: str
    items: list  # List of OrderItem
    shipping_address: ShippingAddress
    
    # These are set during processing
    order_id: Optional[str] = None
    status: OrderStatus = OrderStatus.PENDING
    total: float = 0.0
    
    def calculate_total(self) -> float:
        """
        Calculate the total order amount.
        
        Returns:
            Sum of all item subtotals
        """
        # TODO: Implement this
        # Hint: Use the subtotal property of each OrderItem
        pass
