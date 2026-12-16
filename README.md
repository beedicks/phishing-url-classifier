# Phishing URL Classifier

[![Python checks](https://github.com/beedicks/phishing-url-classifier/actions/workflows/python-check.yml/badge.svg)](https://github.com/beedicks/phishing-url-classifier/actions/workflows/python-check.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

A machine learning model that flags phishing URLs from the URL text alone. It engineers seven lightweight features from each URL and trains a Random Forest classifier with scikit-learn.

## Results

Trained on the [UCI PhiUSIIL Phishing URL Dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) (about 235,000 URLs), with an 80/20 train/test split (47,159 test URLs).

| Metric | Legitimate | Phishing |
|---|---|---|
| Precision | 0.88 | 0.75 |
| Recall | 0.58 | 0.94 |
| F1 score | 0.70 | 0.84 |

Overall accuracy is **79%**. The model catches **94% of phishing URLs**, which matters most for a first-line filter, at the cost of more false positives on legitimate sites.

### Feature importance

| Feature | Importance |
|---|---|
| URL length | 0.594 |
| Number of dots | 0.199 |
| Contains a hyphen | 0.143 |
| Suspicious keywords | 0.030 |
| Special characters | 0.026 |
| Contains `@` | 0.005 |
| Raw IP address as host | 0.003 |

See `results/` for the confusion matrix, feature-importance chart and full classification report.

## Usage

1. Download the dataset from UCI and save it as `UCIDataset_PhiUSIIL.csv` in this folder.
2. Install the requirements and run the script:

```bash
pip install -r requirements.txt
python phishing_classifier.py
```

## Next steps

- Add domain-age, TLD and WHOIS features
- Compare against gradient boosting and logistic regression
- Tune the decision threshold to balance recall and false positives

## About

Developed by Brian Dixon for Programming for Cybersecurity (CIS 226), Spring 2025.
