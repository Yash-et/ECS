import streamlit as st
from programmer.engine import ProgrammerEngine
from services.history_service import HistoryService

st.set_page_config(
    page_title="Programmer Calculator",
    page_icon="💻",
    layout="wide",
)

st.title("💻 Programmer Calculator")
st.caption("Number systems, bitwise operations and IEEE-754 representation.")

st.divider()

base_tab, bitwise_tab, ieee_tab = st.tabs(
    ["🔢 Base Converter", "⚙️ Bitwise Calculator", "🔬 IEEE-754"]
)

# ============================================================
# BASE CONVERTER
# ============================================================

with base_tab:
    st.subheader("Number System Conversion")

    base_options = {
        "Binary": 2,
        "Octal": 8,
        "Decimal": 10,
        "Hexadecimal": 16,
    }

    col1, col2 = st.columns(2)

    with col1:
        source_name = st.selectbox(
            "Input Base",
            list(base_options.keys()),
            key="base_source",
        )

    with col2:
        input_value = st.text_input(
            "Enter Number",
            placeholder="Example: 1010",
            key="base_input",
        )

    if st.button("Convert Number", key="convert_base"):
        try:
            if not input_value.strip():
                raise ValueError("Please enter a number.")

            results = ProgrammerEngine.convert_all_bases(
                input_value,
                base_options[source_name],
            )
            HistoryService.save(
                f"Base Conversion: {input_value} ({source_name})",
                results,
                source="Programmer",
            )
            st.success("Conversion successful.")

            result_columns = st.columns(2)

            labels = [
                ("Binary", "binary"),
                ("Octal", "octal"),
                ("Decimal", "decimal"),
                ("Hexadecimal", "hexadecimal"),
            ]

            for index, (label, key) in enumerate(labels):
                with result_columns[index % 2]:
                    st.metric(label, results[key])

        except (ValueError, TypeError) as exc:
            st.error(str(exc))


# ============================================================
# BITWISE CALCULATOR
# ============================================================

with bitwise_tab:
    st.subheader("Bitwise Operations")

    col1, col2 = st.columns(2)

    with col1:
        operand_a = st.number_input(
            "First Operand",
            value=10,
            step=1,
            key="bitwise_a",
        )

    with col2:
        operation = st.selectbox(
            "Operation",
            [
                "AND",
                "OR",
                "XOR",
                "NOT",
                "LEFT SHIFT",
                "RIGHT SHIFT",
            ],
            key="bitwise_operation",
        )

    operand_b = None

    if operation != "NOT":
        operand_b = st.number_input(
            "Second Operand / Shift Count",
            value=2,
            step=1,
            key="bitwise_b",
        )

    width = st.selectbox(
        "Bit Width",
        ProgrammerEngine.WIDTHS,
        index=2,
        key="bitwise_width",
    )

    if st.button("Calculate", key="calculate_bitwise"):
        try:
            result = ProgrammerEngine.bitwise(
                operation=operation,
                a=operand_a,
                b=operand_b,
                width=width,
            )
            HistoryService.save(
                (
                    f"Bitwise {operation}: A={operand_a}, "
                    f"B={operand_b}, Width={width}"
                ),
                result,
                source="Programmer",
            )
            st.success("Operation completed.")

            st.metric("Unsigned Decimal", result["decimal_unsigned"])
            st.metric("Signed Decimal", result["decimal_signed"])

            output_col1, output_col2 = st.columns(2)

            with output_col1:
                st.text_input(
                    "Binary Result",
                    value=result["binary"],
                    disabled=True,
                )

            with output_col2:
                st.text_input(
                    "Hexadecimal Result",
                    value=result["hexadecimal"],
                    disabled=True,
                )

        except (ValueError, TypeError) as exc:
            st.error(str(exc))

    st.info(
        "Bitwise operations use fixed-width unsigned bit patterns. "
        "Right shift is logical (zero-fill), including for negative inputs."
    )


# ============================================================
# IEEE-754 CONVERTER
# ============================================================

with ieee_tab:
    st.subheader("IEEE-754 Floating-Point Representation")

    value = st.number_input(
        "Enter Floating-Point Number",
        value=10.5,
        format="%.10g",
        key="ieee_value",
    )

    precision = st.radio(
        "Precision",
        [32, 64],
        horizontal=True,
        format_func=lambda x: f"{x}-bit",
        key="ieee_precision",
    )

    if st.button("Generate Representation", key="generate_ieee"):
        try:
            result = ProgrammerEngine.ieee754(
                value=value,
                precision=precision,
            )
            HistoryService.save(
                f"IEEE-754: Value={value}, Precision={precision}-bit",
                result,
                source="Programmer",
            )

            st.success("IEEE-754 representation generated.")

            st.markdown("#### Binary Representation")
            st.code(result["binary"], language="text")

            st.markdown("#### Hexadecimal Representation")
            st.code(result["hexadecimal"], language="text")

            st.markdown("#### Component Breakdown")

            sign_col, exponent_col, mantissa_col = st.columns(3)

            with sign_col:
                st.metric("Sign Bit", result["sign"])
                st.caption(f"Sign value: {result['sign_value']}")

            with exponent_col:
                st.metric("Exponent Bits", result["exponent"])
                st.caption(
                    f"Exponent value: {result['exponent_value']}"
                )

            with mantissa_col:
                st.metric("Mantissa Bits", result["mantissa_bits"])
                st.code(result["mantissa"], language="text")

        except (ValueError, TypeError, OverflowError) as exc:
            st.error(str(exc))
