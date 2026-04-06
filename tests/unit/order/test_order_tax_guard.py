from unittest.mock import MagicMock

import pytest

from oscar.apps.order.utils import OrderCreator


class TestOrderTaxGuard:
    """place_order must verify basket tax is known."""

    def test_place_order_rejects_unknown_tax(self):
        basket = MagicMock()
        basket.is_empty = False
        basket.is_tax_known = False

        creator = OrderCreator()
        with pytest.raises(ValueError, match="Tax must be known"):
            creator.place_order(
                basket=basket,
                total=MagicMock(),
                shipping_method=MagicMock(),
                shipping_charge=MagicMock(),
            )

    def test_place_order_accepts_known_tax(self):
        """Tax-known basket should pass the guard (may fail later on DB ops)."""
        basket = MagicMock()
        basket.is_empty = False
        basket.is_tax_known = True
        basket.id = 1

        creator = OrderCreator()
        try:
            creator.place_order(
                basket=basket,
                total=MagicMock(),
                shipping_method=MagicMock(),
                shipping_charge=MagicMock(),
            )
        except ValueError as e:
            if "Tax must be known" in str(e):
                pytest.fail("Tax guard incorrectly rejected a tax-known basket")
        except Exception:
            pass  # Expected — downstream DB operations not mocked
