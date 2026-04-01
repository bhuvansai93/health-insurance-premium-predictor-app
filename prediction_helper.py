import pandas as pd
from joblib import load


model_rest =load("app/artifacts/model_rest.joblib")
model_young =load("app/artifacts/model_young.joblib")

scaler_rest = load("app/artifacts/scaler_rest.joblib")
scaler_young = load("app/artifacts/scaler_young.joblib")

def calculate_normalized_risk(medical_history):

    # Risk scores
    risk_scores = {
        'diabetes': 6,
        'heart disease': 8,
        'high blood pressure': 6,
        'thyroid': 5,
        'no disease': 0,
        'none': 0
    }

    # Split diseases
    diseases = medical_history.lower().split(" & ")


    # Get total risk score
    total_risk_score = sum(risk_scores.get(disease, 0) for disease in diseases)

    # Max & Min possible scores (based on dictionary)
    max_score = 8 + 6   # worst case: heart disease + diabetes/high BP
    min_score = 0

    # Normalize
    normalized_risk_score = (total_risk_score - min_score) / (max_score - min_score)

    return normalized_risk_score


def preprocess_input(input_dict):

    expected_columns = [
        'age', 'number_of_dependants', 'income_lakhs', 'insurance_plan',
        'genetical_risk', 'normalized_risk_score', 'gender_Male',
        'region_Northwest', 'region_Southeast', 'region_Southwest',
        'bmi_category_Obesity', 'bmi_category_Overweight',
        'bmi_category_Underweight', 'marital_status_Unmarried',
        'smoking_status_Occasional', 'smoking_status_Regular',
        'employment_status_Salaried', 'employment_status_Self-Employed'
    ]

    df = pd.DataFrame(0, columns=expected_columns, index=[0])

    insurance_plan_encoding = {'Bronze': 1, 'Silver': 2, 'Gold': 3}

    # ================= LOOP (ALL FEATURES) =================
    for key, value in input_dict.items():

        # -------- NUMERICAL --------
        if key == 'Age':
            df['age'] = value

        elif key == 'Number Of Dependants':
            df['number_of_dependants'] = value

        elif key == 'Income Lakhs':
            df['income_lakhs'] = value

        elif key == 'Genetical Risk':
            df['genetical_risk'] = value

        elif key == 'Age Bucket':
            age_bucket = value

        # -------- INSURANCE PLAN --------
        elif key == 'Insurance Plan':
            df['insurance_plan'] = insurance_plan_encoding.get(value,1)

        # -------- GENDER --------
        elif key == 'Gender' and value == 'Male':
            df['gender_Male'] = 1

        # -------- REGION --------
        elif key == 'Region' and value == 'Northwest':
            df['region_Northwest'] = 1
        elif key == 'Region' and value == 'Southeast':
            df['region_Southeast'] = 1
        elif key == 'Region' and value == 'Southwest':
            df['region_Southwest'] = 1

        # -------- BMI --------
        elif key == 'BMI Category' and value == 'Obesity':
            df['bmi_category_Obesity'] = 1
        elif key == 'BMI Category' and value == 'Overweight':
            df['bmi_category_Overweight'] = 1
        elif key == 'BMI Category' and value == 'Underweight':
            df['bmi_category_Underweight'] = 1

        # -------- MARITAL STATUS --------
        elif key == 'Marital Status' and value == 'Unmarried':
            df['marital_status_Unmarried'] = 1

        # -------- SMOKING --------
        elif key == 'Smoking Status' and value == 'Occasional':
            df['smoking_status_Occasional'] = 1
        elif key == 'Smoking Status' and value == 'Regular':
            df['smoking_status_Regular'] = 1

        # -------- EMPLOYMENT --------
        elif key == 'Employment Status' and value == 'Salaried':
            df['employment_status_Salaried'] = 1
        elif key == 'Employment Status' and value == 'Self-Employed':
            df['employment_status_Self-Employed'] = 1

    # ================= DERIVED FEATURE =================
    df['normalized_risk_score'] = calculate_normalized_risk(input_dict['Medical History'])
    df = handle_scaling(input_dict['Age'], df)
    return df

def handle_scaling(age, df):
    if age<=25:
        scaler_object = scaler_young
    else:
        scaler_object = scaler_rest
    cols_to_scale = scaler_object['cols_to_scale']
    scaler = scaler_object['scaler']
    df['income_level']=None
    df[cols_to_scale]=scaler.transform(df[cols_to_scale])
    df.drop('income_level', axis='columns', inplace=True)
    return df


def predict(input_dict):
    input_df = preprocess_input(input_dict)

    if input_dict['Age']<=25:
        prediction = model_young.predict(input_df)
    else:
        prediction = model_rest.predict(input_df)

    return int(prediction)
