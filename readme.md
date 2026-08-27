# CarDekho Predict Karo 🚗

### Used Car Price Prediction using Machine Learning

CarDekho Predict Karo is a machine learning project that predicts the estimated selling price of a used car from its specifications.

I built this project to go beyond training a model in a notebook and actually put the model into an application that people can interact with. The final application includes a price prediction page, market analytics, and a small scenario simulator where users can change vehicle details and see how the model's estimate changes.

The application is built with **Python, Scikit-learn, and Streamlit**.

---

## Why this project?

Used-car pricing depends on a combination of factors rather than a single variable. Things like the age of the vehicle, kilometres driven, engine, mileage, power, fuel type, transmission and the particular car model can all be relevant when estimating its resale value.

I wanted to see whether these factors could be used to build a useful regression model and then turn that model into a simple application.

The project therefore started as a machine learning problem and gradually became an end-to-end application.

---

# What the application does

There are three main things users can do.

### 🔮 Predict

Enter the details of a car and get an estimated resale price from the trained machine learning model.

### 📊 Analyze

Explore the used-car dataset through charts and visualizations to understand the data and some of the patterns within it.

### 🧪 Simulate

Create a hypothetical car configuration and see what the trained model estimates for it.

The simulator can also compare two configurations. For example, a user can change the vehicle age or kilometres driven and compare the model's estimate for the original and modified configuration.

The simulator uses the **same trained model and preprocessing pipeline as the main prediction system**. It does not use a separate pricing formula.

---

# Machine Learning

## 1. Defining the problem

The target variable for this project is:

```text
selling_price
```

Since the target is a continuous numerical value, this is a **supervised regression problem**.

The model receives information about a vehicle and learns the relationship between those features and the selling price present in the training data.

Some of the features used include:

* Vehicle age
* KM driven
* Mileage
* Engine
* Max power
* Seats
* Model
* Fuel type
* Transmission type
* Seller type

---

# 2. Exploring the dataset

Before training the model, I spent time understanding the dataset through exploratory data analysis.

The EDA was used to look at:

* The distribution of selling prices
* Vehicle age
* Kilometres driven
* Mileage
* Engine size
* Maximum power
* Number of seats
* Fuel types
* Transmission types
* Seller types
* Relationships between vehicle features and selling price
* Missing values
* Unusual values and potential outliers

The exploratory analysis is included in:

```text
edaa.ipynb
```

This part was useful because it gave me a better understanding of the data before deciding how to prepare it for modelling.

---

# 3. Data preprocessing

The dataset contains both numerical and categorical features.

For example:

```text
Numerical
→ Vehicle Age
→ KM Driven
→ Mileage
→ Engine
→ Max Power
→ Seats

Categorical
→ Model
→ Fuel Type
→ Transmission
→ Seller Type
```

These different types of features cannot simply be passed into the model in their original form.

So I created a preprocessing pipeline that transforms the input data into the format required by the model.

The important part here is that the preprocessing used during prediction is the same preprocessing used when the model was trained.

The trained preprocessing object is saved as:

```text
models/preprocessor.pkl
```

---

# 4. Model selection

The final model used in the application is a:

## Random Forest Regressor

I chose a tree-based model because used-car prices are not necessarily related to individual features in a simple linear way.

For example, the relationship between vehicle age and price can depend on other factors such as the model, fuel type, mileage, engine and kilometres driven.

A Random Forest can capture these types of non-linear relationships and interactions between features.

It also provides an ensemble of decision trees instead of relying on a single tree, which makes it a practical choice for this type of tabular regression problem.

### If you tested multiple models

If your notebook contains results from multiple algorithms, this is where they should be documented.

For example:

| Model             |            R² |           MAE |          RMSE |
| ----------------- | ------------: | ------------: | ------------: |
| Linear Regression |   `ADD VALUE` |   `ADD VALUE` |   `ADD VALUE` |
| Decision Tree     |   `ADD VALUE` |   `ADD VALUE` |   `ADD VALUE` |
| Random Forest     | **ADD VALUE** | **ADD VALUE** | **ADD VALUE** |

Based on the actual validation results, the model that performed best was selected for the final application.

**Only keep this comparison if you actually trained and evaluated these models.**

If you only trained Random Forest, simply say that Random Forest was selected based on the characteristics of the problem and your experimentation.

---

# 5. Model evaluation

Since this is a regression problem, I evaluated the model using regression metrics.

The main metrics are:

### R² Score

R² gives an indication of how much of the variation in selling price is explained by the model.

### MAE

Mean Absolute Error tells us the average absolute difference between the actual selling price and the predicted price.

### RMSE

Root Mean Squared Error gives more weight to larger errors, so it helps identify whether the model occasionally makes relatively large prediction mistakes.

### Results

Replace the following with the actual results from your model:

| Metric   |         Result |
| -------- | -------------: |
| R² Score | **YOUR VALUE** |
| MAE      | **YOUR VALUE** |
| RMSE     | **YOUR VALUE** |

I prefer showing the actual metrics here rather than describing the model as "highly accurate" without evidence.

---

# 6. Saving the model

Once the model was trained and evaluated, I saved the trained components so that the Streamlit application could use them without retraining every time.

The model files are:

```text
models/
├── random_forest_model.pkl
├── preprocessor.pkl
└── model_metrics.pkl
```

The application loads these saved artifacts when making predictions.

---

# 7. Prediction pipeline

The prediction page follows this general flow:

```text
User enters vehicle details
          ↓
Create input DataFrame
          ↓
Load saved preprocessor
          ↓
Transform input
          ↓
Load Random Forest model
          ↓
Generate prediction
          ↓
Display estimated selling price
```

The prediction logic is kept in the project's utility code rather than rebuilding the complete ML pipeline inside each page.

