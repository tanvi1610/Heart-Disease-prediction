Project Overview:



This project presents a Machine Learning based system for predicting the likelihood of heart disease using patient medical and lifestyle data. The objective is to develop an efficient predictive model that can assist in early detection of heart disease and support preventive healthcare. The system is implemented using Python and deployed through a Streamlit web application for real time prediction.



Dataset Description:



The dataset consists of 1000 records and 16 features, including both numerical and categorical variables. It includes important attributes such as age, cholesterol level, blood pressure, heart rate, diabetes, obesity, and lifestyle factors. The target variable is Heart Disease, where 0 indicates absence and 1 indicates presence of disease.



Data Preprocessing:



The dataset is prepared before model training to improve performance and accuracy. The following steps are performed:



Handling missing values

Encoding categorical variables into numerical form

Applying feature scaling using a scaler

Splitting the data into training and testing sets

Model Development



In this project, two Machine Learning algorithms were used:



Logistic Regression was applied as a baseline model for binary classification

Random Forest was used to improve prediction accuracy and handle complex relationships in the data



The models were trained and evaluated, and the best performing model was selected. The final model along with the scaler was saved using pickle files and integrated into the Streamlit application for real time prediction.



Model Performance:



The models were evaluated based on their accuracy and prediction capability. Random Forest generally provided better performance compared to Logistic Regression. The final model predicts whether a patient is at risk of heart disease based on the input features.



How to Run the Project:

Clone the repository

Install required libraries using requirements.txt

Run the application using the command: streamlit run app.py

Conclusion



This project demonstrates how Machine Learning can be effectively applied in the healthcare domain to predict heart disease. It provides a simple and user friendly system that can assist in early diagnosis and decision making.



Future Scope:

Improve model accuracy using advanced algorithms

Use larger and real world datasets

Deploy the application on cloud platforms


Dataset:

“The dataset used in this project was sourced from Kaggle. It contains patient health and lifestyle attributes such as age, cholesterol, blood pressure, smoking habits, and exercise patterns. This dataset is used for predicting the likelihood of heart disease.”

