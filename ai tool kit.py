
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# ------------------------------------------
# STEP 1: Load Dataset
# ------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target

print("Feature Names:")
print(iris.feature_names)

print("\nTarget Classes:")
print(iris.target_names)

print("\nTotal Samples:", len(X))


# ------------------------------------------
# STEP 2: Split into Training and Testing
# ------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ------------------------------------------
# STEP 3: Train Classification Model
# ------------------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# ------------------------------------------
# STEP 4: Make Predictions
# ------------------------------------------

y_pred = model.predict(X_test)


# ------------------------------------------
# STEP 5: Evaluate Model
# ------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=iris.target_names
))

print("\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)


# ------------------------------------------
# STEP 6: Visualize Confusion Matrix
# ------------------------------------------

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

disp.plot()
plt.title("Confusion Matrix")
plt.show()


# ------------------------------------------
# STEP 7: Predict a New Flower
# ------------------------------------------
# Format:
# [sepal length, sepal width, petal length, petal width]

new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

print("\nNew Flower Prediction:")
print("Predicted Class:",
      iris.target_names[prediction[0]])