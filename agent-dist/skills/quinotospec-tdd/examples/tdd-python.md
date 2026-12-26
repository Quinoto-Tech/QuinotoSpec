# TDD Example — Python

## RED

```python
import pytest

from src.billing import calculate_total


def test_calculate_total_applies_discount():
    assert calculate_total(100, discount=10) == 90
```

```bash
pytest -q tests/test_billing.py::test_calculate_total_applies_discount
```

Expected result: fails because `calculate_total` is not defined or does not apply the discount.

## GREEN

```python
def calculate_total(subtotal: int, discount: int = 0) -> int:
    return subtotal - discount
```

```bash
pytest -q tests/test_billing.py::test_calculate_total_applies_discount
```

Expected result: passes.

## REFACTOR

```python
def calculate_total(subtotal: int, discount: int = 0) -> int:
    if discount < 0:
        raise ValueError("discount must be non-negative")
    return subtotal - discount
```

```bash
pytest -q tests/test_billing.py
pytest -q
```

The new validation should also have a test that observes `ValueError` before declaring the refactoring complete.
