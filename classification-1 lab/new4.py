from itertools import combinations
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score
import pandas as pd
# Load the dataset
df = pd.read_csv('iris.csv')
# Convert species to numeric if needed
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['species'] = le.fit_transform(df['species'])
# Target
y = df['species']
# Let's say 'sepal_length' is best (based on previous result)
best = 'sepal_length'
features = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']

for combo in combinations(features, 2):
    X = df[list(combo)]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    model = GaussianNB()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"{combo[0]} + {combo[1]} Accuracy: {accuracy_score(y_test, y_pred):.2f}")
