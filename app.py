"""
Heart Disease Prediction Streamlit App
Uses the best_model.joblib trained model for predictions
Deploy this to Streamlit Cloud: https://streamlit.io/cloud
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #FF4B4B;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #FF4B4B 0%, #FF6B6B 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    .prediction-box {
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
        text-align: center;
    }
    .positive-result {
        background-color: #ffebee;
        border: 2px solid #ef5350;
    }
    .negative-result {
        background-color: #e8f5e9;
        border: 2px solid #66bb6a;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-size: 1.2rem;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #FF6B6B;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# LOAD MODEL
# ============================================================================
@st.cache_resource
def load_model():
    """Load the trained model from joblib file"""
    try:
        # Try multiple possible paths
        possible_paths = [
            'best_model.joblib',
            'models/best_model.joblib',
            './best_model.joblib',
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                model = joblib.load(path)
                st.success(f"✅ Model loaded successfully from: {path}")
                return model
        
        st.error("❌ Model file not found. Please upload 'best_model.joblib' to your Streamlit Cloud repository.")
        return None
        
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        return None

# ============================================================================
# MAIN APP
# ============================================================================
def main():
    # Header
    st.markdown('<h1 class="main-header">❤️ Heart Disease Prediction App</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Load model
    model = load_model()
    
    if model is None:
        st.warning("⚠️ Please upload your best_model.joblib file to your GitHub repository.")
        st.info("""
        **To deploy on Streamlit Cloud:**
        1. Create a GitHub repository
        2. Upload this `app.py` file
        3. Upload your `best_model.joblib` file to the same repository
        4. Create a `requirements.txt` file with the dependencies
        5. Deploy on https://streamlit.io/cloud
        """)
        
        # Allow manual file upload as backup
        uploaded_file = st.file_uploader("Or upload best_model.joblib here", type=['joblib'])
        if uploaded_file is not None:
            with open("best_model.joblib", "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.success("Model uploaded successfully! Please click 'Rerun' button above.")
            st.stop()
        else:
            st.stop()
    
    # Information section
    with st.expander("ℹ️ About This Application", expanded=False):
        st.write("""
        This application uses a machine learning model to predict the likelihood of heart disease 
        based on various clinical parameters. The model was trained on a comprehensive dataset 
        and achieved high accuracy in predicting heart disease.
        
        **⚠️ Medical Disclaimer:** This tool is for educational and screening purposes only. 
        It should NOT replace professional medical advice, diagnosis, or treatment. 
        Always consult with qualified healthcare professionals for medical decisions.
        """)
    
    # Create two columns for layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📋 Patient Information")
        
        # Demographic Information
        st.markdown("### Demographics")
        age = st.number_input(
            "Age (years)",
            min_value=1,
            max_value=120,
            value=50,
            help="Patient's age in years"
        )
        
        sex = st.selectbox(
            "Sex",
            options=['M', 'F'],
            format_func=lambda x: 'Male' if x == 'M' else 'Female',
            help="Patient's biological sex"
        )
        
        # Clinical Measurements
        st.markdown("### Clinical Measurements")
        
        chest_pain_type = st.selectbox(
            "Chest Pain Type",
            options=['ATA', 'NAP', 'ASY', 'TA'],
            format_func=lambda x: {
                'ATA': 'Atypical Angina',
                'NAP': 'Non-Anginal Pain',
                'ASY': 'Asymptomatic',
                'TA': 'Typical Angina'
            }[x],
            help="Type of chest pain experienced"
        )
        
        resting_bp = st.number_input(
            "Resting Blood Pressure (mm Hg)",
            min_value=50,
            max_value=250,
            value=120,
            help="Resting blood pressure measurement"
        )
        
        cholesterol = st.number_input(
            "Cholesterol (mm/dl)",
            min_value=50,
            max_value=600,
            value=200,
            help="Serum cholesterol level"
        )
        
        fasting_bs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dl",
            options=[0, 1],
            format_func=lambda x: 'Yes' if x == 1 else 'No',
            help="Is fasting blood sugar greater than 120 mg/dl?"
        )
    
    with col2:
        st.subheader("🏥 Medical Tests")
        
        st.markdown("### ECG & Exercise Tests")
        
        resting_ecg = st.selectbox(
            "Resting ECG Results",
            options=['Normal', 'ST', 'LVH'],
            format_func=lambda x: {
                'Normal': 'Normal',
                'ST': 'ST-T Wave Abnormality',
                'LVH': 'Left Ventricular Hypertrophy'
            }[x],
            help="Resting electrocardiogram results"
        )
        
        max_hr = st.number_input(
            "Maximum Heart Rate Achieved",
            min_value=50,
            max_value=250,
            value=150,
            help="Maximum heart rate during exercise test"
        )
        
        exercise_angina = st.selectbox(
            "Exercise-Induced Angina",
            options=['N', 'Y'],
            format_func=lambda x: 'Yes' if x == 'Y' else 'No',
            help="Does exercise induce chest pain?"
        )
        
        oldpeak = st.number_input(
            "Oldpeak (ST Depression)",
            min_value=-5.0,
            max_value=10.0,
            value=0.0,
            step=0.1,
            help="ST depression induced by exercise relative to rest"
        )
        
        st_slope = st.selectbox(
            "ST Slope",
            options=['Up', 'Flat', 'Down'],
            help="Slope of the peak exercise ST segment"
        )
    
    # Prediction button
    st.markdown("---")
    
    if st.button("🔍 Predict Heart Disease Risk", use_container_width=True):
        # Create input dataframe
        input_data = pd.DataFrame({
            'Age': [age],
            'Sex': [sex],
            'ChestPainType': [chest_pain_type],
            'RestingBP': [resting_bp],
            'Cholesterol': [cholesterol],
            'FastingBS': [fasting_bs],
            'RestingECG': [resting_ecg],
            'MaxHR': [max_hr],
            'ExerciseAngina': [exercise_angina],
            'Oldpeak': [oldpeak],
            'ST_Slope': [st_slope]
        })
        
        try:
            # Make prediction
            prediction = model.predict(input_data)[0]
            prediction_proba = model.predict_proba(input_data)[0]
            
            # Display results
            st.markdown("---")
            st.subheader("📊 Prediction Results")
            
            # Create result box
            if prediction == 1:
                result_class = "positive-result"
                result_icon = "⚠️"
                result_text = "HIGH RISK"
                result_message = "The model predicts a **HIGH RISK** of heart disease."
                recommendation = """
                **Recommendations:**
                - 🏥 Consult a cardiologist as soon as possible
                - 📋 Discuss comprehensive cardiac evaluation
                - 💊 Review current medications and lifestyle factors
                - 🚨 Seek immediate medical attention if experiencing symptoms
                """
            else:
                result_class = "negative-result"
                result_icon = "✅"
                result_text = "LOW RISK"
                result_message = "The model predicts a **LOW RISK** of heart disease."
                recommendation = """
                **Recommendations:**
                - 💚 Continue healthy lifestyle habits
                - 🏃 Maintain regular physical activity
                - 🥗 Follow a heart-healthy diet
                - 📅 Schedule regular check-ups with your healthcare provider
                """
            
            # Display prediction
            st.markdown(f"""
            <div class="prediction-box {result_class}">
                <h1>{result_icon} {result_text}</h1>
                <h3>Confidence: {prediction_proba[prediction]*100:.1f}%</h3>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(result_message)
            
            # Probability breakdown
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric(
                    "Probability of No Disease",
                    f"{prediction_proba[0]*100:.1f}%"
                )
            with col_b:
                st.metric(
                    "Probability of Heart Disease",
                    f"{prediction_proba[1]*100:.1f}%"
                )
            
            # Recommendations
            st.markdown("---")
            st.markdown(recommendation)
            
            # Medical disclaimer
            st.warning("""
            **⚠️ Important Medical Disclaimer:**
            This prediction is based on a machine learning model and should be used for 
            screening purposes only. It is NOT a medical diagnosis. Always consult with 
            qualified healthcare professionals for proper medical evaluation and treatment.
            """)
            
            # Input summary
            with st.expander("📄 View Input Summary"):
                st.dataframe(input_data, use_container_width=True)
                
        except Exception as e:
            st.error(f"❌ Error making prediction: {str(e)}")
            st.info("Please check that all input values are valid and the model is loaded correctly.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray; padding: 2rem;'>
        <p>Heart Disease Prediction Model | Developed for Educational Purposes</p>
        <p>⚕️ Always consult healthcare professionals for medical advice</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# RUN APP
# ============================================================================
if __name__ == "__main__":
    main()
