from unittest.mock import MagicMock

import pytest
from django.core.exceptions import PermissionDenied

from oscar.apps.basket.abstract_models import AbstractBasket


class TestBasketStatusTransitions:
    """freeze/thaw/submit must check current status."""

    def _make_basket(self, status):
        basket = MagicMock(spec=AbstractBasket)
        basket.status = status
        basket.OPEN = "Open"
        basket.FROZEN = "Frozen"
        basket.SUBMITTED = "Submitted"
        basket.MERGED = "Merged"
        basket.SAVED = "Saved"
        return basket

    def test_freeze_requires_open(self):
        basket = self._make_basket("Open")
        AbstractBasket.freeze(basket)
        assert basket.status == "Frozen"

    def test_freeze_rejects_frozen(self):
        basket = self._make_basket("Frozen")
        with pytest.raises(PermissionDenied):
            AbstractBasket.freeze(basket)

    def test_freeze_rejects_submitted(self):
        basket = self._make_basket("Submitted")
        with pytest.raises(PermissionDenied):
            AbstractBasket.freeze(basket)

    def test_thaw_requires_frozen(self):
        basket = self._make_basket("Frozen")
        AbstractBasket.thaw(basket)
        assert basket.status == "Open"

    def test_thaw_rejects_open(self):
        basket = self._make_basket("Open")
        with pytest.raises(PermissionDenied):
            AbstractBasket.thaw(basket)

    def test_thaw_rejects_submitted(self):
        basket = self._make_basket("Submitted")
        with pytest.raises(PermissionDenied):
            AbstractBasket.thaw(basket)

    def test_submit_accepts_frozen(self):
        basket = self._make_basket("Frozen")
        AbstractBasket.submit(basket)
        assert basket.status == "Submitted"

    def test_submit_accepts_open(self):
        basket = self._make_basket("Open")
        AbstractBasket.submit(basket)
        assert basket.status == "Submitted"

    def test_submit_rejects_submitted(self):
        basket = self._make_basket("Submitted")
        with pytest.raises(PermissionDenied):
            AbstractBasket.submit(basket)

    def test_submit_rejects_merged(self):
        basket = self._make_basket("Merged")
        with pytest.raises(PermissionDenied):
            AbstractBasket.submit(basket)
