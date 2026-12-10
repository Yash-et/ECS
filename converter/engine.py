import math

class UnitConverter:

    UNIT_FACTORS = {
        "Length": {
            "Meter (m)": 1.0,
            "Kilometer (km)": 1000.0,
            "Centimeter (cm)": 0.01,
            "Millimeter (mm)": 0.001,
            "Mile (mi)": 1609.344,
            "Yard (yd)": 0.9144,
            "Foot (ft)": 0.3048,
            "Inch (in)": 0.0254,
        },

        "Mass": {
            "Kilogram (kg)": 1.0,
            "Gram (g)": 0.001,
            "Milligram (mg)": 0.000001,
            "Metric Ton (t)": 1000.0,
            "Pound (lb)": 0.45359237,
            "Ounce (oz)": 0.028349523125,
        },

        "Area": {
            "Square Meter (m²)": 1.0,
            "Square Kilometer (km²)": 1_000_000.0,
            "Square Centimeter (cm²)": 0.0001,
            "Square Millimeter (mm²)": 0.000001,
            "Hectare (ha)": 10000.0,
            "Acre": 4046.8564224,
            "Square Foot (ft²)": 0.09290304,
        },

        "Volume": {
            "Cubic Meter (m³)": 1.0,
            "Liter (L)": 0.001,
            "Milliliter (mL)": 0.000001,
            "Cubic Centimeter (cm³)": 0.000001,
            "Cubic Foot (ft³)": 0.028316846592,
            "US Gallon (gal)": 0.003785411784,
        },

        "Time": {
            "Second (s)": 1.0,
            "Millisecond (ms)": 0.001,
            "Minute (min)": 60.0,
            "Hour (h)": 3600.0,
            "Day (d)": 86400.0,
            "Week": 604800.0,
        },

        "Speed": {
            "Meter/Second (m/s)": 1.0,
            "Kilometer/Hour (km/h)": 1 / 3.6,
            "Mile/Hour (mph)": 0.44704,
            "Foot/Second (ft/s)": 0.3048,
            "Knot (kn)": 0.514444444444,
        },

        "Pressure": {
            "Pascal (Pa)": 1.0,
            "Kilopascal (kPa)": 1000.0,
            "Megapascal (MPa)": 1_000_000.0,
            "Bar": 100000.0,
            "Atmosphere (atm)": 101325.0,
            "PSI (psi)": 6894.757293168,
        },

        "Energy": {
            "Joule (J)": 1.0,
            "Kilojoule (kJ)": 1000.0,
            "Calorie (cal)": 4.184,
            "Kilocalorie (kcal)": 4184.0,
            "Watt-hour (Wh)": 3600.0,
            "Kilowatt-hour (kWh)": 3_600_000.0,
        },

        "Power": {
            "Watt (W)": 1.0,
            "Kilowatt (kW)": 1000.0,
            "Megawatt (MW)": 1_000_000.0,
            "Mechanical Horsepower (hp)": 745.699871582,
        },

        "Frequency": {
            "Hertz (Hz)": 1.0,
            "Kilohertz (kHz)": 1000.0,
            "Megahertz (MHz)": 1_000_000.0,
            "Gigahertz (GHz)": 1_000_000_000.0,
        },

        "Force": {
            "Newton (N)": 1.0,
            "Kilonewton (kN)": 1000.0,
            "Dyne (dyn)": 0.00001,
            "Pound-force (lbf)": 4.4482216152605,
        },

        "Angle": {
            "Radian (rad)": 1.0,
            "Degree (°)": math.pi / 180,
            "Gradian (gon)": math.pi / 200,
            "Arcminute (')": math.pi / 10800,
            "Arcsecond (\")": math.pi / 648000,
        },
    }

    TEMPERATURE_UNITS = (
        "Celsius (°C)",
        "Fahrenheit (°F)",
        "Kelvin (K)",
    )

    CATEGORIES = {
        **UNIT_FACTORS,
        "Temperature": {
            unit: None for unit in TEMPERATURE_UNITS
        },
    }

    @classmethod
    def get_categories(cls):
        return list(cls.CATEGORIES.keys())

    @classmethod
    def get_units(cls, category):
        if category not in cls.CATEGORIES:
            raise ValueError("Unsupported conversion category.")

        return list(cls.CATEGORIES[category].keys())

    @staticmethod
    def _validate_value(value):
        if isinstance(value, bool):
            raise ValueError("Value must be numeric.")

        try:
            number = float(value)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("Value must be numeric.") from exc

        if not math.isfinite(number):
            raise ValueError("Value must be finite.")

        return number

    @staticmethod
    def _temperature_to_kelvin(value, unit):
        if unit == "Celsius (°C)":
            result = value + 273.15
        elif unit == "Fahrenheit (°F)":
            result = (value - 32) * 5 / 9 + 273.15
        elif unit == "Kelvin (K)":
            result = value
        else:
            raise ValueError("Unsupported temperature unit.")

        if result < 0:
            raise ValueError("Temperature cannot be below absolute zero.")

        return result

    @staticmethod
    def _kelvin_to_temperature(value, unit):
        if unit == "Celsius (°C)":
            return value - 273.15
        if unit == "Fahrenheit (°F)":
            return (value - 273.15) * 9 / 5 + 32
        if unit == "Kelvin (K)":
            return value

        raise ValueError("Unsupported temperature unit.")

    @classmethod
    def convert(cls, value, category, from_unit, to_unit):
        value = cls._validate_value(value)

        if category not in cls.CATEGORIES:
            raise ValueError("Unsupported conversion category.")

        units = cls.get_units(category)

        if from_unit not in units:
            raise ValueError("Invalid source unit.")

        if to_unit not in units:
            raise ValueError("Invalid target unit.")

        if category == "Temperature":
            kelvin = cls._temperature_to_kelvin(
                value, from_unit
            )
            result = cls._kelvin_to_temperature(
                kelvin, to_unit
            )
        else:
            factors = cls.UNIT_FACTORS[category]

            base_value = value * factors[from_unit]
            result = base_value / factors[to_unit]

        if not math.isfinite(result):
            raise ValueError("Conversion result is outside the supported range.")

        return result

    @classmethod
    def convert_all(cls, value, category, from_unit):
        return {
            unit: cls.convert(
                value,
                category,
                from_unit,
                unit,
            )
            for unit in cls.get_units(category)
        }
