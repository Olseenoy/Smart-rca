import streamlit as st
import pandas as pd
from root_cause_analyzer import rule_based_root_cause, llm_root_cause_analysis

# Load and preprocess data
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("Merged file.xlsx", sheet_name="merged_sheet_1")
        # Clean and preprocess
        df['Issues'] = df['Issues'].str.lower().str.strip()
        df['Machine/Part Responsible'] = df['Machine/Part Responsible'].str.lower().str.strip()
        df['Root Cause'] = df['Root Cause'].str.lower().str.strip().fillna("unknown")
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce', format="%d/%m/%Y")
        # Apply rule-based root cause analysis
        df['Predicted Root Cause'] = df.apply(
            lambda x: rule_based_root_cause(x['Issues'], x['Machine/Part Responsible'])[0], axis=1
        )
        df['Priority'] = df.apply(
            lambda x: rule_based_root_cause(x['Issues'], x['Machine/Part Responsible'])[1], axis=1
        )
        # Apply LLM analysis for unknown root causes
        df['LLM Root Cause'] = df.apply(
            lambda x: llm_root_cause_analysis(x['Issues'], x['Machine/Part Responsible'], x['Predicted Root Cause']),
            axis=1
        )
        return df
    except FileNotFoundError:
        st.error("Excel file 'Merged file.xlsx' not found. Please ensure it is in the same directory as this script.")
        return pd.DataFrame()

# Streamlit app
st.title("Smart Root Cause Analyzer for Canning Process")

# Load data
df = load_data()

if not df.empty:
    # Sidebar for input
    st.sidebar.header("Analyze New Issue")
    issue_input = st.sidebar.text_input("Enter Issue", "e.g., Low overlap on head 2")
    machine_input = st.sidebar.text_input("Enter Machine/Part", "e.g., CFT")
    if st.sidebar.button("Analyze"):
        root_cause, priority = rule_based_root_cause(issue_input, machine_input)
        st.sidebar.write(f"**Predicted Root Cause**: {root_cause}")
        st.sidebar.write(f"**Priority**: {priority}")
        if root_cause in ["unknown", "yet to be ascertained"]:
            llm_result = llm_root_cause_analysis(issue_input, machine_input, root_cause)
            st.sidebar.write(f"**LLM Analysis**: {llm_result}")

    # Display dataset
    st.header("Dataset")
    st.dataframe(df)

    # Filters
    st.header("Filter Dataset")
    section_filter = st.selectbox("Filter by Section", ["All"] + list(df['Section'].unique()))
    status_filter = st.selectbox("Filter by Status", ["All", "Resolved", "Ongoing"])
    filtered_df = df
    if section_filter != "All":
        filtered_df = filtered_df[filtered_df['Section'] == section_filter]
    if status_filter != "All":
        filtered_df = filtered_df[filtered_df['Status'] == status_filter]
    st.dataframe(filtered_df)

    # Sorting
    st.header("Sort Dataset")
    sort_column = st.selectbox("Sort by", df.columns)
    sort_order = st.radio("Order", ["Ascending", "Descending"])
    sorted_df = filtered_df.sort_values(by=sort_column, ascending=(sort_order == "Ascending"))
    st.dataframe(sorted_df)
else:
    st.write("No data available to display.")