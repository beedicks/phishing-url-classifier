import pandas as pd
import numpy as np
from urllib.parse import urlparse
import re
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: [what does this do?]
# Reads the phishing URL dataset into a pandas DataFrame.
# The label column already exists in the dataset, and it's clarified that 0 = phishing, 1 = legitimate.
df = pd.read_csv(r”[place dataset filepath here from https://archive.ics.uci.edu/dataset/967/phiusiil%2Bphishing%2Burl%2Bdataset]”)
df['label'] = df['label']  # Redundant line, likely for clarity. Ensures 'label' is treated as the target.

# Step 2: [what does this do?]
# Defines a function to extract various features from a URL string.
# Features include length, presence of special characters, suspicious keywords, and IP addresses.
def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc
    path = parsed.path + parsed.query
    return {
        'url_length': len(url),
        'num_dots': domain.count('.'),
        'has_hyphen': int('-' in domain),
        'has_at_symbol': int('@' in url),
        'has_ip_address': int(bool(re.match(r'^(\d{1,3}\.){3}\d{1,3}$', domain))),
        'num_special_chars': sum(url.count(c) for c in ['?', '=', '&']),
        'has_suspicious_keywords': int(any(k in url.lower() for k in ['login', 'verify', 'account', 'secure', 'update']))
    }

# Step 3: [what does this do?]
# Applies the feature extraction function to every URL in the dataset.
# Converts the resulting dictionaries into a structured DataFrame (`features_df`).
features_df = df['URL'].apply(extract_features).apply(pd.Series)

# Step 4: [what does this do?]
# Splits the dataset into features (X) and labels (y) for training/testing.
X = features_df
y = df['label']

# Step 5: [what does this do?]
# Splits the data into training and testing sets.
# 80% for training and 20% for testing. Stratified to preserve class distribution.
X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

# Step 6: [what does this do?]
# Initializes a Random Forest classifier with 100 trees and trains it on the training data.
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Step 7: [what does this do?]
# Predicts labels on the test set.
# Prints a classification report (precision, recall, f1-score) and visualizes the confusion matrix.
y_pred = clf.predict(X_test)
print("=== Classification Report ===")
print(classification_report(y_test, y_pred))
print("=== Confusion Matrix ===")
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Legit', 'Phish'], yticklabels=['Legit', 'Phish'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

# Step 8: [what does this do?]
# Displays feature importances as determined by the Random Forest model.
# This shows which features most influenced the classification.
importances = clf.feature_importances_
feat_series = pd.Series(importances, index=X.columns).sort_values(ascending=False)
print("=== Feature Importances ===")
print(feat_series)
feat_series.plot(kind='bar', title="Feature Importance", figsize=(8, 4))
plt.ylabel("Importance Score")
plt.tight_layout()
plt.show()
