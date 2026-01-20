import streamlit as st
import pandas as pd
from pypdf import PdfReader
from utils import data_models, analyzer, styles
import io

# Page Config
st.set_page_config(page_title="Amazon Financial Analyzer", layout="wide")

st.title("Amazon Quarterly Financial Analyzer")
st.markdown("Upload Amazon's Quarterly Report (PDF) to extract key metrics and analyze performance against strategic thresholds.")

# Sidebar for Settings
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("OpenAI API Key (Optional)", type="password", help="Leave empty to use Mock Data mode.")
    uploaded_file = st.file_uploader("Upload Earnings Report", type=["pdf", "txt"])

def extract_text(file):
    if file.type == "application/pdf":
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    else:
        return file.read().decode("utf-8")

# Main Logic
if uploaded_file is not None:
    text = extract_text(uploaded_file)
    st.success(f"Loaded {uploaded_file.name} successfully!")
    
    with st.expander("View Extracted Text Preview"):
        st.write(text[:1000] + "...")

    if st.button("Generate Analysis"):
        with st.spinner("Analyzing financial data..."):
            # 1. Get Analysis Data
            analysis_results = analyzer.analyze_report(text, api_key)
            
            # 2. Get Table Skeleton
            df = data_models.get_initial_table_data()
            
            # 3. Populate Data
            # we need to map the 'id' from our results to the rows in the dataframe
            # The dataframe matches the order in data_models.py
            
            # Let's verify row order or map by ID. 
            # modifying df line by line is easiest since we know the order is fixed in data_models for now
            # but mapping is safer.
            
            # Create a localized column for values and status judgments
            current_values = []
            judgments = []
            
            for index, row in df.iterrows():
                row_id = row['id']
                if row_id in analysis_results:
                    data = analysis_results[row_id]
                    current_values.append(data.get('value', 'N/A'))
                    # Format: Status + Reason
                    status = data.get('status', 'Unknown')
                    judgments.append(f"{status}: {data.get('reason', '')}")
                else:
                    current_values.append("N/A")
                    judgments.append("N/A")
            
            df["Current Period Base"] = current_values
            df["Judgment"] = judgments
            
            # 4. Display styled dataframe
            # Drop the 'id' column for display
            display_df = df.drop(columns=['id'])
            
            st.markdown("### Strategic Analysis Matrix")
            st.dataframe(
                styles.style_dataframe(display_df),
                use_container_width=True,
                height=600
            )

else:
    st.info("Please upload a PDF or Text file to begin.")

st.markdown("---")
st.caption("Built with Streamlit & Python")
