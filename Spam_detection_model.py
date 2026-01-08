import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = {
    'number_prefix': ['+91', '+1', '+44', '+91', '+81', '+49', '+1'],
    'length': [10, 10, 10, 13, 12, 13, 11],
    'is_spam': [0, 1, 0, 1, 0, 0, 1]
}

df = pd.DataFrame(data)
df['number_prefix'] = df['number_prefix'].astype('category').cat.codes

X = df[['number_prefix', 'length']]
y = df['is_spam']

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, 'ml_model.pkl')
