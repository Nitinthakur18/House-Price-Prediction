import streamlit as st
import pickle
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():
    with open("models/ridge_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# ---------------- SESSION STATE ----------------

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .main {
        background-color: #0E1117;
    }

    .title {
        font-size: 42px;
        font-weight: 800;
        color: #FFFFFF;
        text-align: center;
    }

    .subtitle {
        text-align: center;
        color: #A0AEC0;
        font-size: 17px;
        margin-bottom: 30px;
    }

    .result-box {
        background-color: #123D2A;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid #2ECC71;
    }

    .result-label {
        color: #A7F3D0;
        font-size: 18px;
    }

    .result-value {
        color: #4ADE80;
        font-size: 36px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(
    '<div class="title">🏡 House Price Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Predict house prices using Machine Learning</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.header("About the Model")

    st.write("**Algorithm:** Ridge Regression")
    st.write("**Preprocessing:** StandardScaler")
    st.write("**Dataset:** Housing Dataset")
    st.write("**Features:** 13")

    st.info(
        "This application estimates house prices "
        "based on the property details you provide."
    )

# ---------------- INPUT FORM ----------------

st.subheader("🏠 Property Details")

st.write("Enter the following information about the house.")

col1, col2 = st.columns(2)

with col1:

    st.markdown("### 📐 Basic Information")

    area = st.number_input(
        "Area (sq. ft.)",
        min_value=500,
        max_value=20000,
        value=3000
    )

    bedrooms = st.selectbox(
        "Bedrooms",
        [1, 2, 3, 4, 5, 6],
        index=2
    )

    bathrooms = st.selectbox(
        "Bathrooms",
        [1, 2, 3, 4],
        index=1
    )

    stories = st.selectbox(
        "Stories",
        [1, 2, 3, 4],
        index=1
    )

    parking = st.selectbox(
        "Parking Spaces",
        [0, 1, 2, 3]
    )

with col2:

    st.markdown("### 🏡 Facilities")

    mainroad = st.selectbox(
        "Main Road Access",
        ["Yes", "No"]
    )

    guestroom = st.selectbox(
        "Guestroom",
        ["Yes", "No"]
    )

    basement = st.selectbox(
        "Basement",
        ["Yes", "No"]
    )

    hotwaterheating = st.selectbox(
        "Hot Water Heating",
        ["Yes", "No"]
    )

    airconditioning = st.selectbox(
        "Air Conditioning",
        ["Yes", "No"]
    )

    prefarea = st.selectbox(
        "Preferred Area",
        ["Yes", "No"]
    )

furnishingstatus = st.selectbox(
    "🛋️ Furnishing Status",
    ["Furnished", "Semi-furnished", "Unfurnished"]
)

# ---------------- PREPROCESS INPUT ----------------

binary_values = {
    "Yes": 1,
    "No": 0
}

input_data = pd.DataFrame([{
    "area": area,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "stories": stories,
    "mainroad": binary_values[mainroad],
    "guestroom": binary_values[guestroom],
    "basement": binary_values[basement],
    "hotwaterheating": binary_values[hotwaterheating],
    "airconditioning": binary_values[airconditioning],
    "parking": parking,
    "prefarea": binary_values[prefarea],
    "furnishingstatus_semi-furnished":
        1 if furnishingstatus == "Semi-furnished" else 0,
    "furnishingstatus_unfurnished":
        1 if furnishingstatus == "Unfurnished" else 0
}])

# ---------------- PREDICTION ----------------

st.divider()

if st.button("🔮 Predict House Price", use_container_width=True):

    prediction = model.predict(input_data)[0]

    # Display prediction

    st.markdown(f"""
    <div class="result-box">
        <div class="result-label">Estimated House Price</div>
        <div class="result-value">₹ {prediction:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)



    # Save prediction in session history

    st.session_state.prediction_history.append({
        "Area (sq. ft.)": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Stories": stories,
        "Parking": parking,
        "Furnishing": furnishingstatus,
        "Predicted Price (₹)": round(prediction, 2)
    })

    # Prediction summary

    st.subheader("📋 Prediction Summary")

    st.dataframe(
        input_data,
        use_container_width=True
    )

# ---------------- PREDICTION HISTORY ----------------

st.divider()

st.subheader("📊 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    st.write(
        f"Total Predictions: {len(st.session_state.prediction_history)}"
    )

    if st.button("🗑️ Clear History"):

        st.session_state.prediction_history = []

        st.rerun()

else:

    st.info("No predictions made yet. Predict a house price to see your history.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Built with Python, Pandas, Scikit-learn, "
    "Ridge Regression and Streamlit."
)