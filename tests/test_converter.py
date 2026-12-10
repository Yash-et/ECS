import math
import pytest
from converter.engine import UnitConverter

def test_categories():
    assert len(UnitConverter.get_categories()) == 13

def test_get_units():
    units = UnitConverter.get_units("Length")

    assert "Meter (m)" in units
    assert "Kilometer (km)" in units

def test_invalid_category():
    with pytest.raises(ValueError):
        UnitConverter.get_units("Invalid")

@pytest.mark.parametrize(
    "category,value,source,target,expected",
    [
        ("Length", 1, "Kilometer (km)", "Meter (m)", 1000),
        ("Length", 100, "Centimeter (cm)", "Meter (m)", 1),
        ("Length", 1, "Mile (mi)", "Meter (m)", 1609.344),
        ("Mass", 1, "Kilogram (kg)", "Gram (g)", 1000),
        ("Mass", 1, "Pound (lb)", "Kilogram (kg)", 0.45359237),
        ("Area", 1, "Hectare (ha)", "Square Meter (m²)", 10000),
        ("Volume", 1, "Liter (L)", "Milliliter (mL)", 1000),
        ("Volume", 1, "US Gallon (gal)", "Liter (L)", 3.785411784),
        ("Time", 1, "Hour (h)", "Second (s)", 3600),
        ("Speed", 100, "Kilometer/Hour (km/h)", "Meter/Second (m/s)", 100 / 3.6),
        ("Pressure", 1, "Bar", "Pascal (Pa)", 100000),
        ("Energy", 1, "Kilowatt-hour (kWh)", "Joule (J)", 3600000),
        ("Power", 1, "Kilowatt (kW)", "Watt (W)", 1000),
        ("Frequency", 1, "Gigahertz (GHz)", "Hertz (Hz)", 1_000_000_000),
        ("Force", 1, "Kilonewton (kN)", "Newton (N)", 1000),
    ],
)
def test_linear_conversions(
    category, value, source, target, expected
):
    result = UnitConverter.convert(
        value, category, source, target
    )

    assert result == pytest.approx(expected)

def test_degree_to_radian():
    result = UnitConverter.convert(
        180,
        "Angle",
        "Degree (°)",
        "Radian (rad)",
    )

    assert result == pytest.approx(math.pi)

def test_radian_to_degree():
    result = UnitConverter.convert(
        math.pi,
        "Angle",
        "Radian (rad)",
        "Degree (°)",
    )

    assert result == pytest.approx(180)

def test_celsius_to_fahrenheit():
    result = UnitConverter.convert(
        100,
        "Temperature",
        "Celsius (°C)",
        "Fahrenheit (°F)",
    )

    assert result == pytest.approx(212)

def test_fahrenheit_to_celsius():
    result = UnitConverter.convert(
        32,
        "Temperature",
        "Fahrenheit (°F)",
        "Celsius (°C)",
    )

    assert result == pytest.approx(0)

def test_celsius_to_kelvin():
    result = UnitConverter.convert(
        0,
        "Temperature",
        "Celsius (°C)",
        "Kelvin (K)",
    )

    assert result == pytest.approx(273.15)

def test_kelvin_to_celsius():
    result = UnitConverter.convert(
        273.15,
        "Temperature",
        "Kelvin (K)",
        "Celsius (°C)",
    )

    assert result == pytest.approx(0)

def test_negative_temperature_above_absolute_zero():
    result = UnitConverter.convert(
        -40,
        "Temperature",
        "Celsius (°C)",
        "Fahrenheit (°F)",
    )

    assert result == pytest.approx(-40)

@pytest.mark.parametrize(
    "value,unit",
    [
        (-274, "Celsius (°C)"),
        (-500, "Fahrenheit (°F)"),
        (-1, "Kelvin (K)"),
    ],
)
def test_temperature_below_absolute_zero(value, unit):
    with pytest.raises(ValueError):
        UnitConverter.convert(
            value,
            "Temperature",
            unit,
            "Kelvin (K)",
        )

def test_convert_all():
    results = UnitConverter.convert_all(
        1,
        "Length",
        "Kilometer (km)",
    )

    assert results["Meter (m)"] == pytest.approx(1000)
    assert results["Centimeter (cm)"] == pytest.approx(100000)
    assert results["Kilometer (km)"] == pytest.approx(1)

def test_same_unit_conversion():
    result = UnitConverter.convert(
        25,
        "Length",
        "Meter (m)",
        "Meter (m)",
    )

    assert result == pytest.approx(25)

@pytest.mark.parametrize(
    "value",
    ["invalid", None, float("inf"), float("nan"), True],
)
def test_invalid_values(value):
    with pytest.raises(ValueError):
        UnitConverter.convert(
            value,
            "Length",
            "Meter (m)",
            "Kilometer (km)",
        )

def test_invalid_source_unit():
    with pytest.raises(ValueError):
        UnitConverter.convert(
            1,
            "Length",
            "Invalid",
            "Meter (m)",
        )

def test_invalid_target_unit():
    with pytest.raises(ValueError):
        UnitConverter.convert(
            1,
            "Length",
            "Meter (m)",
            "Invalid",
        )
