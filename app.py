
import streamlit as st
import pandas as pd
import pickle
import os
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Loan Prediction AI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #172554);
    color: white;
}
.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #60A5FA;
}
.subtitle {
    color: #CBD5E1;
    font-size: 17px;
}
div[data-testid="stMetric"] {
    background: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}
.stButton>button {
    background: #2563EB;
    color: white;
    border-radius: 10px;
    height: 48px;
    width: 100%;
    font-weight: bold;
}
.stButton>button:hover {
    background: #1D4ED8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATHS = [
    BASE_DIR / "model.pkl",
    BASE_DIR / "naive.pkl",
    BASE_DIR / "navie.pkl"
]

model = None

for model_path in MODEL_PATHS:
    if model_path.exists():
        try:
            with open(model_path, "rb") as file:
                model = pickle.load(file)
            break
        except Exception as e:
            st.error(f"Model loading error: {e}")
            st.stop()

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🏦 Loan Prediction AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart Machine Learning Based Loan Eligibility Prediction System</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("🏦 Loan AI")
st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Choose Page",
    ["Home", "Loan Prediction", "About"]
)

st.sidebar.divider()
st.sidebar.info("Powered by Machine Learning")

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.subheader("Welcome to Loan Prediction System")

    st.write(
        "This application uses a trained Machine Learning model "
        "to predict whether a loan applicant is eligible for loan approval."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Technology", "Machine Learning")

    with col2:
        st.metric("Application", "Loan AI")

    with col3:
        st.metric(
            "Model Status",
            "Loaded" if model is not None else "Missing"
        )

    st.subheader("How It Works")

    st.markdown("""
    1. Enter applicant information.
    2. Provide financial details.
    3. Click Predict Loan Status.
    4. View the model's prediction.
    """)

# ---------------- PREDICTION PAGE ----------------

elif page == "Loan Prediction":

    st.subheader("📋 Applicant Information")

    if model is None:
        st.error(
            "Trained model not found! "
            "Place your trained model.pkl or naive.pkl "
            "inside the same folder as app.py."
        )
        st.stop()

    with st.form("loan_form"):

        st.markdown("### Personal Details")

        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox(
                "Gender", ["Male", "Female"]
            )

            married = st.selectbox(
                "Married", ["Yes", "No"]
            )

            dependents = st.selectbox(
                "Dependents", ["0", "1", "2", "3+"]
            )

            education = st.selectbox(
                "Education", ["Graduate", "Not Graduate"]
            )

        with col2:
            self_employed = st.selectbox(
                "Self Employed", ["Yes", "No"]
            )

            property_area = st.selectbox(
                "Property Area",
                ["Urban", "Semiurban", "Rural"]
            )

            applicant_income = st.number_input(
                "Applicant Income",
                min_value=0,
                value=5000
            )

            coapplicant_income = st.number_input(
                "Coapplicant Income",
                min_value=0,
                value=0
            )

        st.markdown("### Loan Details")

        col3, col4 = st.columns(2)

        with col3:
            loan_amount = st.number_input(
                "Loan Amount (in thousands)",
                min_value=0,
                value=150
            )

            loan_term = st.number_input(
                "Loan Amount Term (days)",
                min_value=1,
                value=360
            )

        with col4:
            credit_history = st.selectbox(
                "Credit History",
                [1.0, 0.0]
            )

        submitted = st.form_submit_button(
            "🔍 Predict Loan Status"
        )

    if submitted:

        input_data = pd.DataFrame([{
            "Gender": gender,
            "Married": married,
            "Dependents": dependents,
            "Education": education,
            "Self_Employed": self_employed,
            "ApplicantIncome": applicant_income,
            "CoapplicantIncome": coapplicant_income,
            "LoanAmount": loan_amount,
            "Loan_Amount_Term": loan_term,
            "Credit_History": credit_history,
            "Property_Area": property_area
        }])

        try:
            prediction = model.predict(input_data)[0]

            st.divider()
            st.subheader("Prediction Result")

            if str(prediction).strip().lower() in [
                "y", "yes", "approved", "1"
            ] or prediction == 1:

                st.success("🎉 Loan Approved!")
                st.markdown(
                    "### Congratulations! The model predicts an eligible application."
                )

            else:
                st.error("❌ Loan Not Approved")
                st.markdown(
                    "### The model predicts an ineligible application."
                )

            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(input_data)[0]
                st.write("Prediction probabilities")
                st.bar_chart(
                    pd.DataFrame({
                        "Probability": probabilities
                    })
                )

            with st.expander("View Applicant Details"):
                st.dataframe(input_data, use_container_width=True)

        except Exception as e:
            st.error(f"Prediction failed: {e}")
            st.warning(
                "Check whether your trained model expects these exact "
                "feature names and input format."
            )

# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.subheader("About This Project")

    st.write("""
    Loan Prediction AI is a Machine Learning application
    designed to predict loan eligibility based on applicant
    information and financial details.

    **Technologies Used**

    - Python
    - Pandas
    - Scikit-learn
    - Streamlit
    - Machine Learning
    """)

    st.info(
        "This application provides an experimental model prediction, "
        "not an actual bank approval or credit decision."
    )

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>Built with ❤️ using Python and Streamlit</center>",
    unsafe_allow_html=True
)
