```python
import streamlit as st
from prediction_helper import predict

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Health Insurance Premium Predictor",
    layout="centered"
)

st.title("🏥 Health Insurance Premium Predictor")
st.write("Enter details to estimate your annual insurance premium.")

# ================= OPTIONS =================
categorical_options = {
    "Gender": ["Male", "Female"],
    "Marital Status": ["Unmarried", "Married"],
    "BMI Category": ["Underweight", "Normal", "Overweight", "Obesity"],
    "Smoking Status": ["No Smoking", "Occasional", "Regular"],
    "Employment Status": ["Salaried", "Self-Employed", "Freelancer"],
    "Region": ["Northwest", "Northeast", "Southeast", "Southwest"],
    "Medical History": [
        "No Disease","Diabetes","High blood pressure","Heart disease","Thyroid",
        "Diabetes & High blood pressure","Diabetes & Thyroid",
        "Diabetes & Heart disease","High blood pressure & Heart disease"
    ],
    "Insurance Plan": ["Bronze", "Silver", "Gold"]
}

# ================= PERSONAL =================
st.header("👤 Personal Information")

age = st.number_input("Age", 0, 100, 30)
gender = st.selectbox("Gender", categorical_options["Gender"])
marital_status = st.selectbox("Marital Status", categorical_options["Marital Status"])
number_of_dependants = st.number_input("Number of Dependants", 0, 10, 1)

# ================= RISK =================
st.header("⚖️ Risk Profile")

age_bucket = st.number_input("Age Bucket", 1, 5, 2)
bmi_category = st.selectbox("BMI Category", categorical_options["BMI Category"])
smoking_status = st.selectbox("Smoking Status", categorical_options["Smoking Status"])
genetical_risk = st.number_input("Genetical Risk", 0, 5, 2)

# ================= EMPLOYMENT =================
st.header("💼 Employment")

employment_status = st.selectbox("Employment Status", categorical_options["Employment Status"])
income_lakhs = st.number_input("Income (Lakhs ₹)", 0.0, 50.0, 8.0)
region = st.selectbox("Region", categorical_options["Region"])

# ================= MEDICAL =================
st.header("🩺 Medical Profile")

medical_history = st.selectbox("Medical History", categorical_options["Medical History"])
insurance_plan = st.selectbox("Insurance Plan", categorical_options["Insurance Plan"])

# ================= PREDICTION =================
if st.button("💰 Predict Annual Premium"):
    input_dict = {
        "Age": age,
        "Gender": gender,
        "Marital Status": marital_status,
        "Number Of Dependants": number_of_dependants,
        "Age Bucket": age_bucket,
        "BMI Category": bmi_category,
        "Smoking Status": smoking_status,
        "Genetical Risk": genetical_risk,
        "Employment Status": employment_status,
        "Income Lakhs": income_lakhs,
        "Region": region,
        "Medical History": medical_history,
        "Insurance Plan": insurance_plan
    }

    try:
        premium = predict(input_dict)
        st.success(f"💰 Estimated Annual Premium: ₹ {premium}")

    except Exception as e:
        st.error(f"❌ Error: {e}")
```
