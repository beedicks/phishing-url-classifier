# Phishing URL Classifier

[![Python checks](https://github.com/beedicks/phishing-url-classifier/actions/workflows/python-check.yml/badge.svg)](https://github.com/beedicks/phishing-url-classifier/actions/workflows/python-check.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

A machine learning model that flags phishing URLs from the URL text alone. It engineers seven lightweight features from each URL and trains a Random Forest classifier with scikit-learn.

## Results

Trained on the [UCI PhiUSIIL Phishing URL Dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) (about 235,000 URLs), with an 80/20 train/test split (47,159 test URLs).

| Metric | Legitimate | Phishing |
|---|---|---|
| Precision | 0.75 | 0.88 |
| Recall | 0.94 | 0.58 |
| F1 score | 0.84 | 0.70 |

Of 20,189 phishing URLs in the test set, the model caught 11,728 and missed 8,461. It flagged 1,554 legitimate URLs as phishing.

Overall accuracy is **79%**. When the model flags a URL as phishing it's right **88%** of the time, and it wrongly flags only about **6%** of legitimate URLs. The tradeoff is recall: it catches **58% of phishing URLs**, so on its own it's a cautious filter, not a complete one. URL text alone only gets you so far.

> **Correction (Dec 2026):** an earlier version of this README reported 94% phishing recall. PhiUSIIL labels legitimate URLs as `1` and phishing as `0`, and the original script treated `1` as phishing, so the two classes were swapped in the report and the confusion matrix. The script now maps phishing to the positive class explicitly, and the results above and in `results/` are the same run with the labels corrected.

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
- Tune the decision threshold and class weights to raise phishing recall while keeping false positives low

## About

Developed by Brian Dixon for Programming for Cybersecurity (CIS 226), Spring 2025.
