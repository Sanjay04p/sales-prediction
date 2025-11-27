import streamlit as st
import requests
import pandas as pd
import time

# Page setup
st.set_page_config(page_title="Sales Predictor", page_icon="📊", layout="centered")

# Custom CSS styling
st.markdown("""
    <style>
        .main {
            background-color: #f9fafb;
            border-radius: 12px;
            padding: 30px;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            border-radius: 10px;
            height: 3em;
            width: 100%;
            font-size: 16px;
            font-weight: bold;
        }
        .stButton>button:hover {
            background-color: #45a049;
        }
        .result-card {
            background-color: black;
            border-left: 5px solid #2e7d32;
            padding: 15px 20px;
            border-radius: 8px;
        }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("📊 Sales Prediction App")
st.write("Use the sliders below to simulate your ad budget and predict sales instantly.")

# Sidebar info
with st.sidebar:
    st.header("ℹ️ About the App")
    st.write("""
    This app uses a trained machine learning model to predict **sales**
    based on advertising spends across **TV, Radio, and Newspaper**.
    """)
    st.write("Built with Streamlit + Flask + Scikit-learn")

# Input section
st.subheader("Input Ad Spend ($)")

col1, col2, col3 = st.columns(3)

with col1:
    tv = st.number_input("TV Advertising ($)", min_value=0.0, step=10.0)
    #tv = st.slider("tv", 0.0, 50.0, 25.0, step=0.5)

with col2:
    radio = st.number_input("Radio Advertising ($)", min_value=0.0, step=10.0)
    #radio = st.slider("Radio", 0.0, 50.0, 25.0, step=0.5)

with col3:
    newspaper = st.number_input("Newspaper Advertising ($)", min_value=0.0, step=10.0)
    #newspaper = st.slider("Newspaper", 0.0, 120.0, 20.0, step=1.0)

# Predict button
if st.button("🚀 Predict Sales"):
    with st.spinner("Contacting model and generating prediction..."):
        time.sleep(1.2)

        api_url = "http://127.0.0.1:5000/predict"  # Flask backend
        data = [{"TV": tv, "radio": radio, "newspaper": newspaper}]

        try:
            response = requests.post(api_url, json=data)
            if response.status_code == 200:
                result = response.json()
                prediction = float(result['predictions'].strip('[]'))
                st.markdown(
                    f"""
                    <div class="result-card">
                        <h3>💡 Predicted Sales: <b>{prediction:.2f}</b> units</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Optional visualization
                st.subheader("📈 Spending Breakdown")
                df = pd.DataFrame({
                    'Medium': ['TV', 'Radio', 'Newspaper'],
                    'Budget': [tv, radio, newspaper]
                })
                st.bar_chart(df.set_index('Medium'))
            else:
                st.error(f"❌ API Error {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"⚠️ Failed to connect to Flask API: {e}")
