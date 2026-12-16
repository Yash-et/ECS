import streamlit as st
from converter.engine import UnitConverter
from services.history_service import HistoryService

st.set_page_config(
    page_title="Unit Converter",
    page_icon="🔄",
    layout="wide",
)

st.title("🔄 Unit Converter")
st.caption("Convert measurements across 13 different categories.")

st.divider()

# ============================================================
# CATEGORY AND UNIT SELECTION
# ============================================================

category = st.selectbox(
    "Conversion Category",
    UnitConverter.get_categories(),
    key="converter_category",
)

units = UnitConverter.get_units(category)

st.divider()


# ============================================================
# CONVERSION INPUTS
# ============================================================

col1, col2 = st.columns(2)

with col1:
    value = st.number_input(
        "Enter Value",
        value=1.0,
        format="%.10g",
        key="converter_value",
    )

    from_unit = st.selectbox(
        "Convert From",
        units,
        key="converter_from",
    )

with col2:
    to_unit = st.selectbox(
        "Convert To",
        units,
        index=min(1, len(units) - 1),
        key="converter_to",
    )

st.divider()


# ============================================================
# CONVERSION ACTIONS
# ============================================================

convert_col, all_col = st.columns(2)

with convert_col:
    convert_clicked = st.button(
        "Convert",
        type="primary",
        use_container_width=True,
    )

with all_col:
    convert_all_clicked = st.button(
        "Convert to All Units",
        use_container_width=True,
    )


# ============================================================
# SINGLE CONVERSION
# ============================================================

if convert_clicked:
    try:
        result = UnitConverter.convert(
            value,
            category,
            from_unit,
            to_unit,
        )
        HistoryService.save(
            f"{category}: {value} {from_unit} to {to_unit}",
            result,
            source="Unit Converter",
        )

        st.success("Conversion completed successfully.")

        st.metric(
            label=f"Result in {to_unit}",
            value=f"{result:.12g}",
        )

        st.caption(
            f"{value:.12g} {from_unit} = "
            f"{result:.12g} {to_unit}"
        )

    except (ValueError, TypeError, OverflowError) as exc:
        st.error(str(exc))


# ============================================================
# CONVERT TO ALL UNITS
# ============================================================

if convert_all_clicked:
    try:
        results = UnitConverter.convert_all(
            value,
            category,
            from_unit,
        )

        HistoryService.save(
            f"{category}: {value} {from_unit} to all units",
            results,
            source="Unit Converter",
        )

        st.success("All conversions completed successfully.")

        st.subheader("Conversion Results")

        result_data = [
            {
                "Unit": unit,
                "Converted Value": f"{result:.12g}",
            }
            for unit, result in results.items()
        ]

        st.dataframe(
            result_data,
            use_container_width=True,
            hide_index=True,
        )

    except (ValueError, TypeError, OverflowError) as exc:
        st.error(str(exc))


# ============================================================
# INFORMATION
# ============================================================

with st.expander("About this converter"):
    st.markdown(
        """
        **Supported categories:**

        - Length
        - Mass
        - Temperature
        - Area
        - Volume
        - Time
        - Speed
        - Pressure
        - Energy
        - Power
        - Frequency
        - Force
        - Angle

        Temperature conversions account for different zero points.
        Other categories use standard conversion factors.
        """
    )
