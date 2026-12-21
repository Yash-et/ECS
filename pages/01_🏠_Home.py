
import streamlit as st


# --------------------------------------------------
# ECS v1.0 — Home
# --------------------------------------------------

st.set_page_config(
    page_title="ECS | Engineering Calculator Suite",
    page_icon="🧮",
    layout="wide",
)

# Hero section
st.title("🧮 Engineering Calculator Suite")
st.caption("ECS v1.0 | Engineering, Mathematics & Computational Tools")

with st.container(border=True):
    st.subheader("One suite. Multiple engineering tools.")

    st.markdown(
        """
        ECS is a modular engineering and mathematics application
        designed to bring scientific computation, symbolic mathematics,
        graphing, statistics, finance, programming utilities and
        AI-assisted problem solving into one unified workspace.

        Explore the available modules using the sidebar.
        """
    )

    st.success("ECS v1.0 - Core module implementation completed.")

# Overview metrics
st.divider()

metric_cols = st.columns(3)

with metric_cols[0]:
    st.metric("Functional Modules", "10")

with metric_cols[1]:
    st.metric("Automated Tests", "302")

with metric_cols[2]:
    st.metric("Application", "ECS v1.0")

# Module directory
st.divider()
st.header("Explore ECS Modules")
st.caption("Select a module from the sidebar to get started.")

modules = [
    (
        "🔬 Scientific Calculator",
        "Evaluate scientific expressions and mathematical functions with precision control.",
    ),
    (
        "📈 Graphing Calculator",
        "Plot multiple mathematical functions using interactive graphs.",
    ),
    (
        "🧮 Matrix Calculator",
        "Perform matrix operations, decompositions and solve linear systems.",
    ),
    (
        "∑ Symbolic Mathematics",
        "Simplify, factor, expand, differentiate, integrate and solve equations.",
    ),
    (
        "📊 Statistics",
        "Explore descriptive statistics, distributions, correlation and regression.",
    ),
    (
        "💰 Finance",
        "Calculate interest, EMI, present and future values, CAGR and loan schedules.",
    ),
    (
        "💻 Programmer Calculator",
        "Work with number bases, bitwise operations and IEEE-754 representations.",
    ),
    (
        "📐 Unit Converter",
        "Convert units across supported engineering and scientific categories.",
    ),
    (
        "🤖 AI Assistant",
        "Get AI-assisted explanations and deterministic symbolic mathematics support.",
    ),
    (
        "🕘 History",
        "Review previous calculations and use supported history export features.",
    ),
]

columns = st.columns(3)

for index, (name, description) in enumerate(modules):
    with columns[index % 3]:
        with st.container(border=True):
            st.markdown(f"**{name}**")
            st.caption(description)

# Getting started
st.divider()

with st.container(border=True):
    st.subheader("🚀 Getting Started")
    st.markdown(
        """
        1. Open the sidebar using the navigation menu.
        2. Select the calculator or engineering module you need.
        3. Enter your inputs and perform your calculations.
        4. Visit History to review supported saved calculations.
        """
    )

# Technology and project information
st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Technology Stack")
    st.markdown(
        """
        - Python
        - Streamlit
        - NumPy and Pandas
        - SymPy and SciPy
        - Plotly
        - SQLite
        - Pytest
        """
    )

with right:
    st.subheader("Project Information")
    st.markdown(
        """
        - **Project:** Engineering Calculator Suite
        - **Version:** 1.0
        - **Architecture:** Modular
        - **Testing:** 302 tests passed in the latest verified regression
        - **Status:** Final release preparation
        """
    )

st.divider()

st.caption(
    "Engineering Calculator Suite (ECS) | "
    "Built for scientific, mathematical and engineering computation."
)
