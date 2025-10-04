import pytest

from sorter import sort


@pytest.mark.parametrize(
    "width,height,length,mass,expected",
    [
        (10, 20, 15, 5, "STANDARD"),  # well below all thresholds
        (100, 100, 100, 10, "SPECIAL"),  # bulky due to volume threshold
        (151, 10, 10, 5, "SPECIAL"),  # bulky due to single dimension
        (10, 10, 10, 20, "SPECIAL"),  # heavy at threshold without bulk
        (100, 100, 100, 20, "REJECTED"),  # heavy and bulky at thresholds
        (150, 149, 149, 10, "SPECIAL"),  # bulky due to dimension threshold
        (140, 140, 50, 19.99, "STANDARD"),  # just below all thresholds
    ],
)
def test_sorter(width, height, length, mass, expected):
    assert sort(width, height, length, mass) == expected


def test_rejected_when_bulk_and_heavy_by_mixed_triggers():
    assert sort(50, 50, 400, 25) == "REJECTED"
