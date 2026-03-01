import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import mean_absolute_error

def predict_cost(vegetable, temperature, month, fresh, disasters):
    # Step 1: Define the vegetable data directly in the program (no CSV file)
    data = pd.DataFrame({
        'Vegetable': ['potato', 'tomato', 'peas', 'pumkin', 'cucumber', 'pointed grourd', 'Raddish', 'Bitter gourd', 
                      'onion', 'garlic', 'cabage', 'califlower', 'chilly', 'okra', 'brinjal', 'ginger'],
        'Season': ['winter', 'winter', 'winter', 'winter', 'winter', 'winter', 'winter', 'winter', 
                   'winter', 'winter', 'winter', 'winter', 'winter', 'winter', 'winter', 'winter'],
        'Month': ['jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan', 'jan'],
        'Temp': [15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15],
        'Deasaster Happen in last 3month': ['no', 'no', 'no', 'no', 'no', 'yes', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'no', 'yes'],
        'Vegetable condition': ['fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'fresh', 'scrap', 'fresh', 'fresh'],
        'Price per kg': [20, 50, 70, 25, 20, 130, 10, 35, 35, 150, 45, 20, 80, 30, 70, 20]
    })

    # Step 2: Preprocessing
    label_encoders = {}
    categorical_columns = ['Vegetable', 'Season', 'Month', 'Deasaster Happen in last 3month', 'Vegetable condition']

    for col in categorical_columns:
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col])
        label_encoders[col] = le

    # Step 3: Define the feature matrix (X) and target vector (y)
    X = data.drop('Price per kg', axis=1)  # Features
    y = data['Price per kg']  # Target label

    # Step 4: Split the dataset into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Step 5: Train the Gaussian Naive Bayes model
    model = GaussianNB()
    model.fit(X_train, y_train)

    # Step 6: Make predictions on the test set
    y_pred = model.predict(X_test)

    # Step 7: Evaluate the model performance (e.g., using Mean Absolute Error)
    mae = mean_absolute_error(y_test, y_pred)
    print(f"Mean Absolute Error: {mae}")

    # Step 8: Prepare input data for prediction (based on explicit arguments)
    input_data = {
        'Vegetable': [vegetable],  # Include vegetable as part of input
        'Season': ['winter'],  # Assuming 'winter', you can change based on input
        'Month': [month],
        'Temp': [temperature],
        'Deasaster Happen in last 3month': [disasters],
        'Vegetable condition': [fresh]
    }

    # Convert the input data into a DataFrame
    input_df = pd.DataFrame(input_data)

    # Apply Label Encoding to the categorical columns in the input data
    for col, le in label_encoders.items():
        if col in input_df.columns:
            input_df[col] = le.transform(input_df[col])

    # Step 9: Predict the cost using the trained model
    predicted_cost = model.predict(input_df)

    # Output the prediction
    print(f"Predicted Cost: {predicted_cost[0]}")

    return predicted_cost[0]

# Example usage:
cost = predict_cost('tomato', 30, 'jan', 'fresh', 'no')
