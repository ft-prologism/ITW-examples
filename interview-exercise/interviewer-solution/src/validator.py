"""
Order Validation - Complete Solution
"""

from src.models import Order, OrderItem, ShippingAddress


def validate_order(order: Order) -> tuple[bool, list[str]]:
    """Validate an order."""
    errors = []
    
    # Validate customer_id
    if not order.customer_id or not order.customer_id.strip():
        errors.append("customer_id is required")
    
    # Validate items
    if not order.items:
        errors.append("At least one item is required")
    else:
        for i, item in enumerate(order.items):
            item_errors = validate_item(item, i)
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
    """Validate a single order item."""
    errors = []
    
    if not item.product_id or not item.product_id.strip():
        errors.append(f"Item {index}: product_id is required")
    
    if item.quantity <= 0:
        errors.append(f"Item {index}: quantity must be greater than 0")
    
    if item.unit_price <= 0:
        errors.append(f"Item {index}: unit_price must be greater than 0")
    
    return errors


def validate_address(address: ShippingAddress) -> list[str]:
    """Validate a shipping address."""
    errors = []
    
    if not address.street or not address.street.strip():
        errors.append("street is required")
    
    if not address.city or not address.city.strip():
        errors.append("city is required")
    
    if not address.postal_code or not address.postal_code.strip():
        errors.append("postal_code is required")
    
    if not address.country or not address.country.strip():
        errors.append("country is required")
    
    return errors
