
import streamlit as st
import plotly.graph_objects as go

from graphing.engine import GraphingEngine
from services.history_service import HistoryService


st.set_page_config(
    page_title="Graphing Calculator",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Graphing Calculator")
st.caption("Plot and compare multiple mathematical functions.")
st.divider()


if "graph_functions" not in st.session_state:
    st.session_state.graph_functions = [
        {"id": 1, "expression": "x**2"}
    ]

# Migrate the previous string-based session state.
if (
    st.session_state.graph_functions
    and isinstance(st.session_state.graph_functions[0], str)
):
    migrated_functions = []

    for index, expression in enumerate(
        st.session_state.graph_functions
    ):
        previous_key = f"graph_function_{index}"

        migrated_functions.append({
            "id": index + 1,
            "expression": st.session_state.get(
                previous_key,
                expression,
            ),
        })

    st.session_state.graph_functions = migrated_functions

if "graph_next_id" not in st.session_state:
    st.session_state.graph_next_id = (
        max(
            function["id"]
            for function in st.session_state.graph_functions
        ) + 1
    )

if "graph_results" not in st.session_state:
    st.session_state.graph_results = []

# Migrate widget values from the previous stable-ID version.
for function in st.session_state.graph_functions:
    old_key = f"graph_function_{function['id']}"
    new_key = f"graph_function_input_{function['id']}"

    if new_key not in st.session_state and old_key in st.session_state:
        st.session_state[new_key] = st.session_state[old_key]


# if "graph_functions" not in st.session_state:
#     st.session_state.graph_functions = [
#         {"id": 1, "expression": "x**2"}
#     ]

# if "graph_next_id" not in st.session_state:
#     st.session_state.graph_next_id = 2

# if "graph_results" not in st.session_state:
#     st.session_state.graph_results = []


st.subheader("Function Inputs")

with st.form("graphing_form"):

    function_inputs = []

    for index, function in enumerate(
        st.session_state.graph_functions,
        start=1,
    ):
        #key = f"graph_function_{function['id']}"
        key = f"graph_function_input_{function['id']}"

        if key not in st.session_state:
            st.session_state[key] = function["expression"]

        expression = st.text_input(
            f"Function {index}",
            key=key,
            placeholder="Example: sin(x), x**2, 2*x + 1",
        )

        function_inputs.append(expression)

    st.divider()
    st.subheader("Graph Settings")

    col1, col2, col3 = st.columns(3)

    with col1:
        x_min = st.number_input(
            "Minimum X",
            value=-10.0,
        )

    with col2:
        x_max = st.number_input(
            "Maximum X",
            value=10.0,
        )

    with col3:
        points = st.number_input(
            "Plot Points",
            min_value=100,
            max_value=5000,
            value=1000,
            step=100,
        )

    st.divider()

    add_col, remove_col, generate_col = st.columns(3)

    with add_col:
        add_clicked = st.form_submit_button(
            "➕ Add Function",
            disabled=len(st.session_state.graph_functions) >= 5,
            use_container_width=True,
        )

    with remove_col:
        remove_clicked = st.form_submit_button(
            "➖ Remove Last Function",
            disabled=len(st.session_state.graph_functions) <= 1,
            use_container_width=True,
        )

    with generate_col:
        submitted = st.form_submit_button(
            "📈 Generate Graph",
            type="primary",
            use_container_width=True,
        )


if add_clicked:
    function_id = st.session_state.graph_next_id

    st.session_state.graph_functions.append({
        "id": function_id,
        "expression": "",
    })

    st.session_state.graph_next_id += 1
    st.rerun()


if remove_clicked:
    st.session_state.graph_functions.pop()
    st.rerun()


if submitted:

    results = []
    errors = []

    for index, expression in enumerate(
        function_inputs,
        start=1,
    ):

        if not expression.strip():
            continue

        try:
            x_values, y_values = GraphingEngine.generate_plot_data(
                expression,
                x_min=x_min,
                x_max=x_max,
                points=int(points),
            )

            results.append({
                "expression": expression,
                "x": x_values,
                "y": y_values,
            })

        except ValueError as exc:
            errors.append(f"Function {index}: {exc}")

    if not any(expression.strip() for expression in function_inputs):
        st.error("Enter at least one mathematical function.")

    else:
        st.session_state.graph_results = results

        for error in errors:
            st.error(error)

        if results:

            for result in results:
                history_result = (
                    f"Graph generated successfully\n"
                    f"Range: {x_min} to {x_max}\n"
                    f"Points: {int(points)}"
                )

                HistoryService.save(
                    result["expression"],
                    history_result,
                    source="Graphing",
                )

            st.success(
                f"Successfully plotted {len(results)} function(s)."
            )


if st.session_state.graph_results:

    st.divider()
    st.subheader("Interactive Graph")

    figure = go.Figure()

    for result in st.session_state.graph_results:

        figure.add_trace(
            go.Scatter(
                x=result["x"],
                y=result["y"],
                mode="lines",
                name=f"y = {result['expression']}",
                connectgaps=False,
            )
        )

    figure.update_layout(
        title="Function Comparison",
        xaxis_title="X",
        yaxis_title="Y",
        template="plotly_white",
        hovermode="x unified",
        height=600,
        legend_title="Functions",
    )

    figure.update_xaxes(showgrid=True, zeroline=True)
    figure.update_yaxes(showgrid=True, zeroline=True)

    st.plotly_chart(
        figure,
        use_container_width=True,
    )

    st.subheader("Plotted Functions")

    for index, result in enumerate(
        st.session_state.graph_results,
        start=1,
    ):
        st.write(f"**Function {index}:**")
        st.code(f"y = {result['expression']}")
