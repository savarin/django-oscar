from unittest.mock import MagicMock

import pytest
from django.core.exceptions import PermissionDenied

from oscar.apps.basket.abstract_models import AbstractLine


class TestLineDeleteGuard:
    """Line.delete() must enforce can_be_edited like save() does."""

    def test_delete_checks_can_be_edited(self):
        mock_basket = MagicMock()
        mock_basket.can_be_edited = False
        mock_basket.status = "frozen"

        line = MagicMock(spec=AbstractLine)
        line.basket = mock_basket
        with pytest.raises(PermissionDenied):
            AbstractLine.delete(line)

    def test_save_checks_can_be_edited(self):
        mock_basket = MagicMock()
        mock_basket.can_be_edited = False
        mock_basket.status = "frozen"

        line = MagicMock(spec=AbstractLine)
        line.basket = mock_basket
        with pytest.raises(PermissionDenied):
            AbstractLine.save(line)
