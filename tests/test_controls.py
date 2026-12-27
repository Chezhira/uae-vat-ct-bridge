import pytest
from pydantic import ValidationError

from engine.models import PLSummary


def test_required_revenue():
    values = dict(other_income=0, gains_on_disposal=0, total_expenses=0, accounting_profit=0)
    for extra in [{}, {"accounting_revenue": None}]:
        with pytest.raises(ValidationError):
            PLSummary(**values, **extra)
    assert PLSummary(**values, accounting_revenue=0).accounting_revenue == 0
