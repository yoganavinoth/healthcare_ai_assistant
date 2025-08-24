import streamlit as st
import google.generativeai as genai
import fitz  # PyMuPDF for PDF reading

# Configure API key
genai.configure(api_key="AIzaSyCbklp-4liOeh3M4dfeXA4ZajML52D_Zuw")  # Replace with your actual API key

# Load model
model = genai.GenerativeModel("gemini-1.5-flash")

# Page config with title and icon
st.set_page_config(
    page_title="Healthcare AI Assistant",
    layout="centered",
    page_icon="🩺"
)

# Custom CSS for mobile-friendly and professional look
st.markdown("""
    <style>
    body {
        background-color: #f0f4f8;
    }
    .stApp {
        background-color: #ffffff;
        padding: 2% 5%;
        border-radius: 15px;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
    }
    h1 {
        text-align: center;
        color: #1565c0;
        font-size: 30px;
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox div {
        font-size: 18px;
    }
    button {
        font-size: 18px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Title and image
st.image("https://cdn-icons-png.flaticon.com/512/3774/3774299.png", width=100)
st.title("AI-Powered Healthcare Assistant")

# Sidebar/menu
menu = st.selectbox("Choose a Feature", [
    "Symptom Checker",
    "Health Q&A Chatbot",
    "Diet & Fitness Plan",
    "Prescription Explanation (PDF)",
    "Multilingual Support (English/Tamil)",
    "Health Report Analyzer (PDF)",
    "Heart Disease Risk Prediction"
])

# Helper Functions
def get_response(prompt):
    response = model.generate_content(prompt)
    return response.text

def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# 1. Symptom Checker
if menu == "Symptom Checker":
    symptoms = st.text_area("Describe your symptoms")
    if st.button("Check Health Condition"):
        prompt = f"Act like a medical assistant. Analyze these symptoms and provide possible health conditions and advice: {symptoms}"
        st.success(get_response(prompt))

# 2. Health Q&A Chatbot
elif menu == "Health Q&A Chatbot":
    question = st.text_input("Ask your health question")
    if st.button("Get Answer"):
        prompt = f"Answer this health question in a simple and friendly way: {question}"
        st.success(get_response(prompt))

# 3. Diet & Fitness Plan
elif menu == "Diet & Fitness Plan":
    goal = st.text_input("What is your health goal?")
    age = st.number_input("Age", min_value=10, max_value=100, step=1)
    gender = st.selectbox("Gender", ["Male", "Female"])
    if st.button("Generate Plan"):
        prompt = f"Create a detailed diet and fitness plan for a {age}-year-old {gender} whose goal is: {goal}"
        st.success(get_response(prompt))

# 4. Prescription Explanation (PDF)
elif menu == "Prescription Explanation (PDF)":
    uploaded_file = st.file_uploader("Upload your prescription PDF", type="pdf")
    if uploaded_file and st.button("Explain Prescription"):
        text = extract_text_from_pdf(uploaded_file)
        prompt = f"Explain this medical prescription in simple terms for a normal patient to understand: {text}"
        st.success(get_response(prompt))

# 5. Multilingual Support
elif menu == "Multilingual Support (English/Tamil)":
    user_text = st.text_area("Enter your message (in Tamil or English)")
    language = st.selectbox("Select output language", ["English", "Tamil"])
    if st.button("Translate & Respond"):
        prompt = f"Respond to this in {language}: {user_text}"
        st.success(get_response(prompt))

# 6. Health Report Analyzer (PDF)
elif menu == "Health Report Analyzer (PDF)":
    uploaded_file = st.file_uploader("Upload your health report PDF", type="pdf")
    if uploaded_file and st.button("Analyze Report"):
        text = extract_text_from_pdf(uploaded_file)
        prompt = f"Act like a doctor. Analyze this report and explain the findings in simple terms: {text}"
        st.success(get_response(prompt))

# 7. Heart Disease Risk Prediction
elif menu == "Heart Disease Risk Prediction":
    st.subheader("Enter Your Medical Details")

    age = st.number_input("Age", min_value=1, max_value=120)
    gender = st.selectbox("Gender", ["Male", "Female"])
    chest_pain_type = st.selectbox("Chest Pain Type", ["Typical angina", "Atypical angina", "Non-anginal pain", "Asymptomatic"])
    resting_bp = st.number_input("Resting Blood Pressure (mm Hg)")
    cholesterol = st.number_input("Serum Cholesterol (mg/dl)")
    fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["Yes", "No"])
    resting_ecg = st.selectbox("Resting ECG Result", ["Normal", "ST-T wave abnormality", "Left ventricular hypertrophy"])
    max_hr = st.number_input("Maximum Heart Rate Achieved")
    exercise_angina = st.selectbox("Exercise Induced Angina", ["Yes", "No"])

    if st.button("Predict Heart Disease Risk"):
        prompt = f"""
        A person has the following health details:
        - Age: {age}
        - Gender: {gender}
        - Chest Pain Type: {chest_pain_type}
        - Resting Blood Pressure: {resting_bp} mm Hg
        - Serum Cholesterol: {cholesterol} mg/dl
        - Fasting Blood Sugar > 120 mg/dl: {fasting_bs}
        - Resting ECG Result: {resting_ecg}
        - Max Heart Rate Achieved: {max_hr}
        - Exercise Induced Angina: {exercise_angina}

        Based on the above data, predict whether this person is at risk of heart disease in the near future.
        Provide a simple explanation and suggestions to reduce the risk if any.
        """
        st.success(get_response(prompt))
