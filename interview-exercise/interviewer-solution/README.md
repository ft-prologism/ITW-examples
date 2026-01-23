# Interviewer Solution Reference

## Quick Evaluation

Run the tests to verify candidate's solution:
```bash
cd candidate-starter
python -m pytest tests/ -v
```

## Evaluation Checklist

### Part 1: Models (20 points)

| Criteria | Points | Notes |
|----------|--------|-------|
| OrderItem.subtotal works | 5 | `quantity * unit_price` |
| Order.calculate_total works | 5 | Sum of subtotals |
| Dataclass used correctly | 5 | Fields defined properly |
| Type hints present | 5 | Optional but good |

### Part 2: Validation (30 points)

| Criteria | Points | Notes |
|----------|--------|-------|
| customer_id validated | 5 | Non-empty check |
| items list validated | 5 | At least one item |
| Item fields validated | 10 | product_id, quantity > 0, price > 0 |
| Address validated | 5 | All fields non-empty |
| Clear error messages | 5 | Helpful, specific messages |

### Part 3: Processing (30 points)

| Criteria | Points | Notes |
|----------|--------|-------|
| generate_order_id unique | 5 | Uses uuid or similar |
| process_order validates first | 5 | Raises on invalid |
| Total calculated | 5 | Uses calculate_total |
| Status updated | 5 | Set to PROCESSED |
| Order stored | 5 | In _orders_db |
| get_order works | 5 | Returns None if not found |

### Part 4: Code Quality (20 points)

| Criteria | Points | Notes |
|----------|--------|-------|
| Code is readable | 5 | Clear variable names |
| No crashes on bad input | 5 | Handles edge cases |
| Follows Python conventions | 5 | PEP8, snake_case |
| Tests pass | 5 | All green |

## Scoring Guide

| Score | Level | Recommendation |
|-------|-------|----------------|
| 85-100 | Strong | Hire |
| 70-84 | Good | Hire with minor coaching |
| 55-69 | Acceptable | Consider for junior role |
| < 55 | Weak | No hire |

## Red Flags
- Can't explain their own code
- Copy-pasted without understanding
- No error handling at all
- Tests don't pass

## Green Flags
- Asks clarifying questions
- Writes clean, readable code
- Handles edge cases
- Good variable naming
