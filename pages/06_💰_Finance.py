import streamlit as st
import pandas as pd
from finance.engine import FinanceEngine
from services.history_service import HistoryService

st.title("💰 Finance Calculator")
st.caption("Interest, loan, investment and financial planning calculations.")
st.divider()

interest_tab, loan_tab, investment_tab = st.tabs(
    ["Interest Calculator", "Loan Calculator", "Investment Calculator"]
)

with interest_tab:
    st.subheader("Simple & Compound Interest")

    principal = st.number_input(
        "Principal Amount",
        min_value=0.01,
        value=10000.0,
        step=1000.0,
        key="interest_principal",
    )

    annual_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=5.0,
        step=0.5,
        key="interest_rate",
    )

    time_years = st.number_input(
        "Time (Years)",
        min_value=0.0,
        value=2.0,
        step=0.5,
        key="interest_time",
    )

    interest_type = st.radio(
        "Interest Type",
        ["Simple Interest", "Compound Interest"],
        horizontal=True,
    )

    frequency = 1

    if interest_type == "Compound Interest":
        frequency = st.selectbox(
            "Compounding Frequency",
            options=[1, 2, 4, 12, 365],
            format_func=lambda value: {
                1: "Annually",
                2: "Half-yearly",
                4: "Quarterly",
                12: "Monthly",
                365: "Daily",
            }[value],
        )

    if st.button("Calculate Interest", type="primary"):
        try:
            if interest_type == "Simple Interest":
                result = FinanceEngine.simple_interest(
                    principal, annual_rate, time_years
                )
            else:
                result = FinanceEngine.compound_interest(
                    principal, annual_rate, time_years, frequency
                )

            HistoryService.save(
                (
                    f"{interest_type}: Principal={principal}, "
                    f"Rate={annual_rate}%, Years={time_years}, "
                    f"Frequency={frequency}"
                ),
                result,
                source="Finance",
            )
            
            col1, col2, col3 = st.columns(3)

            col1.metric("Principal", f"{result['principal']:,.2f}")
            col2.metric("Interest", f"{result['interest']:,.2f}")
            col3.metric("Total Amount", f"{result['total_amount']:,.2f}")

        except ValueError as error:
            st.error(str(error))


with loan_tab:
    st.subheader("EMI & Loan Amortization")

    loan_amount = st.number_input(
        "Loan Amount",
        min_value=0.01,
        value=500000.0,
        step=10000.0,
    )

    loan_rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=8.5,
        step=0.25,
    )

    tenure_years = st.number_input(
        "Loan Tenure (Years)",
        min_value=0.1,
        value=5.0,
        step=0.5,
    )

    tenure_months = int(round(tenure_years * 12))

    if st.button("Calculate EMI", type="primary"):
        try:
            emi_result = FinanceEngine.emi(
                loan_amount, loan_rate, tenure_months
            )

            HistoryService.save(
                (
                    f"EMI : Loan ={loan_amount}, "
                    f"Rate={loan_rate}%, Tenure={tenure_years} years"
                ),
                emi_result,
                source="Finance",
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Monthly EMI", f"{emi_result['monthly_emi']:,.2f}")
            col2.metric("Total Interest", f"{emi_result['total_interest']:,.2f}")
            col3.metric("Total Payment", f"{emi_result['total_payment']:,.2f}")

        except ValueError as error:
            st.error(str(error))

    st.divider()
    st.subheader("Loan Amortization Schedule")

    if st.button("Generate Amortization Schedule"):
        try:
            result = FinanceEngine.loan_amortization(
                loan_amount, loan_rate, tenure_months
            )
            HistoryService.save(
                (
                    f"Loan Amortization: Loan={loan_amount}, "
                    f"Rate={loan_rate}%, Tenure={tenure_months} months"
                ),
                result,
                source="Finance",
            )
            schedule = pd.DataFrame(result["schedule"])

            st.dataframe(
                schedule.style.format({
                    "payment": "{:,.2f}",
                    "principal": "{:,.2f}",
                    "interest": "{:,.2f}",
                    "remaining_balance": "{:,.2f}",
                }),
                use_container_width=True,
                hide_index=True,
            )

            csv = schedule.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Amortization CSV",
                data=csv,
                file_name="loan_amortization.csv",
                mime="text/csv",
            )

        except ValueError as error:
            st.error(str(error))


with investment_tab:
    st.subheader("Present Value, Future Value & CAGR")

    investment_type = st.selectbox(
        "Calculation",
        [
            "Future Value",
            "Present Value",
            "CAGR",
        ],
    )

    if investment_type == "Future Value":
        present_value = st.number_input(
            "Present Investment Value",
            min_value=0.0,
            value=10000.0,
            step=1000.0,
        )

        rate = st.number_input(
            "Annual Growth Rate (%)",
            min_value=0.0,
            value=8.0,
            step=0.5,
        )

        years = st.number_input(
            "Investment Period (Years)",
            min_value=0.0,
            value=5.0,
            step=1.0,
        )

        if st.button("Calculate Future Value", type="primary"):
            try:
                result = FinanceEngine.future_value(
                    present_value, rate, years
                )
                st.metric("Future Value", f"{result:,.2f}")
                st.metric("Investment Gain", f"{result - present_value:,.2f}")
                HistoryService.save(
                    (
                        f"Future Value: Present Value={present_value}, "
                        f"Rate={rate}%, Years={years}"
                    ),
                    result,
                    source="Finance",
                )
            except ValueError as error:
                st.error(str(error))

    elif investment_type == "Present Value":
        future_value = st.number_input(
            "Future Amount",
            min_value=0.0,
            value=20000.0,
            step=1000.0,
        )

        rate = st.number_input(
            "Discount Rate (%)",
            min_value=0.0,
            value=8.0,
            step=0.5,
        )

        years = st.number_input(
            "Time Period (Years)",
            min_value=0.0,
            value=5.0,
            step=1.0,
        )

        if st.button("Calculate Present Value", type="primary"):
            try:
                result = FinanceEngine.present_value(
                    future_value, rate, years
                )
                st.metric("Present Value", f"{result:,.2f}")
                HistoryService.save(
                    (
                        f"Present Value: Future Value={future_value}, "
                        f"Rate={rate}%, Years={years}"
                    ),
                    result,
                    source="Finance",
                )
            except ValueError as error:
                st.error(str(error))

    else:
        beginning_value = st.number_input(
            "Beginning Value",
            min_value=0.01,
            value=10000.0,
            step=1000.0,
        )

        ending_value = st.number_input(
            "Ending Value",
            min_value=0.01,
            value=20000.0,
            step=1000.0,
        )

        years = st.number_input(
            "Investment Period (Years)",
            min_value=0.01,
            value=5.0,
            step=1.0,
        )

        if st.button("Calculate CAGR", type="primary"):
            try:
                result = FinanceEngine.cagr(
                    beginning_value, ending_value, years
                )
                st.metric("Compound Annual Growth Rate", f"{result:.4f}%")
                HistoryService.save(
                    (
                        f"CAGR: Beginning={beginning_value}, "
                        f"Ending={ending_value}, Years={years}"
                    ),
                    result,
                    source="Finance",
                )
            except ValueError as error:
                st.error(str(error))

st.divider()
st.caption("Engineering Calculator Suite | Finance Module")
