from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

file = Path('data/drug200.csv')
if not file.exists():
    raise SystemExit('Download drug200.csv from the linked Kaggle dataset into data/')
df = pd.read_csv(file)
expected = {'Age','Sex','BP','Cholesterol','Na_to_K','Drug'}
if not expected.issubset(df.columns):
    raise SystemExit(f'Missing columns: {expected - set(df.columns)}')
print('Shape:', df.shape)
print('Missing values:\n', df.isna().sum())
print('Drug class counts:\n', df['Drug'].value_counts())
X = df.drop(columns='Drug')
y = df['Drug']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
pre = ColumnTransformer([
    ('categorical', OneHotEncoder(handle_unknown='ignore'), ['Sex','BP','Cholesterol'])
], remainder='passthrough')
model = Pipeline([('preprocess',pre), ('classifier',DecisionTreeClassifier(max_depth=4,random_state=42))])
model.fit(X_train,y_train)
pred = model.predict(X_test)
print('Held-out accuracy:', round(accuracy_score(y_test,pred),3))
print(classification_report(y_test,pred,zero_division=0))
print('Educational demonstration only; do not use for drug selection.')
