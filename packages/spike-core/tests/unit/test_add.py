import pytest
from spike_core import add


@pytest.mark.unit
def test_add_returns_expected_sum() -> None:
    assert add(2, 3) == 5
