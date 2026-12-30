# UPI Fraud Detection System

An interactive machine-learning demonstration that estimates transaction fraud probability and applies business-cost-based threshold selection.

> **Important:** This is an educational prototype, not a production fraud-prevention system. The current validation ROC-AUC is approximately **0.514**, so the present model has weak discrimination and must not be used to approve, decline, or block real financial transactions.

## Live demo

[Open the Streamlit application](https://upi-fraud-detection2-szntf72pg6hauybuxghend.streamlit.app/)

## What it demonstrates

- Binary classification for transaction fraud risk
- Preprocessing and inference through a saved scikit-learn model pipeline
- Probability-based predictions
- Imbalanced-class evaluation concepts
- False-positive and false-negative business costs
- Validation-set threshold selection
- Interactive predictions through Streamlit

## Workflow

```text
Transaction details
       |
       v
Saved preprocessing + Random Forest pipeline
       |
       v
Fraud probability
       |
       v
Business-cost threshold selection
       |
       v
Potential fraud / appears legitimate
```

## Model and decision threshold

The application loads a serialized model bundle containing the fitted model, feature names, validation threshold table, and validation ROC-AUC.

The selected threshold minimizes the cost calculated from the validation threshold table:

```text
Total cost = (false negatives × FN cost)
           + (false positives × FP cost)
```

A false negative is a fraudulent transaction that is missed. A false positive is a legitimate transaction that is incorrectly flagged. Increasing the relative false-negative cost generally makes the decision rule more sensitive to possible fraud.

The threshold is a decision-policy setting; it does not improve the model's underlying ability to distinguish fraud from legitimate transactions.

## Current model performance

| Metric | Current reported result |
|---|---:|
| Validation ROC-AUC | Approximately 0.514 |

This result is close to chance-level ranking performance. A stronger and more representative dataset, leakage checks, time-aware validation, feature engineering, and model comparison are needed before making any claims about practical fraud-detection effectiveness.

Do not interpret the probability as a calibrated real-world likelihood unless calibration has been separately evaluated.

## Application inputs

The Streamlit form accepts the following transaction attributes:

- Transaction amount
- Transaction type
- Transaction time
- Device used
- Location
- Previous fraudulent transactions
- Account age
- Number of transactions in the last 24 hours
- Payment method

The application displays the estimated fraud probability, selected threshold, and a risk decision.

The categorical values and feature names must remain consistent with those used to train the saved model. Do not add new categories or change the input schema without retraining and validating the pipeline.

## Technology stack

- Python
- Streamlit
- Pandas and NumPy
- scikit-learn
- Joblib
- Random Forest

## Repository files

```text
upi-fraud-detection2/
├── app (1).py       # Streamlit application entry point
├── model (1).pkl    # Serialized model bundle
├── requirements.txt # Runtime dependencies
└── README.md
```

The filenames above reflect the current repository and deployment configuration. The Streamlit Cloud main-file setting must point to `app (1).py`.

## Run locally

Use a Python environment compatible with the pinned dependencies.

```bash
git clone https://github.com/anujkumardubey152-bot/upi-fraud-detection2.git
cd upi-fraud-detection2

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and start the application:

```bash
python -m pip install -r requirements.txt
streamlit run "app (1).py"
```

Keep `model (1).pkl` in the repository root, alongside the application file.

## Deployment notes

The current dependency file pins scikit-learn to **1.8.0**, matching the version recorded in the deployment warning for the model artifact. Loading scikit-learn pickle/joblib artifacts across different scikit-learn versions is unsupported and can fail or produce incorrect behavior.

If deployment logs still show a different scikit-learn version:

1. Confirm Streamlit Cloud is deploying the latest commit from the `main` branch.
2. Confirm the app's dependency file is `requirements.txt` at the repository root.
3. Reboot the app and clear/rebuild its dependency environment if the platform offers that option.
4. Check the installed scikit-learn version in the fresh logs.

If the artifact still cannot be loaded, retrain and export the complete model bundle using the same dependency versions as the deployment environment. Do not try to bypass the pickle error by editing the serialized file.

Only load pickle/joblib files from sources you trust. Deserializing an untrusted artifact can execute arbitrary code.

## Responsible-use limitations

- The current validation ROC-AUC is weak.
- A model score is not proof that a transaction is fraudulent.
- The application does not connect to a bank, UPI provider, payment gateway, or live transaction stream.
- No real transaction is blocked or modified.
- Real deployment would require representative data, rigorous temporal and out-of-distribution testing, calibration, monitoring, security review, privacy controls, and human-governed decision policies.

## Future work

- Improve data quality and behavioral fraud signals
- Use time-aware train/validation/test splits
- Report precision, recall, F1, PR-AUC, confusion matrix, and confidence intervals
- Compare baseline models with Random Forest and gradient-boosted models
- Evaluate probability calibration and threshold stability
- Add explainability after validating the model
- Add drift monitoring and a secure inference API

## Author

**Anuj Kumar Dubey**  
B.Tech CSE student | AI/ML enthusiast

- [GitHub](https://github.com/anujkumardubey152-bot)
- [LinkedIn](https://www.linkedin.com/in/anuj-kumar-dubey-58043b377/)
- [Portfolio](https://myportfolio-gamma-three-64.vercel.app/)
