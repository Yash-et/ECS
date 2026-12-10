import math
import struct

class ProgrammerEngine:

    BASES = {
        "binary": 2,
        "octal": 8,
        "decimal": 10,
        "hexadecimal": 16,
    }

    WIDTHS = (8, 16, 32, 64)

    @staticmethod
    def _validate_integer(value, name="Value"):
        if isinstance(value, bool):
            raise ValueError(f"{name} must be an integer.")

        try:
            number = int(value)
        except (TypeError, ValueError, OverflowError):
            raise ValueError(f"{name} must be an integer.")

        if isinstance(value, float) and not value.is_integer():
            raise ValueError(f"{name} must be an integer.")

        if isinstance(value, str):
            try:
                if str(number) != value.strip():
                    raise ValueError(f"{name} must be a valid integer.")
            except ValueError:
                raise ValueError(f"{name} must be a valid integer.")

        return number

    @classmethod
    def convert_base(cls, value, source_base, target_base):
        value = str(value).strip()

        if source_base not in cls.BASES.values():
            raise ValueError("Source base must be 2, 8, 10 or 16.")

        if target_base not in cls.BASES.values():
            raise ValueError("Target base must be 2, 8, 10 or 16.")

        if not value:
            raise ValueError("Input value cannot be empty.")

        try:
            number = int(value, source_base)
        except ValueError as exc:
            raise ValueError(
                f"Invalid number for base {source_base}."
            ) from exc

        digits = "0123456789ABCDEF"

        if number == 0:
            return "0"

        sign = "-" if number < 0 else ""
        number = abs(number)
        result = []

        while number:
            number, remainder = divmod(number, target_base)
            result.append(digits[remainder])

        return sign + "".join(reversed(result))

    @classmethod
    def convert_all_bases(cls, value, source_base):
        decimal_value = cls._validate_integer(
            int(str(value).strip(), source_base)
        )

        return {
            "binary": cls.convert_base(decimal_value, 10, 2),
            "octal": cls.convert_base(decimal_value, 10, 8),
            "decimal": str(decimal_value),
            "hexadecimal": cls.convert_base(decimal_value, 10, 16),
        }

    @classmethod
    def _validate_width(cls, width):
        if width not in cls.WIDTHS:
            raise ValueError("Bit width must be 8, 16, 32 or 64.")
        return width

    @classmethod
    def _validate_operand(cls, value, width, name="Operand"):
        value = cls._validate_integer(value, name)
        minimum = -(2 ** (width - 1))
        maximum = (2 ** width) - 1

        if not minimum <= value <= maximum:
            raise ValueError(
                f"{name} must be between {minimum} and {maximum} "
                f"for {width}-bit operations."
            )

        return value

    @classmethod
    def _unsigned(cls, value, width):
        return value & ((1 << width) - 1)

    @classmethod
    def bitwise(cls, operation, a, b=None, width=32):
        width = cls._validate_width(width)
        a = cls._validate_operand(a, width, "First operand")
        a_unsigned = cls._unsigned(a, width)

        operations = {
            "AND": lambda x, y: x & y,
            "OR": lambda x, y: x | y,
            "XOR": lambda x, y: x ^ y,
            "NOT": lambda x, y: ~x,
            "LEFT SHIFT": lambda x, y: x << y,
            "RIGHT SHIFT": lambda x, y: x >> y,
        }

        if operation not in operations:
            raise ValueError("Unsupported bitwise operation.")

        if operation == "NOT":
            result = operations[operation](a_unsigned, None)
        else:
            if b is None:
                raise ValueError("Second operand is required.")

            b = cls._validate_operand(b, width, "Second operand")

            if operation in ("LEFT SHIFT", "RIGHT SHIFT"):
                if b < 0 or b >= width:
                    raise ValueError(
                        f"Shift count must be between 0 and {width - 1}."
                    )

            result = operations[operation](a_unsigned, b)

        result &= (1 << width) - 1

        return {
            "result": result,
            "binary": format(result, f"0{width}b"),
            "hexadecimal": format(result, f"0{width // 4}X"),
            "decimal_unsigned": result,
            "decimal_signed": (
                result - (1 << width)
                if result & (1 << (width - 1))
                else result
            ),
        }

    @staticmethod
    def ieee754(value, precision=32):
        try:
            number = float(value)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("Value must be numeric.") from exc

        if not math.isfinite(number):
            raise ValueError("Value must be finite.")

        if precision == 32:
            try:
                packed = struct.pack(">f", number)
            except (OverflowError, struct.error) as exc:
                raise ValueError(
                    "Value is outside the 32-bit floating-point range."
                ) from exc

            exponent_bits = 8
            mantissa_bits = 23

        elif precision == 64:
            packed = struct.pack(">d", number)
            exponent_bits = 11
            mantissa_bits = 52

        else:
            raise ValueError("Precision must be 32 or 64.")

        binary = "".join(f"{byte:08b}" for byte in packed)

        sign = binary[0]
        exponent = binary[1:1 + exponent_bits]
        mantissa = binary[1 + exponent_bits:]

        return {
            "precision": precision,
            "binary": binary,
            "hexadecimal": packed.hex().upper(),
            "sign": sign,
            "exponent": exponent,
            "mantissa": mantissa,
            "sign_value": int(sign),
            "exponent_value": int(exponent, 2),
            "mantissa_bits": mantissa_bits,
        }
