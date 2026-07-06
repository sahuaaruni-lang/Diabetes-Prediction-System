import streamlit as st
from utils.database import (
    get_history,
    search_patient,
    delete_record
)

st.set_page_config(
    page_title="Patient History",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Patient History")

st.write("View, Search and Download Previous Predictions")

st.divider()

# -----------------------
# Search
# -----------------------

search = st.text_input("🔍 Search Patient Name")

if search:

    df = search_patient(search)

else:

    df = get_history()

# -----------------------
# No Data
# -----------------------

if df.empty:

    st.warning("No Records Found")

else:

    st.success(f"{len(df)} Record(s) Found")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    # -----------------------
    # Download CSV
    # -----------------------

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download CSV Report",
        csv,
        "Patient_History.csv",
        "text/csv",
        use_container_width=True
    )

    st.divider()

    # -----------------------
    # Delete Record
    # -----------------------

    st.subheader("🗑 Delete Record")

    record_id = st.number_input(
        "Enter Record ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Record"):

        delete_record(record_id)

        st.success("Record Deleted Successfully")

        st.rerun()