This also makes it possible for other parts of the application to reuse the same prediction process.

---

# Market Scenario Simulator

One of the features I added after the basic prediction system was working was the **Market Scenario Simulator**.

The idea is simple: instead of entering one car and receiving one prediction, users can experiment with different configurations.

For example:

```text
Base Scenario
Age: 5 years
KM Driven: 60,000
Fuel: Diesel
Transmission: Manual
        ↓
Model Prediction
        ↓
₹5.80 Lakh
```

The user can then change the configuration:

```text
New Scenario
Age: 3 years
KM Driven: 40,000
Fuel: Diesel
Transmission: Manual
        ↓
Model Prediction
        ↓
₹6.35 Lakh
```

The application compares the two actual predictions:

```text
Estimated value changed by ₹55,000.
```

The simulator is not trying to establish a causal relationship between a feature and price.

For example, if changing the vehicle age results in a different prediction, the application does not claim that the age alone caused that difference.

It simply shows how the **trained model responds to the new combination of inputs**.

---

# Analytics

The Analytics page provides a visual way to explore the dataset.

The purpose of this section is different from the prediction page.

The prediction page asks:

> What does the model estimate for this particular car?

The analytics section asks:

> What can we observe in the dataset?

This provides some context around the data used to train the model.

---

# Home Page

The Home page acts as the starting point for the application.

Rather than making it another prediction form, I used it as a gateway to the main parts of the project:

```text
                    HOME
                      │
          ┌───────────┼───────────┐
          ↓           ↓           ↓
       Predict     Analytics   Simulator
          │           │           │
          ↓           ↓           ↓
       Estimate     Explore     Experiment
```

The idea is to make the application feel like one product instead of several unrelated Streamlit pages.

---

# User Interface

The application uses a custom dark-themed interface with a glassmorphism-inspired design.

I used custom CSS to style the Streamlit components and create a more application-like interface.

Some of the UI elements include:

* Dark background
* Glass-style containers
* Rounded cards
* Custom buttons
* Gradient effects
* Interactive navigation
* Prediction result cards
* Responsive layouts

The design is intentionally kept separate from the machine learning logic so that changes to the interface do not require changes to the prediction pipeline.

---

# Project Structure

```text
cardekho-predict-karo/
│
├── app.py
│
├── pages/
│   ├── home.py
│   ├── predict.py
│   ├── analytics.py
│   ├── about.py
│   └── _shared.py
│
├── utils/
│   ├── helpers.py
│   └── prediction.py
│
├── models/
│   ├── model_metrics.pkl
│   ├── preprocessor.pkl
│   └── random_forest_model.pkl
│
├── data/
│   └── cardekho_imputated.csv
│
├── assets/
│   ├── logo.png
│   └── style.css
│
├── edaa.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Technologies Used

### Programming

* Python

### Data Processing

* Pandas
* NumPy

### Machine Learning

* Scikit-learn
* Random Forest Regressor

### Visualization

* Matplotlib / Plotly

### Application

* Streamlit

### Model Persistence

* Pickle / Joblib

### Styling

* Custom CSS

Only keep the libraries that are actually present in your project.

---

# Dataset

The project uses a used-car dataset containing vehicle specifications and selling prices.

The dataset includes information related to:

* Car model
* Vehicle age/year
* Kilometres driven
* Fuel type
* Seller type
* Transmission
* Mileage
* Engine
* Maximum power
* Seats
* Selling price

**Dataset source:** `ADD YOUR ACTUAL SOURCE HERE`

If the dataset is from a public platform, include the original dataset link and its license/usage information.

---

# Running the Project

## Requirements

You need:

* Python 3.x
* pip
* Git

## Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cardekho-predict-karo.git
cd cardekho-predict-karo
```

## Create a virtual environment

### Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app.py
```

Streamlit will provide the local URL in the terminal.

---

# Screenshots

Add screenshots from the actual application here.

## Home

![Home Page](assets/screenshots/home.png)

## Prediction

![Prediction Page](assets/screenshots/prediction.png)

## Analytics

![Analytics Page](assets/screenshots/analytics.png)

## Market Scenario Simulator

![Market Scenario Simulator](assets/screenshots/simulator.png)

---

# Limitations

The predicted price should be treated as an estimate produced by the trained model.

A real used-car price can depend on many factors that may not be available in the dataset, such as:

* Actual vehicle condition
* Accident history
* Service history
* Number of previous owners
* Location
* Local demand
* Cosmetic condition
* Negotiation
* Current market conditions

The simulator has the same limitation.

A change in prediction between two scenarios does not mean that one particular feature is responsible for the entire change.

---

# What I learned

This project gave me experience with more than just training a machine learning model.

I worked through the full process:

```text
Data
 ↓
Exploratory Data Analysis
 ↓
Preprocessing
 ↓
Model Training
 ↓
Model Evaluation
 ↓
Model Persistence
 ↓
Prediction Pipeline
 ↓
Streamlit Application
 ↓
Interactive Analytics
 ↓
Scenario Simulation
```

One of the things I found particularly important was keeping the preprocessing used during training consistent with the preprocessing used during prediction.

I also learned that putting a model into an application introduces a different set of problems from simply training the model. Inputs need to be handled correctly, the saved artifacts need to be loaded reliably, and the prediction needs to be presented in a way that makes sense to someone who isn't looking at the underlying code.

The scenario simulator was another useful part of the project because it made the model more interactive. Instead of only asking the model for one prediction, users can experiment with different input combinations and observe the resulting estimates.

---

# Future Improvements

If I continue developing the project, some of the things I would like to work on are:


* More recent used-car data
* SHAP-based model explainability
* Prediction uncertainty
* Location-based pricing
* Additional vehicle-condition features
* Automated model retraining
* Better production deployment and monitoring

