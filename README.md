# AI-Based Fraud Detection System

## Overview
This project applies Machine Learning to the Finance domain to detect fraudulent transactions in real-time. By analyzing transactional and spatial features, it blocks suspicious activities to protect consumer assets.

## Project Structure
* `train.py`: Generates a mock dataset of financial transactions and trains a Random Forest Classifier.
* `app.py`: Streamlit web dashboard acting as a simulated payment gateway.
* `generate_ppt.py`: Script to generate the comprehensive 9-slide presentation.
* `Project_Report.md`: Detailed methodology report.
* `Project_Presentation.pptx`: The generated PowerPoint presentation.
* `model.pkl`: The trained predictive model.
* `transaction_data.csv`: The synthetic transaction dataset.

## Installation & Setup
1. **Install dependencies (if not already installed):**
   ```bash
   pip install pandas scikit-learn streamlit python-pptx
   ```
2. **Train the model and generate the presentation:**
   ```bash
   python train.py
   python generate_ppt.py
   ```
3. **Run the fraud simulation dashboard:**
   ```bash
   streamlit run app.py
   ```

## Requirements Fulfilled
- [x] Project Source Code
- [x] Model Deployment
- [x] Project Report
- [x] Project Presentation (PPT)
