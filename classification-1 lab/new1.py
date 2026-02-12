import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('iris.csv')

# 1. Show first 5 records
print("First 5 records:\n", df.head())

# 2. Show missing values
print("\nMissing values:\n", df.isnull().sum())

# 3. Show class division
print("\nClass division:\n", df['species'].value_counts())

# 4. Transform 'species' column to numerical
le = LabelEncoder()
df['species'] = le.fit_transform(df['species'])
print("\nTransformed species column:\n", df['species'].head())

# Prepare features and labels
X = df.drop('species', axis=1)
y = df['species']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train model using Gaussian Naive Bayes
model = GaussianNB()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# 5. Accuracy and F1 score
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred, average='weighted'))

# 6. Confusion Matrix (Graphical)
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=le.classes_, yticklabels=le.classes_)
plt.title('Confusion Matrix - Naive Bayes')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.tight_layout()
plt.show()
