
# --- Cell 0 ---
import pandas as pd
import numpy as np

from scipy.io import arff
from sklearn.preprocessing import LabelEncoder, StandardScaler

train_data, train_meta = arff.loadarff('KDDTrain+.arff')
test_data, test_meta = arff.loadarff('KDDTest+.arff')

train_df = pd.DataFrame(train_data)
test_df = pd.DataFrame(test_data)

print("Training Data Shape:", train_df.shape)
print("Testing Data Shape:", test_df.shape)




# --- Cell 1 ---
train_df['wrong_fragment'].value_counts()

# --- Cell 2 ---
train_df.info()
train_df.describe()
train_df['class'].value_counts()
train_df.isnull().sum()

# --- Cell 3 ---


# --- Cell 5 ---
#Decoding Byte Strings
for col in train_df.columns: 
    if train_df[col].dtype == object:
        train_df[col] = train_df[col].apply(
            lambda x: x.decode('utf-8') if isinstance(x, bytes) else x
        )

for col in test_df.columns:
    if test_df[col].dtype == object:
        test_df[col] = test_df[col].apply(
            lambda x: x.decode('utf-8') if isinstance(x, bytes) else x
        )

# --- Cell 6 ---
print("\nMissing values in training set:")
print(train_df.isnull().sum().sum())

print("\nMissing values in testing set:")
print(test_df.isnull().sum().sum())

# --- Cell 7 ---


# --- Cell 8 ---
#encoding
categorical_cols = ['protocol_type', 'service', 'flag']

for col in categorical_cols:
    le = LabelEncoder()

    combined = pd.concat([train_df[col], test_df[col]])

    le.fit(combined)

    train_df[col] = le.transform(train_df[col])
    test_df[col] = le.transform(test_df[col])

# --- Cell 9 ---
#target variable transformation
train_df['class'] = train_df['class'].apply(
    lambda x: 0 if x == 'normal' else 1
)

test_df['class'] = test_df['class'].apply(
    lambda x: 0 if x == 'normal' else 1
)

# --- Cell 10 ---
# feature target separation
X_train = train_df.drop('class', axis=1)
y_train = train_df['class']

X_test = test_df.drop('class', axis=1)
y_test = test_df['class']

# --- Cell 11 ---
print(y_train.value_counts())
print(y_train.value_counts(normalize=True) * 100)

# --- Cell 12 ---
# Feature Scailing
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)

# --- Cell 13 ---
# scaled  for svm
# original for random forest

X_train_scaled
y_train

X_test_scaled
y_test

# --- Cell 15 ---
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Create SVM classifier
svm_model = SVC(kernel='rbf', random_state=42)

# Train the model
svm_model.fit(X_train_scaled, y_train)

# Make predictions
y_pred = svm_model.predict(X_test_scaled)

# --- Cell 16 ---
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

# --- Cell 18 ---
cm = confusion_matrix(y_test, y_pred)

print(cm)

# --- Cell 19 ---
print(classification_report(y_test, y_pred))

# --- Cell 20 ---
# visualizing the confusion matrix
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_predictions(y_test, y_pred)

plt.title("SVM Confusion Matrix")
plt.show()

# --- Cell 22 ---
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# Create model

rf_model = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)


# Train model
rf_model.fit(X_train, y_train)

# Predictions
y_pred_rf = rf_model.predict(X_test)

# Evaluation
print("Accuracy:",
      accuracy_score(y_test, y_pred_rf))

print("\nClassification Report:")
print(classification_report(y_test, y_pred_rf))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred_rf))



# --- Cell 23 ---
from sklearn.metrics import confusion_matrix

print(confusion_matrix(y_test, y_pred))


# --- Cell 24 ---


# --- Cell 25 ---
print(train_df['class'].unique()[:10])

print(y_train.value_counts())

print(confusion_matrix(y_test, y_pred_rf))

# --- Cell 26 ---

from sklearn.metrics import classification_report

print(classification_report(y_test, y_pred_rf))

# --- Cell 27 ---
print(y_train.value_counts(normalize=True))
print(y_test.value_counts(normalize=True))

# --- Cell 29 ---
from sklearn.ensemble import GradientBoostingClassifier

xgb_model = GradientBoostingClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    random_state=42,
    
)

xgb_model.fit(X_train, y_train)

y_pred_xgb = xgb_model.predict(X_test)


# --- Cell 30 ---
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

print("Accuracy:", accuracy_score(y_test, y_pred_xgb))

print(classification_report(y_test, y_pred_xgb))

print(confusion_matrix(y_test, y_pred_xgb))

# --- Cell 32 ---
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

X = train_df.drop('class', axis=1)
y = train_df['class']

X_train_temp, X_test_temp, y_train_temp, y_test_temp = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

rf_model_random = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

rf_model_random.fit(X_train_temp, y_train_temp)

y_pred_temp = rf_model_random.predict(X_test_temp)

print("Accuracy:", accuracy_score(y_test_temp, y_pred_temp))

# --- Cell 33 ---
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# Confusion Matrix
cm = confusion_matrix(y_test_temp, y_pred_temp)

print("Confusion Matrix:")
print(cm)

# --- Cell 34 ---
ConfusionMatrixDisplay(confusion_matrix=cm).plot()

plt.title("Random Forest Confusion Matrix")
plt.show()

# --- Cell 35 ---
from sklearn.metrics import classification_report

print(classification_report(y_test_temp, y_pred_temp))

# --- Cell 36 ---
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

accuracy = accuracy_score(y_test_temp, y_pred_temp)
precision = precision_score(y_test_temp, y_pred_temp)
recall = recall_score(y_test_temp, y_pred_temp)
f1 = f1_score(y_test_temp, y_pred_temp)

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1-Score : {f1:.4f}")

# --- Cell 38 ---
from sklearn.model_selection import train_test_split

X = train_df.drop('class', axis=1)
y = train_df['class']

X_train_temp, X_test_temp, y_train_temp, y_test_temp = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_temp_scaled = scaler.fit_transform(X_train_temp)

X_test_temp_scaled = scaler.transform(X_test_temp)

from sklearn.svm import SVC

svm_model_random = SVC(
    kernel='rbf',
    random_state=42
)

svm_model_random.fit(
    X_train_temp_scaled,
    y_train_temp
)

y_pred_svm = svm_model_random.predict(
    X_test_temp_scaled
)

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(
    y_test_temp,
    y_pred_svm
)

print("Accuracy:", accuracy)

from sklearn.metrics import classification_report

print(
    classification_report(
        y_test_temp,
        y_pred_svm
    )
)

from sklearn.metrics import ConfusionMatrixDisplay
import matplotlib.pyplot as plt

ConfusionMatrixDisplay(
    confusion_matrix=cm
).plot()

plt.title(
    "SVM Confusion Matrix"
)

plt.show()

# --- Cell 40 ---
import joblib

joblib.dump(rf_model, 'rf_official.pkl')
joblib.dump(svm_model, 'svm_official.pkl')
joblib.dump(xgb_model, 'xgb_official.pkl')

joblib.dump(rf_model_random, 'rf_random_split.pkl')
joblib.dump(svm_model_random, 'svm_random_split.pkl')

encoders = {}

for col in categorical_cols:
    le = LabelEncoder()

    combined = pd.concat([train_df[col], test_df[col]])
    le.fit(combined)

    train_df[col] = le.transform(train_df[col])
    test_df[col] = le.transform(test_df[col])

    encoders[col] = le



# --- Cell 41 ---

