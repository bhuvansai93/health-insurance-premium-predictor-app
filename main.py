
import streamlit as st
from prediction_helper import predict
from streamlit_lottie import st_lottie
import requests

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Health Insurance Premium Predictor",
    layout="centered"
)

# ================= DEBUG START =================
st.write("App started successfully ✅")

# ================= SAFE LOTTIE =================
def load_lottie(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
        return None
    except:
        return None

# ================= CSS =================
st.markdown("""
<style>

/* Top spacing */
.main > div {
    padding-top:1.0rem;
}

/* Title */
.title-container {
    text-align: center;
    margin-top: 0px;
    margin-bottom: 10px;
}

.title-glow {
    font-size: 34px;
    font-weight: bold;
    color: #00C9A7;
    text-shadow: 0 0 10px #00C9A7;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% {text-shadow: 0 0 5px #00C9A7;}
    50% {text-shadow: 0 0 20px #00C9A7;}
    100% {text-shadow: 0 0 5px #00C9A7;}
}

/* Card */
.card {
    background: #1C1F26;
    padding: 16px;
    border-radius: 12px;
    margin-bottom: 18px;
    box-shadow: 0 0 10px rgba(0, 201, 167, 0.15);
}

/* Animation */
.fade-in {
    animation: fadeIn 0.6s ease-in-out;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}

/* Button */
div.stButton > button {
    background: linear-gradient(90deg, #00C9A7, #92FE9D);
    color: black;
    font-weight: bold;
    border-radius: 10px;
    height: 48px;
    font-size: 16px;
    width: 100%;
}

/* MOBILE */
@media (max-width: 768px) {
    .title-glow {
        font-size: 24px !important;
    }

    div[data-testid="column"] {
        width: 100% !important;
        flex: 100% !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
doctor_animation = load_lottie("https://assets2.lottiefiles.com/packages/lf20_5njp3vgg.json")

col1, col2 = st.columns([1, 2])

with col1:
    if doctor_animation:
        st_lottie(doctor_animation, height=150)
    else:
        st.write("🩺")

with col2:
    st.markdown("""
    <div class="title-container">
        <div class="title-glow">
        <h2>Health Insurance Premium Predictor</h2>
        </div>
        <p style="color: gray;">AI-powered premium estimation system</p>
    </div>
    """, unsafe_allow_html=True)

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
st.markdown("### 👤 Personal Information")
c1, c2, c3, c4 = st.columns(4)

with c1:
    age = st.number_input("Age", 0, 100, 30)

with c2:
    gender = st.selectbox("Gender", categorical_options["Gender"])

with c3:
    marital_status = st.selectbox("Marital Status", categorical_options["Marital Status"])

with c4:
    number_of_dependants = st.number_input("Dependants", 0, 10, 1)

# ================= RISK =================
st.markdown("### ⚖️ Risk Profile")
c1, c2, c3, c4 = st.columns(4)

with c1:
    age_bucket = st.number_input("Age Bucket", 1, 5, 2)

with c2:
    bmi_category = st.selectbox("BMI Category", categorical_options["BMI Category"])

with c3:
    smoking_status = st.selectbox("Smoking", categorical_options["Smoking Status"])

with c4:
    genetical_risk = st.number_input("Genetical Risk", 0, 5, 2)

# ================= EMPLOYMENT =================
st.markdown("### 💼 Employment")
c1, c2, c3 = st.columns(3)

with c1:
    employment_status = st.selectbox("Employment", categorical_options["Employment Status"])

with c2:
    income_lakhs = st.number_input("Income (Lakhs ₹)", 0.0, 50.0, 8.0)

with c3:
    region = st.selectbox("Region", categorical_options["Region"])

# ================= MEDICAL =================
st.markdown("### 🩺 Medical Profile")
c1, c2 = st.columns(2)

with c1:
    medical_history = st.selectbox("Medical History", categorical_options["Medical History"])

with c2:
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

        st.markdown(f"""
        <div class='card fade-in'>
            <h4>💰 Estimated Premium</h4>
            <h1 style="color:#00C9A7;">₹ {premium}</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"❌ Error in prediction: {e}")
