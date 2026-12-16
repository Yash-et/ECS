import numpy as np
import pandas as pd
import streamlit as st
from services.history_service import HistoryService
from core.matrix import MatrixEngine

st.set_page_config(page_title="Matrix Calculator", page_icon="📐", layout="wide")

st.title("📐 Matrix Calculator")
st.caption("Perform matrix operations, decompositions, and solve linear systems.")

st.divider()

def matrix_input(label, key, rows=2, cols=2):
    st.subheader(label)

    row_col, col_col = st.columns(2)

    with row_col:
        row_count = st.number_input(
            f"{label} rows",
            min_value=1,
            max_value=10,
            value=rows,
            key=f"{key}_rows",
        )

    with col_col:
        col_count = st.number_input(
            f"{label} columns",
            min_value=1,
            max_value=10,
            value=cols,
            key=f"{key}_cols",
        )

    values = []

    for i in range(int(row_count)):
        columns = st.columns(int(col_count))
        row = []

        for j, column in enumerate(columns):
            with column:
                value = st.number_input(
                    f"{label}[{i + 1},{j + 1}]",
                    value=0.0,
                    key=f"{key}_{i}_{j}",
                    format="%.4f",
                )
                row.append(value)

        values.append(row)

    return np.array(values, dtype=float)


def display_matrix(matrix, label="Result"):
    st.subheader(label)
    st.dataframe(
        pd.DataFrame(np.asarray(matrix)),
        hide_index=True,
        use_container_width=True,
    )


operation = st.selectbox(
    "Select operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Scalar Multiplication",
        "Transpose",
        "Determinant",
        "Inverse",
        "Rank",
        "LU Decomposition",
        "Solve Linear System",
    ],
)

st.divider()

if operation in ["Addition", "Subtraction", "Multiplication"]:
    col1, col2 = st.columns(2)

    with col1:
        matrix_a = matrix_input("Matrix A", "matrix_a")

    with col2:
        matrix_b = matrix_input("Matrix B", "matrix_b")
    
    history_expression = (
        f"{operation}: A={matrix_a.tolist()}, B={matrix_b.tolist()}"
    )

elif operation == "Scalar Multiplication":
    matrix_a = matrix_input("Matrix A", "matrix_a")
    scalar = st.number_input("Scalar", value=1.0)
    history_expression = (
        f"{operation}: A={matrix_a.tolist()}, Scalar={scalar}"
    )

elif operation in ["Transpose", "Determinant", "Inverse", "Rank", "LU Decomposition"]:
    matrix_a = matrix_input("Matrix A", "matrix_a")
    history_expression = f"{operation}: A={matrix_a.tolist()}"

elif operation == "Solve Linear System":
    matrix_a = matrix_input("Coefficient Matrix A", "matrix_a")
    vector_b = st.text_input(
        "Right-hand side vector B (comma-separated)",
        value="1, 2",
    )
    history_expression = (
            f"{operation}: A={matrix_a.tolist()}, B={vector_b}"
        )

if st.button("Calculate", type="primary", use_container_width=True):
    try:
        if operation == "Addition":
            result = MatrixEngine.add(matrix_a, matrix_b)
            display_matrix(result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Subtraction":
            result = MatrixEngine.subtract(matrix_a, matrix_b)
            display_matrix(result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Multiplication":
            result = MatrixEngine.multiply(matrix_a, matrix_b)
            display_matrix(result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Scalar Multiplication":
            result = MatrixEngine.scalar_multiply(matrix_a, scalar)
            display_matrix(result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Transpose":
            result = MatrixEngine.transpose(matrix_a)
            display_matrix(result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Determinant":
            result = MatrixEngine.determinant(matrix_a)
            st.metric("Determinant", f"{result:.6g}")
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
            
        elif operation == "Inverse":
            result = MatrixEngine.inverse(matrix_a)
            display_matrix(result, "Inverse Matrix")
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )

        elif operation == "Rank":
            result = MatrixEngine.rank(matrix_a)
            st.metric("Matrix Rank", result)
            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )

        elif operation == "LU Decomposition":
            result = MatrixEngine.lu_decomposition(matrix_a)

            col1, col2, col3 = st.columns(3)

            with col1:
                display_matrix(result["P"], "Permutation Matrix (P)")

            with col2:
                display_matrix(result["L"], "Lower Triangular (L)")

            with col3:
                display_matrix(result["U"], "Upper Triangular (U)")

            HistoryService.save(
                        history_expression,
                        result,
                        source="Matrix",
                    )
        elif operation == "Solve Linear System":
            try:
                vector = [float(value.strip()) for value in vector_b.split(",")]
            except ValueError:
                raise ValueError("Enter a valid comma-separated numeric vector.")

            result = MatrixEngine.solve(matrix_a, vector)
            st.subheader("Solution")
            st.dataframe(
                pd.DataFrame({"Variable": [f"x{i + 1}" for i in range(len(result))],
                              "Value": result}),
                hide_index=True,
                use_container_width=True,
            )
    
        HistoryService.save(
            history_expression,
            result,
            source="Matrix",
        )
            
    except ValueError as error:
        st.error(str(error))

    except Exception as error:
        st.error(f"Calculation failed: {error}")
