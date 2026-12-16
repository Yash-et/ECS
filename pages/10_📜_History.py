import streamlit as st
from services.history_service import HistoryService
from services.export_service import ExportService

st.title("📜 Calculation History")

all_history = HistoryService.get_all()

if not all_history:
    st.info("No calculations recorded yet.")

else:
    sources = sorted({row[4] for row in all_history})

    col1, col2 = st.columns(2)

    with col1:
        search = st.text_input(
            "Search expressions or results",
            placeholder="e.g. factorial(5), 120",
        )

    with col2:
        source = st.selectbox(
            "Filter by module",
            ["All"] + sources,
        )

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "From date",
            value=None,
        )

    with col2:
        end_date = st.date_input(
            "To date",
            value=None,
        )

    if start_date and end_date and start_date > end_date:
        st.warning("Start date cannot be after end date.")
        history = []

    else:
        history = HistoryService.get_all(
            search=search,
            source=source,
            start_date=start_date,
            end_date=end_date,
        )

    st.divider()

    st.subheader(f"Results: {len(history)}")

    if history:
        for entry_id, expression, result, timestamp, module in history:

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:
                    st.markdown(f"**{expression}**")
                    st.code(result)
                    st.caption(
                        f"{module} · {timestamp} · ID: {entry_id}"
                    )

                with col2:
                    if st.button(
                        "Delete",
                        key=f"delete_{entry_id}",
                        use_container_width=True,
                    ):
                        HistoryService.delete(entry_id)
                        st.rerun()

        st.download_button(
            "Download CSV",
            data=ExportService.export(history),
            file_name="history.csv",
            mime="text/csv",
            use_container_width=True,
        )

    else:
        st.info("No matching calculations found.")

    st.divider()

    if "confirm_clear_history" not in st.session_state:
        st.session_state.confirm_clear_history = False

    if not st.session_state.confirm_clear_history:

        if st.button("Clear All History", type="secondary"):
            st.session_state.confirm_clear_history = True
            st.rerun()

    else:
        st.warning(
            "Are you sure you want to permanently delete all history?"
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Confirm Clear", type="primary"):
                HistoryService.clear()
                st.session_state.confirm_clear_history = False
                st.success("History cleared.")
                st.rerun()

        with col2:
            if st.button("Cancel"):
                st.session_state.confirm_clear_history = False
                st.rerun()
