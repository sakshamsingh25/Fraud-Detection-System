# AI-Based Fraud Detection System

## 1. Introduction
**Domain:** Finance  
**Problem Statement:** Online transactions are increasing, leading to more fraudulent activities. Develop an AI system that detects suspicious financial transactions in real-time.

As digital payments dominate the global economy, the sophistication of financial fraud has escalated. Rule-based security systems cannot keep up with the dynamic nature of cybercrime. This project implements a machine learning system capable of instantly analyzing transactional data to authorize or block payments.

## 2. Dataset
A synthetic dataset of 2,000 transactions was generated, carefully engineered to represent the imbalanced nature of fraud (where >90% of transactions are legitimate). Features include:
* **Transaction Amount:** Absolute dollar value.
* **Distance From Home:** Spatial distance from the user's registered billing address.
* **Time Since Last Transaction:** High-velocity transactions often indicate 'card testing' by hackers.
* **Used PIN / Online Order:** Security and channel indicators.
* **Is_Fraud (Target):** Binary flag for fraudulent activity.

## 3. Methodology
### 3.1 Data Preparation
The dataset was split into an 80/20 train/test set. The fraud logic specifically targeted edge cases, such as high-value, online transactions occurring far from a user's home without a PIN.

### 3.2 Model Selection
A **Random Forest Classifier** was selected. Given the highly imbalanced nature of the dataset, class weighting was applied to penalize the model heavily for missing the minority class (fraud). Random Forests excel at capturing non-linear boundary conditions (e.g., combining distance, time, and amount simultaneously).

### 3.3 Model Training
The model learned to differentiate between standard travel behavior (high distance, but secure PIN) vs. actual theft (high distance, online, no PIN, high velocity).

## 4. Model Deployment
The model (`model.pkl`) is deployed via a **Streamlit application**. The dashboard simulates a payment processing gateway. Risk analysts can manually enter transaction parameters and observe the AI's instant classification. The system provides a clear "APPROVED" or "BLOCKED" signal alongside the exact probability of fraud.

## 5. Conclusion
AI-driven fraud detection is a mandatory layer of defense for modern financial institutions. By leveraging historical transactional data, Machine Learning models can identify subtle anomalous patterns, stopping cybercriminals in milliseconds while ensuring a frictionless experience for legitimate consumers.
