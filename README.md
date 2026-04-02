# 🏥 Health Insurance Premium Prediction App

An end-to-end **Machine Learning + Streamlit web application** that predicts the **annual health insurance premium** based on user inputs such as age, lifestyle, medical history, and income.

---

## 🚀 Live Demo

👉 Deployed on Streamlit Cloud - https://health-insurance-premium-predictor-app.streamlit.app/

---

## 📌 Project Overview

This project uses a trained ML model to estimate insurance premiums by analyzing multiple risk factors including:

* 👤 Personal details (Age, Gender, Dependants)
* ⚖️ Health & risk profile (BMI, Smoking, Genetic risk)
* 💼 Financial & employment status
* 🩺 Medical history

The application provides a **real-time premium estimate** using an intuitive web interface.

---

## 🧠 Machine Learning Model

* Algorithm Used: **Regression Model (e.g., Random Forest / XGBoost)**
* Libraries:

  * `scikit-learn`
  * `pandas`
  * `numpy`
  * `joblib`

The model was trained on structured health insurance data and optimized for prediction accuracy.

---

## 🖥️ Tech Stack

* **Frontend/UI**: Streamlit
* **Backend**: Python
* **ML Libraries**: scikit-learn, XGBoost
* **Deployment**: Streamlit Cloud

---

## 📂 Project Structure

```bash
health-insurance-premium-predictor-app/
│
├── main.py                  # Streamlit app (UI)
├── prediction_helper.py     # Model loading & prediction logic
├── model.pkl                # Trained ML model
├── requirements.txt         # Dependencies
├── .streamlit/
│   └── config.toml          # Streamlit configuration
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/bhuvansai93/health-insurance-premium-predictor-app.git
cd health-insurance-premium-predictor-app
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
streamlit run main.py
```

---

## 📊 Features

* ✅ User-friendly input interface
* ✅ Real-time premium prediction
* ✅ Handles multiple health & lifestyle factors
* ✅ Deployed and accessible online
* ✅ Lightweight and fast

---

## 📸 Screenshots

<img width="500" height="300" alt="1_hpp" src="https://github.com/user-attachments/assets/02caf4c5-f2c2-4356-a133-84208d39d14f" />
<img width="500" height="300" alt="2_hpp" src="https://github.com/user-attachments/assets/8b2687b3-04d3-46b9-896f-0501283c4594" />



---

## 🔍 Example Input

| Feature         | Example Value |
| --------------- | ------------- |
| Age             | 30            |
| BMI Category    | Normal        |
| Smoking Status  | No Smoking    |
| Income          | 8 Lakhs       |
| Medical History | No Disease    |

👉 Output: **Estimated Premium** - **7531**

---

## 🎯 Future Improvements

* 📈 Improve model accuracy with more data
* 📊 Add visual analytics dashboard
* 🌐 Deploy using Docker / AWS
* 🔐 Add user authentication

---

## 👨‍💻 Author

**Puchakayala Bhuvana Sai**
🎓 MSc Data Science Student
🏫 University of Hertfordshire

---

## ⭐ Acknowledgements

* Streamlit for easy web deployment
* Open-source ML libraries

---

## 📜 License

This project is for educational purposes.
