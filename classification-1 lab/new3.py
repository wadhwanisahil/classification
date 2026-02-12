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
best = 'petal_width'

for col in ['sepal_width', 'petal_length', 'sepal_width']:
    if col != best:
        X = df[[best, col]]
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
        model = GaussianNB()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        print(f"{best} + {col} Accuracy: {accuracy_score(y_test, y_pred):.2f}")
