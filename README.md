# 🧬 GlucaGuard AI: Early Stage Diabetes Risk Prediction System

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

Developed by **Fateha Hossain Anushka** | [Portfolio](https://fatehahossainanushka.vercel.app/)

---

## 🌟 Project Overview

**GlucaGuard AI** is a state-of-the-art machine learning application designed to provide early-stage screening for diabetes risk. By analyzing common physiological symptoms and clinical indicators, the system offers an intelligent assessment of metabolic health, empowering individuals and healthcare providers with data-driven insights.

### 🔬 Why This Project?
Diabetes is often a "silent" condition in its early stages. Early detection is critical for effective management and prevention of severe complications. This project was built to:
- Provide a **fast, accessible, and high-precision** screening tool.
- Utilize real-world clinical data from the **Sylhet Diabetes Hospital, Bangladesh**.
- Bridge the gap between clinical data and user-friendly AI technology.

---

## 📊 Dataset & Model Performance

### Dataset Information
- **Source**: UCI Machine Learning Repository (#529) - Early Stage Diabetes Risk Prediction Dataset.
- **Data Collection**: Collected from patients at **Sylhet Diabetes Hospital, Sylhet, Bangladesh**.
- **Sample Size**: 520 records.
- **Features**: 16 clinical indicators (Age, Gender, Polyuria, Polydipsia, etc.).

### Model Performance
The system uses a **Random Forest Classifier** optimized for clinical sensitivity.
- **Accuracy**: ~99.1%
- **Precision/Recall**: Highly balanced performance across both Positive and Negative risk classes.
- **Preprocessing**: Robust feature encoding and scaling using `StandardScaler`.

---

## 🛠️ Technologies Used

### Core Stack
- **Language**: Python 3.10+
- **Machine Learning**: Scikit-Learn, NumPy, Pandas
- **Web Interface**: Streamlit (with Custom CSS for Premium UI)
- **Model Storage**: Joblib

### Tools & UI
- **Styling**: Glassmorphism, Responsive CSS Media Queries
- **Visualization**: Seaborn, Matplotlib (used during EDA)
- **Deployment**: Streamlit Community Cloud

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed. It is recommended to use a virtual environment.

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/anushka06onu/Diabetes-Risk-Prediction.git

# Navigate to project directory
cd Diabetes-Risk-Prediction

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the App Locally
```bash
streamlit run app.py
```

---

## 🌍 Deployment (Live Link)

The application is deployed on **Streamlit Community Cloud**. You can access it live here:

👉 **[Launch GlucaGuard AI Live](https://diabetes-risk-prediction-anushka.streamlit.app/)** *(Placeholder - Update this link after deploying on Streamlit Cloud)*

---

## 📈 Analysis & Workflow

The full end-to-end development process is documented in `notebook/analysis.ipynb`, covering:
1. **EDA**: Shape analysis, missing value checks, and class balancing.
2. **Visualization**: Symptom-wise distribution charts and correlation heatmaps.
3. **Preprocessing**: One-hot encoding for binary symptoms and gender.
4. **Training**: Random Forest model implementation.
5. **Serialization**: Saving the `model`, `scaler`, and `features` for the web app.

---

## ⚖️ Disclaimer
*This application is for **educational and screening purposes only**. It does not constitute a clinical medical diagnosis. Please consult a qualified healthcare professional for medical advice and official testing.*

---

## 🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

**Fateha Hossain Anushka**  
[Portfolio](https://fatehahossainanushka.vercel.app/) | [GitHub](https://github.com/anushka06onu)