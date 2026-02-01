"""
Order Validation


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
    
    # Validate customer_id
    if not order.customer_id or not order.customer_id.strip():
        errors.append("customer_id is required")    
    
    #  Validate items

    if not order.items or len(order.items) == 0:
        errors.append("at least one item is required")
    else:
        for index, item in enumerate(order.items):
            item_errors = validate_item(item, index)
            errors.extend(item_errors)
    
    # Validate shipping_address
    if order.shipping_address is None:
        errors.append("shipping_address is required")
    else:
        address_errors = validate_address(order.shipping_address)
        errors.extend(address_errors)
    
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
    
    # Validate product_id (non-empty)
    if not item.product_id or not item.product_id.strip():
        errors.append("product_id is required")
    
    # Validate quantity (must be > 0)
    if item.quantity <= 0:
        errors.append("quantity must be greater than 0")
    
    # Validate unit_price (must be > 0)
    if item.unit_price <= 0:
        errors.append("unit_price must be greater than 0")
    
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

    if not address.street or not address.street.strip():
        errors.append("shipping_address.street is required")

    if not address.city or not address.city.strip():
        errors.append("shipping_address.city is required")

    if not address.postal_code or not address.postal_code.strip():
        errors.append("shipping_address.postal_code is required")

    if not address.country or not address.country.strip():
        errors.append("shipping_address.country is required")
    
    return errors
