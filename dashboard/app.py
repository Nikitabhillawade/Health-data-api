import streamlit as st
import pandas as pd
import requests
import io

# Set up the tab title and layout
st.set_page_config(page_title="Healthcare Analytics Dashboard", layout="wide")

st.title("🏥 Healthcare Data Validation & Analytics")
st.markdown("Upload your Pima Indians Diabetes dataset CSV file to analyze records and validate schema consistency.")

# Sidebar configuration
st.sidebar.header("API Configuration")
api_url = st.sidebar.text_input("Backend API URL", "http://127.0.0.1:8000")

# File uploader widget
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    st.success("File uploaded successfully to dashboard!")
    
    # Read file contents for a quick preview
    bytes_data = uploaded_file.getvalue()
    df = pd.read_csv(io.BytesIO(bytes_data))
    
    st.subheader("📋 Raw Data Preview")
    st.dataframe(df.head(10))
    
    # Validation Button
    if st.button("🔧 Run Backend Validation"):
        with st.spinner("Connecting to FastAPI backend..."):
            try:
                # Send the file to the FastAPI server /validate endpoint
                files = {"file": (uploaded_file.name, bytes_data, "text/csv")}
                response = requests.post(f"{api_url}/validate", files=files)
                
                if response.status_code == 200:
                    res_data = response.json()
                    st.balloons()
                    
                    # Display Results
                    st.subheader("📊 Validation Summary")
                    col1, col2 = st.columns(2)
                    col1.metric("Total Rows Processed", res_data["row_count"])
                    col2.metric("Total Warnings Found", len(res_data["warnings"]))
                    
                    if res_data["errors"]:
                        st.error("❌ Critical Errors Found:")
                        for err in res_data["errors"]:
                            st.write(f"- {err}")
                    
                    st.subheader("⚠️ Validation Warnings & Imputations")
                    if res_data["warnings"]:
                        for warn in res_data["warnings"]:
                            st.warning(warn)
                    else:
                        st.info("Perfect! No missing or invalid rows detected.")
                else:
                    st.error(f"Backend API returned an error: {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the backend server. Make sure your FastAPI server is running on localhost:8000!")