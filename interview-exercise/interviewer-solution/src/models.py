"""
Data Models - Complete Solution
"""

from dataclasses import dataclass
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
    """Represents a single item in an order."""
    product_id: str
    quantity: int
    unit_price: float
    
    @property
    def subtotal(self) -> float:
        """Calculate subtotal for this item."""
        return self.quantity * self.unit_price


@dataclass
class ShippingAddress:
    """Shipping address for an order."""
    street: str
    city: str
    postal_code: str
    country: str


@dataclass
class Order:
    """Represents a customer order."""
    customer_id: str
    items: list  # List of OrderItem
    shipping_address: ShippingAddress
    order_id: Optional[str] = None
    status: OrderStatus = OrderStatus.PENDING
    total: float = 0.0
    
    def calculate_total(self) -> float:
        """Calculate the total order amount."""
        return sum(item.subtotal for item in self.items)
