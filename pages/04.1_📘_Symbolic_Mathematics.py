import streamlit as st
from sympy import pretty
from services.history_service import HistoryService
from symbolic.parser import SymbolicParser
from symbolic.formatter import SymbolicFormatter
from symbolic.algebra import AlgebraEngine
from symbolic.calculus import CalculusEngine
from symbolic.equations import EquationEngine


st.title("📘 Symbolic Mathematics")
st.caption("Algebra, calculus, equation solving and symbolic expression manipulation.")

st.divider()


def display_result(result):
    """Display a symbolic result in readable and LaTeX formats."""
    st.success("Operation completed successfully.")

    st.subheader("Result")

    try:
        latex_result = SymbolicFormatter.to_latex(result)
        st.latex(latex_result)
    except Exception:
        st.code(str(result))

    with st.expander("View plain-text representation"):
        st.code(SymbolicFormatter.to_string(result))

    with st.expander("View pretty representation"):
        st.code(SymbolicFormatter.format(result))


def show_error(error):
    st.error(str(error))


algebra_tab, calculus_tab, equation_tab = st.tabs(
    ["Algebra", "Calculus", "Equation Solver"]
)


# ============================================================
# ALGEBRA
# ============================================================

with algebra_tab:

    st.subheader("Algebra Operations")

    algebra_operation = st.selectbox(
        "Select operation",
        [
            "Simplify",
            "Expand",
            "Factor",
            "Collect",
            "Substitute",
            "Combine Fractions",
            "Cancel Fractions",
        ],
        key="algebra_operation",
    )

    expression = st.text_input(
        "Mathematical expression",
        value="x^2 + 2*x + 1",
        key="algebra_expression",
        help="Use x^2 for powers and 2x for implicit multiplication.",
    )

    variable = None
    replacement = None

    if algebra_operation == "Collect":
        variable = st.text_input(
            "Variable to collect",
            value="x",
            key="collect_variable",
        )

    elif algebra_operation == "Substitute":
        col1, col2 = st.columns(2)

        with col1:
            variable = st.text_input(
                "Variable",
                value="x",
                key="substitute_variable",
            )

        with col2:
            replacement = st.text_input(
                "Replacement value",
                value="2",
                key="substitute_value",
            )

    if st.button("Calculate", key="algebra_calculate", type="primary"):
        
        history_expression = (
            f"{algebra_operation}: {expression}"
            )

        if variable:
            history_expression += f", Variable={variable}"

        if replacement:
            history_expression += f", Replacement={replacement}"
        try:
            if algebra_operation == "Simplify":
                result = AlgebraEngine.simplify(expression)

            elif algebra_operation == "Expand":
                result = AlgebraEngine.expand(expression)

            elif algebra_operation == "Factor":
                result = AlgebraEngine.factor(expression)

            elif algebra_operation == "Collect":
                result = AlgebraEngine.collect(expression, variable)

            elif algebra_operation == "Substitute":
                result = AlgebraEngine.substitute(
                    expression,
                    variable,
                    replacement,
                )

            elif algebra_operation == "Combine Fractions":
                result = AlgebraEngine.combine(expression)

            else:
                result = AlgebraEngine.cancel(expression)

            HistoryService.save(
                history_expression,
                result,
                source="Symbolic",
            )
            
            display_result(result)

        except Exception as error:
            show_error(error)


# ============================================================
# CALCULUS
# ============================================================

