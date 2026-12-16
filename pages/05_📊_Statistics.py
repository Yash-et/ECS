import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from stats.engine import StatisticsEngine
from services.history_service import HistoryService

st.title("📊 Statistics Calculator")
st.caption("Descriptive statistics, probability analysis and regression.")
st.divider()

def parse_dataset(raw):
    try:
        values = [
            float(value.strip())
            for value in raw.replace("\n", ",").split(",")
            if value.strip()
        ]
    except ValueError as exc:
        raise ValueError("Enter valid comma-separated numeric values.") from exc

    if not values:
        raise ValueError("Please enter at least one data point.")

    return values


def display_table(data):
    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True,
    )


descriptive_tab, frequency_tab, analysis_tab = st.tabs(
    ["Descriptive Statistics", "Frequency & Distribution", "Correlation & Regression"]
)


with descriptive_tab:
    st.subheader("Descriptive Statistics")

    dataset_input = st.text_area(
        "Enter dataset",
        value="10, 20, 30, 40, 50, 60, 70",
        key="descriptive_data",
    )

    sample = st.checkbox(
        "Calculate sample variance and standard deviation",
        value=False,
    )

    if st.button("Calculate Statistics", type="primary"):
        try:
            data = parse_dataset(dataset_input)
            result = StatisticsEngine.descriptive_statistics(
                data,
                sample=sample,
            )
            HistoryService.save(
                f"Descriptive Statistics: Dataset={data}, Sample={sample}",
                result,
                source="Statistics",
            )

            st.success("Statistics calculated.")

            metric_names = [
                ("Count", "count"),
                ("Sum", "sum"),
                ("Mean", "mean"),
                ("Median", "median"),
                ("Minimum", "minimum"),
                ("Maximum", "maximum"),
                ("Range", "range"),
                ("Variance", "variance"),
                ("Standard Deviation", "standard_deviation"),
                ("Q1", "q1"),
                ("Q2", "q2"),
                ("Q3", "q3"),
                ("IQR", "iqr"),
            ]

            for start in range(0, len(metric_names), 3):
                columns = st.columns(3)

                for column, (label, key) in zip(
                    columns,
                    metric_names[start:start + 3],
                ):
                    column.metric(label, f"{result[key]:.6g}")

            st.write("**Mode(s):**", result["mode"])

        except Exception as error:
            st.error(str(error))


with frequency_tab:
    st.subheader("Frequency Distribution")

    frequency_input = st.text_area(
        "Enter dataset",
        value="10, 20, 20, 30, 30, 30, 40, 40",
        key="frequency_data",
    )

    if st.button("Generate Distribution", type="primary"):
        try:
            data = parse_dataset(frequency_input)
            result = StatisticsEngine.frequency_distribution(data)
            HistoryService.save(
                f"Frequency Distribution: Dataset={data}",
                result,
                source="Statistics",
            )
            display_table(result)

            percentile_value = st.number_input(
                "Percentile",
                min_value=0.0,
                max_value=100.0,
                value=50.0,
                step=5.0,
            )

            percentile_result = StatisticsEngine.percentile(
                data,
                percentile_value,
            )

            st.metric(
                f"{percentile_value:g}th Percentile",
                f"{percentile_result:.6g}",
            )

            st.subheader("Z-Scores")

            try:
                zscores = StatisticsEngine.z_scores(data)
                display_table([
                    {"Value": value, "Z-Score": score}
                    for value, score in zip(data, zscores)
                ])
            except ValueError as error:
                st.info(str(error))

            st.subheader("Outlier Detection")
            
            multiplier = st.number_input(
                "IQR multiplier",
                min_value=0.1,
                max_value=5.0,
                value=1.5,
                step=0.1,
            )

            outlier_result = StatisticsEngine.detect_outliers(
                data,
                multiplier=multiplier,
            )
            
            st.write(
                f"Lower bound: {outlier_result['lower_bound']:.6g}"
            )
            st.write(
                f"Upper bound: {outlier_result['upper_bound']:.6g}"
            )
            st.write("Outliers:", outlier_result["outliers"])

        except Exception as error:
            st.error(str(error))


with analysis_tab:
    st.subheader("Bivariate Analysis")

    x_input = st.text_area(
        "X dataset",
        value="1, 2, 3, 4, 5",
        key="analysis_x",
    )

    y_input = st.text_area(
        "Y dataset",
        value="2, 4, 6, 8, 10",
        key="analysis_y",
    )
    
    covariance_type = st.radio(
        "Covariance type",
        ["Population", "Sample"],
        horizontal=True,
    )

    if st.button("Analyze Relationship", type="primary"):
        try:
            x_data = parse_dataset(x_input)
            y_data = parse_dataset(y_input)

            covariance = StatisticsEngine.covariance(
                x_data,
                y_data,
                sample=(covariance_type == "Sample"),
            )
            correlation = StatisticsEngine.correlation(x_data, y_data)
            regression = StatisticsEngine.linear_regression(
                x_data,
                y_data,
            )
            HistoryService.save(
                (
                    f"Correlation & Regression: "
                    f"X={x_data}, Y={y_data}, "
                    f"Covariance Type={covariance_type}"
                ),
                {
                    "covariance": covariance,
                    "correlation": correlation,
                    "regression": regression,
                },
                source="Statistics",
            )

            st.subheader("Results")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Covariance", f"{covariance:.6g}")
            col2.metric("Correlation", f"{correlation:.6g}")
            col3.metric("R-squared", f"{regression['r_squared']:.6g}")
            col4.metric("Slope", f"{regression['slope']:.6g}")
            st.write(
                f"**Regression equation:** "
                f"y = {regression['slope']:.6g}x "
                f"+ {regression['intercept']:.6g}"
            )

            # Linear Regression Visualization
            figure = go.Figure()

            figure.add_trace(
                go.Scatter(
                    x=x_data,
                    y=y_data,
                    mode="markers",
                    name="Observed values",
                )
            )

            sorted_indices = sorted(
                range(len(x_data)),
                key=lambda index: x_data[index],
            )

            figure.add_trace(
                go.Scatter(
                    x=[x_data[i] for i in sorted_indices],
                    y=[regression["predictions"][i] for i in sorted_indices],
                    mode="lines",
                    name="Regression line",
                )
            )

            figure.update_layout(
                title="Linear Regression",
                xaxis_title="X",
                yaxis_title="Y",
                template="plotly_white",
            )

            st.plotly_chart(figure, use_container_width=True)
            display_table([
                {
                    "X": x,
                    "Actual Y": actual,
                    "Predicted Y": predicted,
                }
                for x, actual, predicted in zip(
                    x_data,
                    y_data,
                    regression["predictions"],
                )
            ])

        except Exception as error:
            st.error(str(error))


st.divider()
st.caption("Engineering Calculator Suite | Statistics Module")
