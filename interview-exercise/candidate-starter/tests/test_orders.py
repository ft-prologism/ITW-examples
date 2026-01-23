"""
Order Processing Tests

Run with: python -m pytest tests/test_orders.py -v
"""

import pytest
from src.models import Order, OrderItem, OrderStatus, ShippingAddress
from src.validator import validate_order, validate_item, validate_address
from src.processor import (
    process_order,
    get_order,
    get_orders_by_customer,
    generate_order_id,
    clear_orders,
    OrderProcessingError,
)


# =============================================================================
# Test Fixtures (reusable test data)
# =============================================================================

@pytest.fixture
def valid_item():
    """A valid order item."""
    return OrderItem(product_id="PROD-001", quantity=2, unit_price=29.99)


@pytest.fixture
def valid_address():
    """A valid shipping address."""
    return ShippingAddress(
        street="123 Main St",
        city="Paris",
        postal_code="75001",
        country="France"
    )


@pytest.fixture
def valid_order(valid_item, valid_address):
    """A valid order."""
    return Order(
        customer_id="CUST-123",
        items=[valid_item],
        shipping_address=valid_address
    )


@pytest.fixture(autouse=True)
def cleanup():
    """Clear orders before each test."""
    clear_orders()
    yield
    clear_orders()


# =============================================================================
# Part 1: Model Tests
# =============================================================================

class TestOrderItem:
    """Tests for OrderItem class."""
    
    def test_create_item(self):
        """Can create an order item with required fields."""
        item = OrderItem(product_id="PROD-001", quantity=2, unit_price=10.00)
        assert item.product_id == "PROD-001"
        assert item.quantity == 2
        assert item.unit_price == 10.00
    
    def test_subtotal_calculation(self):
        """Subtotal is quantity * unit_price."""
        item = OrderItem(product_id="PROD-001", quantity=3, unit_price=10.00)
        assert item.subtotal == 30.00
    
    def test_subtotal_with_decimals(self):
        """Subtotal handles decimal prices correctly."""
        item = OrderItem(product_id="PROD-001", quantity=2, unit_price=29.99)
        assert item.subtotal == 59.98


class TestOrder:
    """Tests for Order class."""
    
    def test_create_order(self, valid_item, valid_address):
        """Can create an order with required fields."""
        order = Order(
            customer_id="CUST-123",
            items=[valid_item],
            shipping_address=valid_address
        )
        assert order.customer_id == "CUST-123"
        assert len(order.items) == 1
        assert order.status == OrderStatus.PENDING
    
    def test_calculate_total_single_item(self, valid_address):
        """Total calculation with one item."""
        item = OrderItem(product_id="P1", quantity=2, unit_price=10.00)
        order = Order(customer_id="C1", items=[item], shipping_address=valid_address)
        assert order.calculate_total() == 20.00
    
    def test_calculate_total_multiple_items(self, valid_address):
        """Total calculation with multiple items."""
        items = [
            OrderItem(product_id="P1", quantity=2, unit_price=10.00),  # 20.00
            OrderItem(product_id="P2", quantity=1, unit_price=15.00),  # 15.00
            OrderItem(product_id="P3", quantity=3, unit_price=5.00),   # 15.00
        ]
        order = Order(customer_id="C1", items=items, shipping_address=valid_address)
        assert order.calculate_total() == 50.00


# =============================================================================
# Part 2: Validation Tests
# =============================================================================

class TestValidateItem:
    """Tests for item validation."""
    
    def test_valid_item(self, valid_item):
        """Valid item returns no errors."""
        errors = validate_item(valid_item, 0)
        assert errors == []
    
    def test_empty_product_id(self):
        """Empty product_id is invalid."""
        item = OrderItem(product_id="", quantity=1, unit_price=10.00)
        errors = validate_item(item, 0)
        assert len(errors) > 0
        assert any("product_id" in e.lower() for e in errors)
    
    def test_zero_quantity(self):
        """Zero quantity is invalid."""
        item = OrderItem(product_id="P1", quantity=0, unit_price=10.00)
        errors = validate_item(item, 0)
        assert len(errors) > 0
        assert any("quantity" in e.lower() for e in errors)
    
    def test_negative_quantity(self):
        """Negative quantity is invalid."""
        item = OrderItem(product_id="P1", quantity=-1, unit_price=10.00)
        errors = validate_item(item, 0)
        assert len(errors) > 0
    
    def test_zero_price(self):
        """Zero price is invalid."""
        item = OrderItem(product_id="P1", quantity=1, unit_price=0)
        errors = validate_item(item, 0)
        assert len(errors) > 0
        assert any("price" in e.lower() for e in errors)
    
    def test_negative_price(self):
        """Negative price is invalid."""
        item = OrderItem(product_id="P1", quantity=1, unit_price=-10.00)
        errors = validate_item(item, 0)
        assert len(errors) > 0