with calculus_tab:

    st.subheader("Calculus Operations")

    calculus_operation = st.selectbox(
        "Select operation",
        [
            "Differentiation",
            "Integration",
            "Definite Integration",
            "Limit",
            "Taylor Series",
        ],
        key="calculus_operation",
    )

    calculus_expression = st.text_input(
        "Expression",
        value="x^3 + 2*x",
        key="calculus_expression",
    )

    calculus_variable = st.text_input(
        "Variable",
        value="x",
        key="calculus_variable",
    )
        
    if calculus_operation == "Differentiation":

        derivative_order = st.number_input(
            "Derivative order",
            min_value=1,
            max_value=10,
            value=1,
            step=1,
        )

    elif calculus_operation == "Definite Integration":

        col1, col2 = st.columns(2)

        with col1:
            lower_bound = st.text_input(
                "Lower limit",
                value="0",
                key="lower_bound",
            )

        with col2:
            upper_bound = st.text_input(
                "Upper limit",
                value="1",
                key="upper_bound",
            )

    elif calculus_operation == "Limit":

        limit_point = st.text_input(
            "Approaching point",
            value="0",
            key="limit_point",
        )

        limit_direction = st.selectbox(
            "Direction",
            ["+-", "+", "-"],
            format_func=lambda x: {
                "+-": "Both sides",
                "+": "Right-hand limit",
                "-": "Left-hand limit",
            }[x],
        )

    elif calculus_operation == "Taylor Series":

        col1, col2 = st.columns(2)

        with col1:
            series_point = st.text_input(
                "Expansion point",
                value="0",
                key="series_point",
            )

        with col2:
            series_order = st.number_input(
                "Series order",
                min_value=1,
                max_value=20,
                value=6,
                step=1,
            )

    if st.button("Calculate", key="calculus_calculate", type="primary"):
        
        history_expression = (
                f"{calculus_operation}: "
                f"{calculus_expression}, Variable={calculus_variable}"
            )
        
        if calculus_operation == "Differentiation":
            history_expression += (
                f", Order={int(derivative_order)}"
            )
        
        elif calculus_operation == "Definite Integration":
            history_expression += (
                f", Bounds=({lower_bound}, {upper_bound})"
            )
        
        elif calculus_operation == "Limit":
            history_expression += (
                f", Point={limit_point}, Direction={limit_direction}"
            )
        
        elif calculus_operation == "Taylor Series":
            history_expression += (
                f", Point={series_point}, Order={int(series_order)}"
            )

        try:
            if calculus_operation == "Differentiation":

                result = CalculusEngine.differentiate(
                    calculus_expression,
                    calculus_variable,
                    int(derivative_order),
                )

            elif calculus_operation == "Integration":

                result = CalculusEngine.integrate(
                    calculus_expression,
                    calculus_variable,
                )

            elif calculus_operation == "Definite Integration":

                result = CalculusEngine.definite_integral(
                    calculus_expression,
                    calculus_variable,
                    lower_bound,
                    upper_bound,
                )

            elif calculus_operation == "Limit":

                result = CalculusEngine.calculate_limit(
                    calculus_expression,
                    calculus_variable,
                    limit_point,
                    limit_direction,
                )

            else:

                result = CalculusEngine.taylor_series(
                    calculus_expression,
                    calculus_variable,
                    series_point,
                    int(series_order),
                )

            HistoryService.save(
                history_expression,
                result,
                source="Symbolic",
            )
            
            display_result(result)

        except Exception as error:
            show_error(error)


# ============================================================
# EQUATION SOLVER
# ============================================================

with equation_tab:

    st.subheader("Equation Solver")

    equation_operation = st.selectbox(
        "Select solver",
        [
            "Single Equation",
            "Linear System",
            "Nonlinear System",
            "Polynomial Roots",
        ],
        key="equation_operation",
    )

    if equation_operation == "Single Equation":

        equation = st.text_input(
            "Equation",
            value="x^2 - 5*x + 6 = 0",
            key="single_equation",
        )

        solving_variable = st.text_input(
            "Solve for",
            value="x",
            key="single_variable",
        )

    elif equation_operation in ["Linear System", "Nonlinear System"]:

        equations_text = st.text_area(
            "Enter equations (one per line)",
            value="x + y = 5\nx - y = 1",
            height=120,
            key="system_equations",
        )

        variables_text = st.text_input(
            "Variables (comma-separated)",
            value="x, y",
            key="system_variables",
        )

    else:

        polynomial = st.text_input(
            "Polynomial expression",
            value="x^2 - 4",
            key="root_polynomial",
        )

        root_variable = st.text_input(
            "Variable",
            value="x",
            key="root_variable",
        )

    if st.button("Solve", key="equation_solve", type="primary"):
        if equation_operation == "Single Equation":
            history_expression = (
                f"{equation_operation}: {equation}, "
                f"Variable={solving_variable}"
            )

        elif equation_operation in ["Linear System", "Nonlinear System"]:
            history_expression = (
                f"{equation_operation}: {equations_text}, "
                f"Variables={variables_text}"
            )

        else:
            history_expression = (
                f"{equation_operation}: {polynomial}, "
                f"Variable={root_variable}"
            )
            
        try:
            if equation_operation == "Single Equation":

                result = EquationEngine.solve_equation(
                    equation,
                    solving_variable,
                )

            elif equation_operation in ["Linear System", "Nonlinear System"]:

                equations = [
                    item.strip()
                    for item in equations_text.splitlines()
                    if item.strip()
                ]

                variables = [
                    item.strip()
                    for item in variables_text.split(",")
                    if item.strip()
                ]

                if equation_operation == "Linear System":

                    result = EquationEngine.solve_system(
                        equations,
                        variables,
                    )

                else:

                    result = EquationEngine.solve_nonlinear_system(
                        equations,
                        variables,
                    )

            else:

                result = EquationEngine.find_roots(
                    polynomial,
                    root_variable,
                )

            HistoryService.save(
                history_expression,
                result,
                source="Symbolic",
            )
            
            display_result(result)

        except Exception as error:
            show_error(error)


st.divider()

st.caption(
    "Engineering Calculator Suite | Symbolic Mathematics Module"
)
