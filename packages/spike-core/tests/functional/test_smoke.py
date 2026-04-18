import pytest
from spike_core import add


@pytest.mark.functional
def test_functional_smoke() -> None:
    assert add(10, 5) == 15
