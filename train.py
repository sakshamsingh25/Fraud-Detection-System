import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle

def generate_data(num_samples=2000):
    np.random.seed(42)
    
    # Features: Amount, Distance_From_Home (miles), Time_Since_Last_Tx (minutes), 
    # Used_Pin (0/1), Online_Order (0/1)
    
    amount = np.random.exponential(scale=50, size=num_samples)
    distance = np.random.exponential(scale=20, size=num_samples)
    time_since_last = np.random.exponential(scale=300, size=num_samples)
    used_pin = np.random.choice([0, 1], size=num_samples, p=[0.2, 0.8])
    online_order = np.random.choice([0, 1], size=num_samples, p=[0.6, 0.4])
    
    # Target Logic: High amount + far distance + online + no pin = high fraud risk
    fraud_risk = (amount / 200 * 0.3) + (distance / 100 * 0.3) + (online_order * 0.2) + ((1 - used_pin) * 0.2)
    # Time since last tx: very short time increases risk slightly (velocity check)
    fraud_risk += np.where(time_since_last < 5, 0.1, 0)
    
    fraud_risk += np.random.normal(0, 0.05, num_samples)
    
    # Imbalanced dataset: Fraud is rare
    target = (fraud_risk > 0.75).astype(int)
    
    df = pd.DataFrame({
        'Transaction_Amount': amount,
        'Distance_From_Home': distance,
        'Time_Since_Last_Tx': time_since_last,
        'Used_Pin': used_pin,
        'Online_Order': online_order,
        'Is_Fraud': target
    })
    return df

if __name__ == "__main__":
    print("Generating synthetic transaction data...")
    df = generate_data()
    df.to_csv("transaction_data.csv", index=False)
    
    X = df.drop('Is_Fraud', axis=1)
    y = df['Is_Fraud']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Classifier for Fraud Detection...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model saved to model.pkl")
