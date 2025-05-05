import pandas as pd
import numpy as np
from urllib.parse import urlparse
import re
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Gets the phishing URL dataset from a local CSV file #
def main():
    df = pd.read_csv("UCIDataset_PhiUSIIL.csv")

    # The 'label' column is targeted #
    df['label'] = df['label']

    # Function extracts numerical and boolean features from URLs #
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

    # Applies feature extraction to each URL, creates a new dataframe of features #
    features_df = df['URL'].apply(extract_features).apply(pd.Series)

    # Splits the features (X) and target labels (y) #
    X = features_df
    y = df['label']

    # Splits the dataset into training and test, keeps label distribution #
    X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

    # Launches a "Random Forest" classifier trained on the dataset #
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    # Predicts labels for the test set and prints evaluation #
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

    # Lists feature importance scores determined by classifier #
    importances = clf.feature_importances_
    feat_series = pd.Series(importances, index=X.columns).sort_values(ascending=False)
    print("=== Feature Importances ===")
    print(feat_series)
    feat_series.plot(kind='bar', title="Feature Importance", figsize=(8, 4))
    plt.ylabel("Importance Score")
    plt.tight_layout()
    plt.show()

# Main function if executing directly #
if __name__ == "__main__":
    main()
