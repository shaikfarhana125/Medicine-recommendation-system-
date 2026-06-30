import streamlit as st
import sqlite3
import hashlib
import numpy as np
import pandas as pd
import pickle

# DB Setup
conn = sqlite3.connect('users.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    email TEXT,
    password TEXT
)''')
conn.commit()

# Auth functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login_user(username, password):
    c.execute('SELECT * FROM users WHERE username=? AND password=?', (username, hash_password(password)))
    return c.fetchone()

def register_user(username, email, password):
    c.execute('SELECT * FROM users WHERE username=?', (username,))
    if c.fetchone():
        return False
    c.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)', (username, email, hash_password(password)))
    conn.commit()
    return True

# Load ML model and data
svc = pickle.load(open('svc.pkl', 'rb'))
description = pd.read_csv("description.csv")
precautions = pd.read_csv("precautions_df.csv")
medications = pd.read_csv('medications.csv')
diets = pd.read_csv("diets.csv")
workout = pd.read_csv("workout_df.csv")

# Sample placeholder dictionaries
symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}
diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer diseae', 1: 'AIDS', 12: 'Diabetes ', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension ', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal  Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}


# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "page" not in st.session_state:
    st.session_state.page = "Home"

# App Config
st.set_page_config(page_title="Medical Recommendation System", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    body, .main, .block-container {
        background-color: #121212;
        color: white;
    }
    h1, h2, h3 {
        font-weight: bold;
        text-align: center;
    }
    .stTextInput>div>div>input {
        background-color: #1f1f1f;
        color: white;
        border: 1px solid #333;
        border-radius: 8px;
        padding: 0.6rem;
    }
    .stButton button {
        background-color: #2dd4bf;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        border: none;
        margin-top: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        color: #FF4B4B;
    }
    .stTabs [aria-selected="true"] {
        border-bottom: 2px solid #FF4B4B;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Navigation handler
def navigate_to(page_name):
    st.session_state.page = page_name

# Login/Register UI
def login_register_ui():
    st.markdown("<h1>🩺 Disease Prediction System</h1>", unsafe_allow_html=True)
    st.markdown("<h2>🔐 Please Login or Register</h2>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        st.subheader("Login")
        username = st.text_input("Username or Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            user = login_user(username, password)
            if user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid credentials.")

    with tab2:
        st.subheader("Register")
        new_username = st.text_input("New Username")
        new_email = st.text_input("Email")
        new_password = st.text_input("New Password", type="password")
        if st.button("Register"):
            if register_user(new_username, new_email, new_password):
                st.success("Registration successful! You can now log in.")
            else:
                st.error("Username already exists.")

# Main App Interface
def app_ui():
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=60)
        st.markdown(f"<p style='color:white; font-size:16px; font-weight:600;'>{st.session_state.username}</p>", unsafe_allow_html=True)

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.page = "Home"
            st.rerun()

        st.markdown("---")
        st.button("🏠 Home", on_click=lambda: navigate_to("Home"), use_container_width=True)
        st.button("💊 Medicine Prediction", on_click=lambda: navigate_to("Medicine Prediction"), use_container_width=True)
        st.button("ℹ️ About", on_click=lambda: navigate_to("About"), use_container_width=True)
        st.button("✉️ Contact", on_click=lambda: navigate_to("Contact"), use_container_width=True)
        st.button("📰 Blogs", on_click=lambda: navigate_to("Blogs"), use_container_width=True)

    if st.session_state.page == "Home":
        st.markdown("<h2>🏠 Welcome to the Medical Recommendation System</h2>", unsafe_allow_html=True)
        st.markdown("Use the sidebar to navigate through the system.")

    elif st.session_state.page == "Medicine Prediction":
        st.markdown("<h2>💊 Medicine Prediction</h2>", unsafe_allow_html=True)
        selected_symptoms = st.multiselect("Select symptoms", options=list(symptoms_dict.keys()))
        if st.button("Predict Disease"):
            if not selected_symptoms:
                st.warning("Please select at least one symptom.")
            else:
                input_vector = np.zeros(len(symptoms_dict))
                for s in selected_symptoms:
                    if s in symptoms_dict:
                        input_vector[symptoms_dict[s]] = 1
                prediction_index = svc.predict([input_vector])[0]
                predicted_disease = diseases_list.get(prediction_index, "Unknown Disease")

                desc = description[description['Disease'] == predicted_disease]['Description'].values[0]
                pre = precautions[precautions['Disease'] == predicted_disease][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']].values.flatten().tolist()
                med = medications[medications['Disease'] == predicted_disease]['Medication'].tolist()
                die = diets[diets['Disease'] == predicted_disease]['Diet'].tolist()
                wrkout = workout[workout['disease'] == predicted_disease]['workout'].tolist()

                st.success(f"Predicted Disease: {predicted_disease}")
                with st.expander("📋 Description"): st.write(desc)
                with st.expander("💊 Medications"): st.write(", ".join(med) if med else "No medications listed.")
                with st.expander("🥗 Diet"): st.write(", ".join(die) if die else "No diet listed.")
                with st.expander("🏋️ Workout"): st.write(", ".join(wrkout) if wrkout else "No workout listed.")
                with st.expander("🛡️ Precautions"):
                    for i, p in enumerate(pre, 1): st.markdown(f"{i}. {p}")

    elif st.session_state.page == "About":
        st.markdown("<h2>ℹ️ About</h2>", unsafe_allow_html=True)
        st.write("This system predicts diseases based on symptoms and provides medical recommendations.")

    elif st.session_state.page == "Contact":
        st.markdown("<h2>✉️ Contact</h2>", unsafe_allow_html=True)
        st.write("📧 support@medapp.com")
        st.write("📞 +123-456-7890")

    elif st.session_state.page == "Blogs":
        st.markdown("<h2>📰 Health Blogs</h2>", unsafe_allow_html=True)
        st.write("📝 Blog 1: Staying Fit During Winter")
        st.write("📝 Blog 2: Mental Health Awareness")

# Run
if st.session_state.logged_in:
    app_ui()
else:
    login_register_ui()
