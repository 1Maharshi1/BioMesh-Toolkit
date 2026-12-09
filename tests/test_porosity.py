import pytest

from biomesh.porosity import calculate_porosity


def test_porosity_known_values():
    result = calculate_porosity(40, 100)
    assert result.void_volume == pytest.approx(60)
    assert result.porosity_percent == pytest.approx(60)


def test_zero_porosity():
    result = calculate_porosity(100, 100)
    assert result.porosity_percent == pytest.approx(0)


@pytest.mark.parametrize("solid,envelope", [(0, 10), (-1, 10), (2, 0), (11, 10), (float("nan"), 10)])
def test_invalid_volumes_raise(solid, envelope):
    with pytest.raises(ValueError):
        calculate_porosity(solid, envelope)
