# 🏡 House Price Prediction Using Machine Learning

A Machine Learning web application that predicts house prices based on property features using **Ridge Regression** and **Streamlit**.

Users can enter details such as area, number of bedrooms, bathrooms, parking facilities, and furnishing status to receive an estimated house price.

## 🚀 Project Overview

The objective of this project is to build an end-to-end Machine Learning application, starting from data analysis and preprocessing to model training, evaluation, and deployment through an interactive web interface.

## ✨ Features

- Exploratory Data Analysis (EDA)
- Data cleaning and preprocessing
- Categorical feature encoding
- Correlation analysis and visualization
- Linear Regression, Ridge Regression, and Lasso Regression
- Hyperparameter tuning using GridSearchCV
- Model evaluation using MAE, MSE, RMSE, and R²
- Model serialization using Pickle
- Interactive Streamlit web application
- House price prediction based on user inputs
- Prediction history during the current Streamlit session

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Pickle | Model serialization |
| Streamlit | Web application |

## 🤖 Machine Learning Model

The project evaluates three regression algorithms:

1. Linear Regression
2. Ridge Regression
3. Lasso Regression

**Selected Model: Ridge Regression**

The selected model uses:
- StandardScaler for feature scaling
- Ridge Regression for prediction
- GridSearchCV for hyperparameter tuning

The complete preprocessing and prediction pipeline is saved using Pickle.

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── models/
│   └── ridge_model.pkl
│
├── NOTEBOOKS/
│   ├── house_prediction.ipynb
│   └── Housing.csv
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Nitinthakur18/House-Price-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd House-Price-Prediction
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run main.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📊 Model Evaluation

The models are evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

The notebook contains the exploratory analysis, model training, hyperparameter tuning, and evaluation.

## 🖥️ Application Workflow

1. Enter house property details.
2. Select facilities and furnishing status.
3. Click the Predict House Price button.
4. View the estimated house price.
5. Review previous predictions in the session history.

## 🔮 Future Improvements

- Deploy the application online.
- Add permanent prediction history using a database.
- Improve model performance through additional feature engineering.
- Add interactive data visualizations.
- Explore additional regression algorithms.

## 👨‍💻 Author

**Nitin Thakur**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [Nitinthakur18](https://github.com/Nitinthakur18)

---

⭐ If you find this project useful, consider giving the repository a star!