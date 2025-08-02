import streamlit as st
import pandas as pd
import io
from datetime import date

# Page configuration
st.set_page_config(page_title="Tipper Mileage Entry", layout="centered")

# Inject custom CSS styles
st.markdown(
    """
    <style>
        .reportview-container {
            background-color: #f0f2f6;
        }
        .main {
            background-color: #ffffff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #114B5F;
        }
        .stForm {
            background-color: #e0f2f7;
            padding: 20px !important;
            border-radius: 10px;
            box-shadow: 1px 1px 5px rgba(0,0,0,0.05);
        }
    </style>
    """,
    unsafe_allow_html=True
)

# App title
st.title("🚛 Tipper Mileage Entry Form")

# Initialize record storage
if 'records' not in st.session_state:
    st.session_state.records = []

# Define list of 5 tipper vehicles
tippers = ['MH12AB1234', 'MH12CD5678', 'MH12EF9012', 'MH12GH3456', 'MH12IJ7890']

# Data entry form
with st.form("entry_form"):
    st.subheader("📋 Daily Entry Form")

    col1, col2 = st.columns(2)

    with col1:
        entry_date = st.date_input("Date", value=date.today())
        vehicle = st.selectbox("Vehicle No", tippers)
        driver = st.text_input("Driver Name")

    with col2:
        trips = st.number_input("No. of Trips", min_value=0, step=1)
        odo_open = st.number_input("Odometer Opening (km)", min_value=0)
        odo_close = st.number_input("Odometer Closing (km)", min_value=0)
        diesel_open = st.number_input("Diesel Meter Opening (L)", min_value=0.0)
        diesel_close = st.number_input("Diesel Meter Closing (L)", min_value=0.0)

    submitted = st.form_submit_button("Submit Entry")

    if submitted:
        dist = odo_close - odo_open
        diesel_used = diesel_close - diesel_open
        mileage = dist / diesel_used if diesel_used > 0 else 0

        record = {
            "Date": entry_date,
            "Vehicle No": vehicle,
            "Driver": driver,
            "Trips": trips,
            "Distance Travelled (km)": dist,
            "Diesel Used (L)": diesel_used,
            "Mileage (km/l)": round(mileage, 2)
        }

        st.session_state.records.append(record)
        st.success(f"✅ Entry recorded for {vehicle} on {entry_date}.")

# Report Section
if st.session_state.records:
    st.subheader("📊 Mileage Report")
    df = pd.DataFrame(st.session_state.records)
    st.dataframe(df)

    # Excel download option
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Mileage Report')
    st.download_button("📥 Download Report as Excel", data=output.getvalue(), file_name="daily_mileage_report.xlsx")
