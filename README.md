# Heart Disease Prediction Streamlit App 🫀

A machine learning web application for predicting heart disease risk based on clinical parameters.

## 📋 Files Needed for Deployment

You need these 3 files to deploy on Streamlit Cloud:

1. **app.py** - The main Streamlit application
2. **requirements.txt** - Python dependencies
3. **best_model.joblib** - Your trained model file

## 🚀 How to Deploy on Streamlit Cloud

### Step 1: Create a GitHub Repository

1. Go to https://github.com and log in
2. Click the "+" icon → "New repository"
3. Name it: `heart-disease-prediction` (or any name you prefer)
4. Make it Public
5. Click "Create repository"

### Step 2: Upload Your Files

You have two options:

#### Option A: Upload via GitHub Web Interface (Easiest)

1. On your new repository page, click "uploading an existing file"
2. Drag and drop these 3 files:
   - `app.py`
   - `requirements.txt`
   - `best_model.joblib`
3. Click "Commit changes"

#### Option B: Use GitHub Desktop or Git Commands

```bash
git clone https://github.com/YOUR-USERNAME/heart-disease-prediction.git
cd heart-disease-prediction
# Copy your 3 files here
git add .
git commit -m "Initial commit"
git push
```

### Step 3: Deploy on Streamlit Cloud

1. Go to https://streamlit.io/cloud
2. Click "Sign in" and use your GitHub account
3. Click "New app"
4. Select:
   - **Repository:** your-username/heart-disease-prediction
   - **Branch:** main
   - **Main file path:** app.py
5. Click "Deploy!"

### Step 4: Wait for Deployment

- Deployment typically takes 2-5 minutes
- You'll get a URL like: `https://your-app-name.streamlit.app`
- Share this URL with anyone who needs to use the app!

## 📁 File Structure

```
heart-disease-prediction/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── best_model.joblib        # Your trained ML model
└── README.md                # This file (optional)
```

## 🧪 Testing Your App

Once deployed, test with these sample cases:

### High Risk Profile:
- Age: 65, Sex: Male
- Chest Pain: Asymptomatic
- BP: 160, Cholesterol: 300
- Fasting BS: Yes
- ECG: ST, Max HR: 110
- Exercise Angina: Yes
- Oldpeak: 2.5, ST Slope: Flat

### Low Risk Profile:
- Age: 35, Sex: Female
- Chest Pain: Atypical Angina
- BP: 110, Cholesterol: 180
- Fasting BS: No
- ECG: Normal, Max HR: 170
- Exercise Angina: No
- Oldpeak: 0.0, ST Slope: Up

## 🔧 Troubleshooting

### Model Not Loading?
- Ensure `best_model.joblib` is uploaded to GitHub
- Check that the file name is exactly `best_model.joblib`
- Verify the file is in the root directory, not in a subfolder

### Deployment Fails?
- Check the logs in Streamlit Cloud
- Verify `requirements.txt` has all dependencies
- Make sure scikit-learn version matches your training environment

### Need to Update?
1. Edit files on GitHub
2. Commit changes
3. Streamlit Cloud will automatically redeploy

## 📊 Model Information

This app uses a trained machine learning model (Random Forest or Logistic Regression) 
that predicts heart disease based on 11 clinical features:

- Age, Sex, Chest Pain Type
- Resting Blood Pressure, Cholesterol
- Fasting Blood Sugar, Resting ECG
- Maximum Heart Rate, Exercise Angina
- Oldpeak, ST Slope

**Model Performance:**
- Accuracy: ~87-89%
- Recall: ~88-92%
- ROC AUC: ~93%

## ⚠️ Medical Disclaimer

This application is for **educational and screening purposes only**. 

It should NOT replace professional medical advice, diagnosis, or treatment. 
Always consult with qualified healthcare professionals for medical decisions.

## 📧 Support

If you have issues deploying:
1. Check Streamlit Cloud documentation: https://docs.streamlit.io/
2. Verify all files are uploaded correctly
3. Check GitHub repository visibility is set to Public

## 🎓 Project Information

Developed as part of AI/ML capstone project at TU Dublin.

---

**Happy Deploying! 🚀**