class TestValidateAddress:
    """Tests for address validation."""
    
    def test_valid_address(self, valid_address):
        """Valid address returns no errors."""
        errors = validate_address(valid_address)
        assert errors == []
    
    def test_empty_street(self):
        """Empty street is invalid."""
        address = ShippingAddress(street="", city="Paris", postal_code="75001", country="France")
        errors = validate_address(address)
        assert len(errors) > 0
        assert any("street" in e.lower() for e in errors)
    
    def test_empty_city(self):
        """Empty city is invalid."""
        address = ShippingAddress(street="123 Main", city="", postal_code="75001", country="France")
        errors = validate_address(address)
        assert len(errors) > 0


class TestValidateOrder:
    """Tests for order validation."""
    
    def test_valid_order(self, valid_order):
        """Valid order passes validation."""
        is_valid, errors = validate_order(valid_order)
        assert is_valid is True
        assert errors == []
    
    def test_empty_customer_id(self, valid_item, valid_address):
        """Empty customer_id is invalid."""
        order = Order(customer_id="", items=[valid_item], shipping_address=valid_address)
        is_valid, errors = validate_order(order)
        assert is_valid is False
        assert any("customer" in e.lower() for e in errors)
    
    def test_no_items(self, valid_address):
        """Order with no items is invalid."""
        order = Order(customer_id="C1", items=[], shipping_address=valid_address)
        is_valid, errors = validate_order(order)
        assert is_valid is False
        assert any("item" in e.lower() for e in errors)
    
    def test_invalid_item_in_order(self, valid_address):
        """Order with invalid item fails validation."""
        bad_item = OrderItem(product_id="P1", quantity=-1, unit_price=10.00)
        order = Order(customer_id="C1", items=[bad_item], shipping_address=valid_address)
        is_valid, errors = validate_order(order)
        assert is_valid is False


# =============================================================================
# Part 3: Processing Tests
# =============================================================================

class TestGenerateOrderId:
    """Tests for order ID generation."""
    
    def test_generates_string(self):
        """Order ID is a string."""
        order_id = generate_order_id()
        assert isinstance(order_id, str)
    
    def test_not_empty(self):
        """Order ID is not empty."""
        order_id = generate_order_id()
        assert len(order_id) > 0
    
    def test_unique_ids(self):
        """Each call generates a unique ID."""
        ids = [generate_order_id() for _ in range(100)]
        assert len(set(ids)) == 100  # All unique


class TestProcessOrder:
    """Tests for order processing."""
    
    def test_process_valid_order(self, valid_order):
        """Processing valid order succeeds."""
        result = process_order(valid_order)
        assert result.order_id is not None
        assert result.status == OrderStatus.PROCESSED
        assert result.total > 0
    
    def test_order_stored_after_processing(self, valid_order):
        """Processed order can be retrieved."""
        result = process_order(valid_order)
        retrieved = get_order(result.order_id)
        assert retrieved is not None
        assert retrieved.order_id == result.order_id
    
    def test_process_invalid_order_raises(self, valid_address):
        """Processing invalid order raises error."""
        invalid_order = Order(customer_id="", items=[], shipping_address=valid_address)
        with pytest.raises(OrderProcessingError):
            process_order(invalid_order)
    
    def test_total_calculated_correctly(self, valid_address):
        """Order total is calculated during processing."""
        items = [
            OrderItem(product_id="P1", quantity=2, unit_price=10.00),
            OrderItem(product_id="P2", quantity=1, unit_price=25.00),
        ]
        order = Order(customer_id="C1", items=items, shipping_address=valid_address)
        result = process_order(order)
        assert result.total == 45.00


class TestGetOrder:
    """Tests for order retrieval."""
    
    def test_get_existing_order(self, valid_order):
        """Can retrieve an existing order."""
        processed = process_order(valid_order)
        retrieved = get_order(processed.order_id)
        assert retrieved is not None
        assert retrieved.customer_id == valid_order.customer_id
    
    def test_get_nonexistent_order(self):
        """Returns None for non-existent order."""
        result = get_order("FAKE-ID")
        assert result is None


class TestGetOrdersByCustomer:
    """Tests for customer order lookup."""
    
    def test_get_customer_orders(self, valid_item, valid_address):
        """Can retrieve all orders for a customer."""
        # Create multiple orders for same customer
        for _ in range(3):
            order = Order(customer_id="CUST-A", items=[valid_item], shipping_address=valid_address)
            process_order(order)
        
        # Create order for different customer
        other_order = Order(customer_id="CUST-B", items=[valid_item], shipping_address=valid_address)
        process_order(other_order)
        
        # Should only get CUST-A's orders
        orders = get_orders_by_customer("CUST-A")
        assert len(orders) == 3
        assert all(o.customer_id == "CUST-A" for o in orders)
    
    def test_no_orders_for_customer(self):
        """Returns empty list for customer with no orders."""
        orders = get_orders_by_customer("NOBODY")
        assert orders == []
