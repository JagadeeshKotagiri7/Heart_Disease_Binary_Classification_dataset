# Heart Disease Prediction – Binary Classification

### Machine Learning Web Application

## 📌 About the Project

Heart Disease Prediction is a Machine Learning-based web application developed to predict the possibility of heart disease using health and lifestyle-related parameters.

The project implements a **K-Nearest Neighbors (KNN) classification algorithm** to analyze 20 independent input features and generate binary classification results.

The application is developed using Python and Flask, with an interactive HTML and CSS frontend that allows users to enter their information and receive predictions.

## 🎯 Project Objectives

- Develop a Machine Learning model for heart disease prediction.
- Analyze health and lifestyle-related parameters.
- Implement the KNN classification algorithm.
- Process numerical and categorical input features.
- Integrate the trained ML model with a Flask web application.
- Deploy the application using Render.

## 🌐 Live Application

**Live Demo:** [https://heart-disease-binary-classification-2xlc.onrender.com](https://heart-disease-binary-classification-2xlc.onrender.com)

**GitHub Repository:** [https://github.com/JagadeeshKotagiri7/Heart_Disease_Binary_Classification_dataset](https://github.com/JagadeeshKotagiri7/Heart_Disease_Binary_Classification_dataset)

## 🛠️ Technologies Used

| Category                   | Technologies              |
| -------------------------- | ------------------------- |
| Programming Language       | Python                    |
| Machine Learning Algorithm | K-Nearest Neighbors (KNN) |
| ML Library                 | Scikit-learn              |
| Data Processing            | Pandas, NumPy             |
| Backend Framework          | Flask                     |
| Frontend                   | HTML, CSS                 |
| Model Serialization        | Pickle                    |
| Deployment                 | Render                    |
| Production Server          | Gunicorn                  |
| Version Control            | Git, GitHub               |

## 📊 Input Features

The application accepts 20 independent features.

**Numerical Features**

1. Age
2. Blood Pressure
3. Cholesterol Level
4. BMI
5. Sleep Hours
6. Triglyceride Level
7. Fasting Blood Sugar
8. CRP Level
9. Homocysteine Level

**Categorical Features**

10. Gender
11. Exercise Habits
12. Smoking
13. Family Heart Disease
14. Diabetes
15. High Blood Pressure
16. Low HDL Cholesterol
17. High LDL Cholesterol
18. Alcohol Consumption
19. Stress Level
20. Sugar Consumption

## 🤖 Machine Learning Algorithm

### K-Nearest Neighbors (KNN)

KNN is a supervised Machine Learning algorithm used for classification and regression problems.

In this project, the KNN classifier analyzes the input features and generates predictions based on the nearest data points identified during model training.

**Model Configuration:**

- Algorithm: K-Nearest Neighbors
- Number of Neighbors: 49
- Classification Type: Binary Classification
- Input Features: 20
- Output Classes: 0 and 1

**Prediction Results:**

- Class 0: No heart disease detected by the model.
- Class 1: Heart disease detected by the model.

The trained model is stored in a Pickle file (`Binary_class.pkl`) and loaded into the Flask application.

## ✨ Key Features

- **20 Independent Inputs:** Accepts 20 health and lifestyle-related parameters.
- **Interactive Frontend:** Provides a structured user interface.
- **Machine Learning Integration:** Uses a trained KNN classification model.
- **Categorical Encoding:** Converts categorical inputs into numerical representations.
- **Input Validation:** Handles missing and invalid input values.
- **Missing Value Handling:** Uses a fasting blood sugar median value of 120.0 when that field is left blank.
- **Automated Prediction:** Generates binary classification results.
- **Web Deployment:** Hosted on Render.

## 📁 Project Structure

```text
Heart_Disease_Binary_Classification_dataset/
│
├── templates/
│   └── index.html
│
├── app.py
│
├── Binary_class.pkl
│
├── requirements.txt
│
├── Procfile
│
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/JagadeeshKotagiri7/Heart_Disease_Binary_Classification_dataset.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Heart_Disease_Binary_Classification_dataset
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Browser

```text
http://127.0.0.1:5000/
```

Enter the required information and submit the form to view the prediction.

## 🔄 Application Workflow

1. User opens the web application.
2. User enters the 20 independent input features.
3. Flask receives the submitted form data.
4. Numerical inputs are validated.
5. Categorical inputs are converted into numerical values.
6. Input values are arranged in the required feature order.
7. The trained KNN model processes the input data.
8. The model generates a binary classification result.
9. The prediction is displayed on the frontend.

## ☁️ Deployment

The application is deployed using **Render**.

**Deployment Configuration:**

- Backend: Flask
- Production Server: Gunicorn
- Model File: Binary_class.pkl
- Dependency Management: requirements.txt
- Deployment Configuration: Procfile

**Procfile:**

```text
web: gunicorn app:app
```

## 📚 Skills Demonstrated

- Python Programming
- Machine Learning
- Supervised Learning
- KNN Classification
- Binary Classification
- Data Preprocessing
- Categorical Encoding
- Pandas and NumPy
- Scikit-learn
- Flask Web Development
- HTML and CSS
- Model Integration
- Git and GitHub
- Cloud Deployment

## 🔮 Future Enhancements

- Implement additional classification algorithms.
- Compare model performance using accuracy, precision, recall, and F1-score.
- Add interactive data visualizations.
- Develop a model performance dashboard.
- Improve prediction explanations and feature interpretability.
- Enhance frontend functionality and user experience.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes only. Predictions generated by this application are not medical diagnoses and should not replace professional medical advice or clinical evaluation.

## 👨‍💻 Author

**KOTAGIRI JAGADEESH**

**Data Analyst**

- GitHub: [https://github.com/JagadeeshKotagiri7](https://github.com/JagadeeshKotagiri7)
- Project Repository: [https://github.com/JagadeeshKotagiri7/Heart_Disease_Binary_Classification_dataset](https://github.com/JagadeeshKotagiri7/Heart_Disease_Binary_Classification_dataset)
- Live Application: [https://heart-disease-binary-classification-2xlc.onrender.com](https://heart-disease-binary-classification-2xlc.onrender.com)

---

⭐ If you find this project useful, please consider giving the repository a star!

**Thank you for visiting my project!**
