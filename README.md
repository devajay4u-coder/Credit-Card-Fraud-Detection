#  Credit Card Fraud Detection

##  Project Overview

This project aims to detect fraudulent credit card transactions using machine learning techniques. The system analyzes transaction data and predicts whether a transaction is legitimate or fraudulent, helping reduce financial losses.

---

##  Objective

* Identify fraudulent transactions from highly imbalanced data
* Apply data preprocessing and feature engineering
* Use machine learning models for classification
* Select the best model based on performance

---

##  Dataset

The dataset used is the **IEEE Credit Card Fraud Detection Dataset**.

Due to large size, the dataset is not included in this repository.
You can download it from:
 https://www.kaggle.com/competitions/ieee-fraud-detection

---

##  Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn
* Matplotlib / Seaborn
* Imbalanced-learn (SMOTE)
* Streamlit (for UI)

---

##  Workflow

### 1. Data Preprocessing

* Handling missing values
* Encoding categorical variables
* Feature scaling

### 2. Handling Imbalanced Data

* Applied **SMOTE (Synthetic Minority Oversampling Technique)**
* Balanced fraud vs non-fraud classes

### 3. Feature Engineering

* Selected important features
* Reduced dimensionality

### 4. Model Training

Multiple models were trained:

* Logistic Regression
* Random Forest
* Decision Tree
* (Add your other models here)

### 5. Model Selection

* Compared models based on accuracy, precision, recall
* Selected the best-performing model

---

##  Model Performance

(Add your actual results here)

Example:

* Accuracy: XX%
* Precision: XX%
* Recall: XX%
* F1 Score: XX%

---

##  How to Run the Project

1. Clone the repository:

```id="a1"
git clone https://github.com/your-username/credit-card-fraud-detection.git
```

2. Navigate to project folder:

```id="a2"
cd credit-card-fraud-detection
```

3. Install dependencies:

```id="a3"
pip install -r requirements.txt
```

4. Run the application:

```id="a4"
streamlit run app.py
```

---

##  Features of the Project

* Fraud detection using ML models
* Handles imbalanced dataset effectively
* Feature scaling and encoding
* Multiple model comparison
* User-friendly interface using Streamlit

---

##  Future Improvements

* Use deep learning models
* Deploy as a web application
* Real-time fraud detection system
* Improve model accuracy with advanced techniques

---

##  Author

Ajay Kumar Deo

---

##  If you like this project

Give it a star on GitHub!
