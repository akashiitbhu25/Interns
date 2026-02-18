import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, save_data, calculate_metrics
from datetime import datetime
from reports import generate_pdf

st.set_page_config(page_title="Intern Management Dashboard", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("🎓 Intern Management Dashboard")

# Load Data
df = load_data()

# Sidebar - Add Intern
st.sidebar.header("Add New Intern")
with st.sidebar.form("add_intern_form"):
    name = st.text_input("Name (Activity)")
    course = st.text_input("Course")
    institute = st.text_input("Institute")
    start_date = st.date_input("Start Date", datetime.today())
    duration_months = st.number_input("Duration (Months)", min_value=1, value=6)
    objective = st.text_area("Major Objective")
    
    submitted = st.form_submit_button("Add Intern")
    if submitted:
        new_end_date = start_date + pd.DateOffset(months=duration_months)
        new_data = {
            "Id": len(df) + 1 if not df.empty else 1,
            "Activity": name, # Mapping Name to Activity based on Excel
            "Course": course,
            "Institute": institute,
            "Start": pd.to_datetime(start_date),
            "End": new_end_date,
            "Objective": objective,
            "Notes": ""
        }
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
        save_data(df)
        st.success(f"Intern {name} added successfully!")
        st.rerun()

# Metrics Row
metrics = calculate_metrics(df)
c1, c2, c3 = st.columns(3)
c1.metric("Total Interns", metrics['total'])
c2.metric("Active Interns", metrics['active'])
c3.metric("Completed Interns", metrics['completed'])

# Timeline Visualization
if not df.empty:
    st.subheader("📅 Internship Timeline")
    
    # Ensure dates are valid for plotting
    plot_df = df.dropna(subset=['Start', 'End', 'Activity'])
    
    if not plot_df.empty:
        fig = px.timeline(plot_df, x_start="Start", x_end="End", y="Activity", color="Activity", 
                          hover_data=["Course", "Institute", "Objective"])
        fig.update_yaxes(autorange="reversed")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Add interns with valid dates to see the timeline.")

    # Data Table
    st.subheader("📋 Intern Details")
    
    # Editable Dataframe
    edited_df = st.data_editor(df, num_rows="dynamic")
    
    if st.button("Save Changes"):
        save_data(edited_df)
        st.success("Data updated successfully!")

    # Report Generation
    st.subheader("📄 Generate Progress Report")
    selected_intern = st.selectbox("Select Intern for Report", df['Activity'].unique())
    if st.button("Download Report"):
        intern_record = df[df['Activity'] == selected_intern].iloc[0]
        pdf_bytes = generate_pdf(intern_record)
        st.download_button(label="Click to Download PDF",
                           data=pdf_bytes,
                           file_name=f"{selected_intern}_Report.pdf",
                           mime='application/pdf')

else:
    st.info("No intern data found. Add an intern using the sidebar.")
