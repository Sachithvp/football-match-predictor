from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load the trained model and the training columns
model = joblib.load('football_predictor.joblib')
train_cols = joblib.load('training_columns.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        input_df = pd.DataFrame(data, index=[0])
        input_dummies = pd.get_dummies(input_df)
        
        # --- THIS IS THE CORRECTED LINE ---
        # Reindex the input to match the training columns, filling missing columns with 0
        input_reindexed = input_dummies.reindex(columns=train_cols, fill_value=0)
        
        # Make a prediction
        prediction = model.predict(input_reindexed)
        
        # Return the prediction as JSON
        # We also convert the NumPy array to a list for JSON compatibility
        return jsonify({'prediction': prediction.tolist()})

    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)