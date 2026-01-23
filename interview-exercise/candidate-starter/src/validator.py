"""
Order Validation

TODO: Implement validation functions.

Validation rules:
- customer_id: required, non-empty string
- items: required, at least one item
- Each item must have:
  - product_id: required, non-empty string
  - quantity: required, must be > 0
  - unit_price: required, must be > 0
- shipping_address: required, all fields must be non-empty
"""

from src.models import Order, OrderItem, ShippingAddress


def validate_order(order: Order) -> tuple[bool, list[str]]:
    """
    Validate an order.
    
    Args:
        order: The Order object to validate
        
    Returns:
        Tuple of (is_valid, list_of_error_messages)
        
    Example:
        >>> order = Order(customer_id="", items=[], shipping_address=None)
        >>> is_valid, errors = validate_order(order)
        >>> is_valid
        False
        >>> "customer_id is required" in errors
        True
    """
    errors = []
    
    # TODO: Validate customer_id
    # - Must not be None or empty string
    
    # TODO: Validate items
    # - Must have at least one item
    # - Each item must be valid (use validate_item helper)
    
    # TODO: Validate shipping_address
    # - Must not be None
    # - All fields must be non-empty (use validate_address helper)
    
    is_valid = len(errors) == 0
    return is_valid, errors


def validate_item(item: OrderItem, index: int) -> list[str]:
    """
    Validate a single order item.
    
    Args:
        item: The OrderItem to validate
        index: The item's position in the order (for error messages)
        
    Returns:
        List of error messages (empty if valid)
        
    Example:
        >>> item = OrderItem(product_id="", quantity=-1, unit_price=0)
        >>> errors = validate_item(item, 0)
        >>> len(errors) > 0
        True
    """
    errors = []
    
    # TODO: Validate product_id (non-empty)
    
    # TODO: Validate quantity (must be > 0)
    
    # TODO: Validate unit_price (must be > 0)
    
    return errors


def validate_address(address: ShippingAddress) -> list[str]:
    """
    Validate a shipping address.
    
    Args:
        address: The ShippingAddress to validate
        
    Returns:
        List of error messages (empty if valid)
    """
    errors = []
    
    # TODO: Check each field is non-empty
    # Fields: street, city, postal_code, country
    
    return errors
