# Exercise Solutions: Machine Learning

## Exercise 1: Simple Classification Challenge
```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train classifier
clf = DecisionTreeClassifier()
clf.fit(X_train, y_train)

# Make predictions
predictions = clf.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)
print(f"Accuracy: {accuracy}")

# Test with new examples
new_examples = [[5.1, 3.5, 1.4, 0.2], [6.2, 2.8, 4.8, 1.8]]
new_predictions = clf.predict(new_examples)
print(f"Predictions for new examples: {new_predictions}")
```

## Exercise 2: Data Analysis Project
```python
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# Create sample student data
data = {
    'study_hours': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'test_score': [45, 52, 60, 68, 75, 80, 85, 90, 92, 95]
}

df = pd.DataFrame(data)
print("Student Data:")
print(df)

# Simple linear regression
X = np.array(df['study_hours']).reshape(-1, 1)
y = np.array(df['test_score'])

model = LinearRegression()
model.fit(X, y)

# Predict score for 7 hours of study
predicted_score = model.predict([[7]])
print(f"Predicted score for 7 hours of study: {predicted_score[0]:.2f}")
```

## Exercise 3: Classification Challenge
```python
from sklearn.neighbors import KNeighborsClassifier
import numpy as np

# Create simple dataset (height, weight) for classification
# 0 = male, 1 = female
data = np.array([[170, 70], [160, 55], [180, 80], [155, 50], [175, 75], [165, 58]])
labels = np.array([0, 1, 0, 1, 0, 1])

# Create and train classifier
clf = KNeighborsClassifier(n_neighbors=3)
clf.fit(data, labels)

# Make predictions
new_person = [[172, 65]]
prediction = clf.predict(new_person)
print(f"Prediction for person with height 172cm and weight 65kg: {'Male' if prediction[0] == 0 else 'Female'}")
```

## Exercise 4: Regression Understanding

**What regression is in machine learning:**
Regression is a type of machine learning where we predict continuous values (like numbers) rather than categories. It's used to understand relationships between variables and make predictions about numerical outcomes.

**How it's different from classification:**
- Classification predicts categories or classes (like "spam" or "not spam")
- Regression predicts continuous values (like "price of house" or "temperature")

**3 real-world examples of regression problems:**
1. Predicting house prices based on size, location, and features
2. Estimating a student's test score based on study time and attendance
3. Forecasting sales for the next quarter based on historical data

## Exercise 5: ML Ethics Discussion

**Potential problems with ML systems:**
- Bias in training data leading to unfair outcomes
- Lack of transparency in decision-making
- Privacy concerns with personal data usage
- Over-reliance on technology without human oversight

**How bias can be introduced in ML models:**
- Training data that reflects historical biases
- Unrepresentative samples in datasets
- Poor feature selection that emphasizes unfair characteristics
- Inadequate testing for fairness across different groups

**Why ethics is important in AI development:**
Ethics ensures that AI systems are fair, transparent, and beneficial to society. It helps prevent harm, protects individual rights, and builds trust in AI technologies.

## Exercise 6: Problem-Solving Challenge

**Problem:** Improving student learning outcomes in schools

**ML approach:** Classification and regression
- Classification: Predict which students are at risk of falling behind
- Regression: Predict student performance based on various factors

**Data needed:**
- Student demographics
- Academic performance history
- Attendance records
- Study habits and time spent on homework
- Socioeconomic factors

**How the solution would help:**
- Early identification of at-risk students
- Personalized learning recommendations
- Resource allocation to support struggling students
- Improved educational outcomes and reduced dropout rates