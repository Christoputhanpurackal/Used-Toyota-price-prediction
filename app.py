from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# -------------------------------
# Load Model
# -------------------------------
model = pickle.load(open(r"D:\machine learning\toyota.pkl", "rb"))

# -------------------------------
# Dropdown options (from your data)
# -------------------------------
models = ['GT86', 'Corolla', 'RAV4', 'Yaris', 'Auris', 'Aygo', 'C-HR',
          'Prius', 'Avensis', 'Verso', 'Hilux', 'PROACE VERSO',
          'Land Cruiser', 'Supra', 'Camry', 'Verso-S', 'IQ',
          'Urban Cruiser']

fuels = ['Petrol', 'Other', 'Hybrid', 'Diesel']

transmissions = ['Manual', 'Automatic', 'Semi-Auto', 'Other']

engine_sizes = [2.0, 1.8, 1.2, 1.6, 1.4, 2.5, 2.2, 1.5, 1.0, 1.3,
                0.0, 2.4, 3.0, 2.8, 4.2, 4.5]

# -------------------------------
# Hardcoded mappings for categorical features
# Replace these numbers with the integer encoding used in your training dataset
# -------------------------------
model_mapping = {m: i for i, m in enumerate(models)}
fuel_mapping = {f: i for i, f in enumerate(fuels)}
trans_mapping = {t: i for i, t in enumerate(transmissions)}

# -------------------------------
# Routes
# -------------------------------
@app.route('/')
def index():
    return render_template(
        'index.html',
        models=models,
        fuels=fuels,
        transmissions=transmissions,
        engine_sizes=engine_sizes
    )


@app.route('/predict', methods=['POST'])
def predict():
    # Get user input
    model_in = request.form['model']
    fuel = request.form['fuel']
    year = int(request.form['year'])
    trans = request.form['transmission']
    engine = float(request.form['engineSize'])

    # Encode categorical inputs
    model_enc = model_mapping[model_in]
    fuel_enc = fuel_mapping[fuel]
    trans_enc = trans_mapping[trans]

    # Create input array
    input_data = np.array([[model_enc, fuel_enc, year, trans_enc, engine]])

    # Predict
    prediction = model.predict(input_data)

    # Check if model returns multiple outputs
    if len(prediction[0]) == 4:
        price, tax, mpg, mileage = prediction[0]
    else:
        price = prediction[0][0]
        tax = mpg = mileage = None

    return render_template(
        'result.html',
        model=model_in,
        fuel=fuel,
        year=year,
        trans=trans,
        engine=engine,
        price=round(price, 2),
        tax=round(tax, 2) if tax is not None else "N/A",
        mpg=round(mpg, 2) if mpg is not None else "N/A",
        mileage=round(mileage, 2) if mileage is not None else "N/A"
    )


if __name__ == "__main__":
    app.run(debug=True)
