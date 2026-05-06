import streamlit as st
import requests
import json


#  APP CONFIGURATION

st.set_page_config(page_title="🌍 Chain-of-Thought GeoLLM System", layout="wide")

#  CUSTOM STYLING 
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0a0a0a, #1a1a1a, #232526);
        color: white;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #00FFFF;
        text-align: center;
    }
    textarea {
        background-color: #1E1E1E !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        border: 1px solid #00FFFF !important;
        font-size: 16px !important;
        padding: 10px !important;
    }
    section[data-testid="stFileUploader"] {
        background-color: #121212;
        border-radius: 10px;
        padding: 15px;
        border: 1px solid #00FFFF;
    }
    div.stButton > button:first-child {
        background-color: #00FFFF;
        color: black;
        font-weight: bold;
        border-radius: 12px;
        height: 50px;
        width: 100%;
        font-size: 18px;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #008B8B;
        color: white;
    }
    .footer {
        text-align: center;
        color: #888;
        padding-top: 10px;
        font-size: 14px;
    }
    .result-box {
        background-color: #111;
        border: 1px solid #00FFFF;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 0 15px #00FFFF33;
    }
    </style>
""", unsafe_allow_html=True)


#  HEADER

st.markdown("<h1>🚨 Chain-of-Thought GeoLLM Disaster Management System</h1>", unsafe_allow_html=True)
st.markdown("""
    <h3 style='text-align:center; color:#FF5733;'>
    🌊 Flood Prediction • 🌋 Earthquake Risk • 🌪️ Rescue Planning • ☁️ AI-Powered Climate Insights
    </h3>
""", unsafe_allow_html=True)
st.markdown("---")


#  BACKEND CONNECTION

BACKEND_URL = "http://localhost:8000/analyze/"


# USER INPUT

query = st.text_area(
    "💬 Enter your disaster-related query:",
    placeholder="Example: Predict flood-prone areas using rainfall and elevation data."
)

uploaded_vector = st.file_uploader("📁 Upload Vector File (optional)", type=["shp", "geojson", "zip"])
uploaded_raster = st.file_uploader("🌄 Upload Raster File (optional)", type=["tif", "tiff"])


#  RUN ANALYSIS

if st.button("🚀 Run Geo-Intelligence Analysis"):
    if not query:
        st.warning("⚠️ Please enter a query before running the analysis.")
    else:
        with st.spinner("🧠 Analyzing with Chain-of-Thought reasoning... Please wait..."):
            try:
                # Prepare files
                files = {}
                if uploaded_vector:
                    files["vector_file"] = uploaded_vector
                if uploaded_raster:
                    files["raster_file"] = uploaded_raster

                # Send form-data to backend
                data = {"query": query}
                response = requests.post(BACKEND_URL, data=data, files=files, timeout=120)

                # Handle backend response
                if response.status_code == 200:
                    try:
                        result_json = response.json()
                    except json.JSONDecodeError:
                        st.error("❌ JSON parsing error — backend returned invalid JSON.")
                        st.text(response.text)
                        st.stop()

                    # Extract Chain of Thought + Final Output
                    chain_text = result_json.get("result", {}).get("chain_of_thought") or result_json.get("chain_of_thought", "")
                    output_text = result_json.get("result", {}).get("output") or result_json.get("output", "⚠️ No output found.")

                    # Display results
                    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
                    st.success("✅ Analysis Complete!")

                    st.markdown("### 🧩 Chain of Thought Reasoning:")
                    st.code(chain_text or "No reasoning provided by model.")

                    st.markdown("### 📊 Final Result:")
                    st.markdown(output_text)
                    st.markdown("</div>", unsafe_allow_html=True)

                else:
                    st.error(f"❌ Backend returned error code: {response.status_code}")
                    st.text(response.text)

            except requests.exceptions.ConnectionError:
                st.error("⚠️ Could not connect to backend. Make sure FastAPI server is running on port 8000.")
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. Try again with a shorter query or smaller files.")
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")

# FOOTER

st.markdown("---")
st.markdown("<div class='footer'>Developed by <b>Harshit</b> • Chain-of-Thought GeoLLM Disaster Management System</div>", unsafe_allow_html=True)
